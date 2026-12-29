#!/usr/bin/env python3
"""Deterministic stage-11 atlas text and editable per-exhibit JSON projection.

The canonical source is docs/visual-atlas/atlas_catalog.json. No repository
metadata or root README/release files are generated here. Default: read-only
byte-for-byte check. --output-dir writes an isolated, fresh projection only.
"""
import argparse
import collections
import html
import json
from pathlib import Path
import re
import sys

LEGEND = """**Epistemic kind / вид знания:** F = fact (bounded artifact statement), I = indirect trace / косвенный след, R = reconstruction / реконструкция, H = hypothesis / гипотеза, U = unknown / неизвестное. F alone does not mean a reviewed or confirmed private mechanism.

**Origin / происхождение:** PS public source, VP vendor public, RS research synthesis, OD own design, MR bounded model result, EX illustrative. Origin and knowledge kind are independent. Review status is a third axis: REVIEWED PUBLIC CONTRACT, PROPOSED SOURCE CONTEXT, MIXED CONTEXT, HYPOTHESIS UNCHANGED, UNKNOWN UNCHANGED, OWN DESIGN ONLY, MODEL RESULT BOUNDED.

F/I describe the visible document or trace only. Later 2026-12-27 reviews do not establish deployment at the historical cutoff 2026-08-23. No claim has been promoted. All scenario numbers are fictional and bounded. These figures are conceptual, never a private service topology. All source/claim links are context only. Color is supplementary: each node and edge carries written codes, with a text transcript below.
"""
COMPACT = """**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.
"""
LEGACY = """# Legend migration / Миграция легенды прежнего атласа

[Prior 13 figures](../ATLAS.md) remain byte-identical. Their historical code O/H/U/M has not been rewritten. The new atlas is additive.

- O (public observation) maps to scoped F or I, with separate public origin and review status. Existing O identifiers unchanged.
- H (proposed explanation) maps to R or H according to assertion; historical C statuses unchanged.
- U remains unknown; not negative evidence.
- M separates own design (OD) and bounded measured/model result (MR). Origin does not replace epistemic kind.

"""


def require(cond, detail):
    if not cond:
        raise ValueError(detail)


def slug(s):
    return re.sub(r'[^\w -]', '', s.lower()).replace(' ', '-')


def checked_path(root, value):
    """Use only canonical relative paths within repository root."""
    require(isinstance(value, str) and value != '', 'empty/non-string path')
    p = Path(value)
    require(not p.is_absolute() and '..' not in p.parts, f'unsafe relative path {value!r}')
    resolved = (root / p).resolve()
    require(resolved.is_relative_to(root), f'path escapes root: {value!r}')
    require(resolved.is_file(), f'missing referenced path: {value!r}')
    return resolved


def render(repo, catalog=None):
    """Return {relative path beneath docs/visual-atlas: exact UTF-8 bytes}."""
    repo = Path(repo).resolve()
    atlas = repo / 'docs/visual-atlas'
    if catalog is None:
        catalog = json.loads((atlas / 'atlas_catalog.json').read_text(encoding='utf-8'))
    figures, categories, idx = (catalog[k] for k in ('figures', 'categories', 'reference_index'))
    ids = [f['id'] for f in figures]
    require(len(set(ids)) == len(ids), 'duplicate figure ID')
    require(all(re.fullmatch(r'[A-Z][0-9]{2}', i) for i in ids), 'invalid figure ID')
    counts = collections.Counter(f['category'] for f in figures)
    catids = [c['id'] for c in categories]
    require(len({i.lower() for i in catids}) == len(catids), 'duplicate category output')
    require(all(re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_-]*', c) for c in catids), 'invalid category ID')
    require(not {'readme', 'legacy_migration', 'visual_qa'} & {i.lower() for i in catids}, 'reserved category name')
    require(counts == {c['id']:c['count'] for c in categories}, 'category count mismatch')
    require(len(catalog['legacy_figures']) == 13, 'legacy identity count changed')
    require('G01' in ids, 'general architecture identifier missing')

    scenario = (repo / 'docs/reader-paths/scenario.md').read_text(encoding='utf-8')

    def ref_link(r):
        require(r in idx, f'unknown reference {r}')
        x = idx[r]
        p = x['path']
        checked_path(repo, p)
        if re.fullmatch(r'[OC]-\d+', r):
            return f'[{r}](../EVIDENCE_MAP.md#{r.lower()})'
        if re.fullmatch(r'U-\d+', r):
            return f'[{r}](../../{p}#{slug(x["heading"])})'
        if re.fullmatch(r'T\d+', r):
            m = re.search(r'^### (' + re.escape(r) + r' — .+)$', scenario, re.M)
            require(m is not None, f'missing scenario anchor {r}')
            return f'[{r}](../reader-paths/scenario.md#{slug(m[1])})'
        if re.fullmatch(r'S-\d+', r):
            return f'[{r}](../../{p})'
        return f'[{Path(p).name}](../../{p})'

    outputs = {}
    top = ("# PALPATINE — Scientific atlas / Научный атлас\n\n"
           "[Repository overview](../../README.md) · [Русский](../../README.ru.md) · [Reader levels](../reader-paths/reader_journeys.md) · [Agent lifecycle](../agent-lifecycle/agent_lifecycle.md) · [Legacy atlas: 13 preserved figures](../ATLAS.md)\n\n"
           f"**{len(figures)} new substantive exhibits, {len(categories)} categories.** This is a new reading layer, not a reconstruction of actual deployment. The original 13 figures are preserved, not recounted as new figures. Dates and statuses remain visible; every reference resolves to the public registry or our independently authored artifacts.\n\n"
           "**General architecture / Генеральная схема:** [G01 — full diagram and transcript](general.md#g01), [SVG light](atlas_light_dark/G01.svg), [SVG dark](atlas_light_dark/G01-dark.svg).\n\n"
           + LEGEND + "\n## Contents / Содержание\n\n")
    for cat in categories:
        page = cat['id'].lower() + '.md'
        selected = [f for f in figures if f['category'] == cat['id']]
        top += f"- [{cat['title_en']} / {cat['title_ru']} ({cat['count']})]({page})\n"
        top += "  " + ' · '.join(f"[{f['id']}]({page}#{f['id'].lower()})" for f in selected) + '\n'
        doc = f"# {cat['title_en']} / {cat['title_ru']}\n\n[All categories](README.md) · [Legacy atlas](../ATLAS.md)\n\n" + COMPACT
        for f in selected:
            fid = f['id']
            require(f['editable_source'] == f'atlas_sources/{fid}.json', f'editable source drift: {fid}')
            require(f['svg_light'] == f'atlas_light_dark/{fid}.svg' and f['svg_dark'] == f'atlas_light_dark/{fid}-dark.svg', f'SVG path drift: {fid}')
            checked_path(atlas, f['svg_light'])
            checked_path(atlas, f['svg_dark'])
            # Full figure JSON is the canonical single input; per-exhibit file is a projection.
            outputs[f['editable_source']] = (json.dumps({'figures': [f]}, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
            doc += f"\n## {fid}\n\n### {f['title_en']} / {f['title_ru']}\n\n{f['takeaway_en']}\n\n{f['takeaway_ru']}\n\n"
            alt = html.escape(f['alt_en'] + ' ' + f['alt_ru'], quote=True)
            require(bool(f['alt_en'] and f['alt_ru']), f'missing bilingual alt: {fid}')
            doc += f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{f["svg_dark"]}">\n  <img src="{f["svg_light"]}" width="100%" alt="{alt}">\n</picture>\n\n'
            doc += f"[Full SVG light]({f['svg_light']}) · [SVG dark]({f['svg_dark']}) · [Editable data]({f['editable_source']})\n\n**Scope / границы:** {f['scope']}\n\n**Text transcript / текстовая версия**\n\n"
            nodes = {n['id']: n for n in f['nodes']}
            require(len(nodes) == len(f['nodes']), f'duplicate node ID: {fid}')
            for n in f['nodes']:
                doc += f"- **{n['label_en']} / {n['label_ru']}** — {n['detail_en']} / {n['detail_ru']}. Kind: {n['epistemic']}; origin: {n['origin']}; review: {n['review_status']}."
                if f['kind'] == 'bars':
                    doc += f" Value: {n['value']}/{n['denominator']}."
                doc += ' Sources/context: ' + ', '.join(ref_link(r) for r in n['refs']) + '.\n'
            if f['edges']:
                doc += "\n**Directed relationships / направленные связи (not actual network calls):**\n\n"
                for e in f['edges']:
                    require(e['from'] in nodes and e['to'] in nodes, f'edge endpoint missing: {fid}')
                    doc += f"- {nodes[e['from']]['label_en']} → {nodes[e['to']]['label_en']}: {e['label_en']} / {e['label_ru']}. Kind: {e['epistemic']}; origin: {e['origin']}; review: {e['review_status']}. Context: " + ', '.join(ref_link(r) for r in e['refs']) + '.\n'
            doc += "\nExact reference positions and source status are in the [catalogue](atlas_catalog.json).\n"
        outputs[page] = doc.encode('utf-8')
    top += "\n[Editable catalogue and exact reference locators](atlas_catalog.json) · [SVG generator](atlas_sources/generate_visual_atlas.py) · [Legacy legend mapping](legacy_migration.md)\n\nOn narrow screens the full technical labels are easiest to read in the transcript or by opening the original SVG; no JavaScript is needed. На узком экране доступен обычный текст и полноразмерный SVG. PNG fallback copies are retained in the audit bundle.\n\n[Visual QA / Проверка](visual_qa.md) · [Integrity validator](atlas_sources/validate_visual_atlas.py)\n"
    outputs['README.md'] = top.encode('utf-8')

    legacy = LEGACY
    for f in catalog['legacy_figures']:
        checked_path(repo / 'docs/atlas', f['file'])
        checked_path(repo / 'docs/atlas', f['dark_file'])
        legacy += f"- **{f['number']:02d} — {f['title']}**: [light](../atlas/{f['file']}), [dark](../atlas/{f['dark_file']}); {f['scope']}\n"
    outputs['legacy_migration.md'] = legacy.encode('utf-8')
    return outputs


def check(repo, outputs):
    atlas = Path(repo).resolve() / 'docs/visual-atlas'
    drift = []
    for rel, expected in sorted(outputs.items()):
        p = atlas / rel
        if not p.is_file():
            drift.append({'path': rel, 'reason': 'MISSING'})
        elif p.read_bytes() != expected:
            drift.append({'path': rel, 'reason': 'CONTENT_DRIFT'})
    # The per-exhibit projection cannot silently leave obsolete mirror JSON behind.
    actual_mirrors = {
        str(p.relative_to(atlas))
        for p in (atlas / 'atlas_sources').glob('*.json')
        if re.fullmatch(r'[A-Z][0-9]{2}\.json', p.name)
    }
    projected_mirrors = {rel for rel in outputs if rel.endswith('.json')}
    for rel in sorted(actual_mirrors - projected_mirrors):
        drift.append({'path': rel, 'reason': 'UNTRACKED_FIGURE_MIRROR'})
    return drift


def write_fresh(repo, outputs, output_dir):
    output_dir = Path(output_dir).resolve()
    repo = Path(repo).resolve()
    require(not output_dir.is_relative_to(repo), 'refuse projection inside repository; review in a separate directory')
    require(not output_dir.exists() or (output_dir.is_dir() and not any(output_dir.iterdir())),
            'projection output must be a fresh or empty directory')
    output_dir.mkdir(parents=True, exist_ok=True)
    for rel, body in sorted(outputs.items()):
        p = output_dir / rel
        require(p.resolve().is_relative_to(output_dir), 'unsafe projection destination')
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[1], help='repository root')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='read-only drift check (default)')
    mode.add_argument('--output-dir', type=Path, help='fresh projection directory outside repository')
    ns = parser.parse_args(argv)
    try:
        outputs = render(ns.repo)
        result = {'status':'PASS', 'markdown':sum(p.endswith('.md') for p in outputs),
                  'editable_json':sum(p.endswith('.json') for p in outputs), 'total':len(outputs),
                  'canonical':'docs/visual-atlas/atlas_catalog.json', 'scope':'deterministic presentation; no claim admission'}
        if ns.output_dir:
            write_fresh(ns.repo, outputs, ns.output_dir)
            result['mode'] = 'isolated_projection'
        else:
            result['mode'] = 'read_only_check'
            drift = check(ns.repo, outputs)
            if drift:
                result['status'] = 'FAIL'
                result['drift'] = drift
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return 0 if result['status'] == 'PASS' else 1
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({'status':'FAIL','error':str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
