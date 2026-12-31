#!/usr/bin/env python3
"""Render the README's finite experiment ledger from the preserved local outputs.

The 17 plots are separate numerator/denominator tracks, never a common
population or a ranking. No network, new experiments, or mutation of research
records. Run with --write to regenerate, or --check for deterministic QA.
"""
from __future__ import annotations

import argparse
import json
from html import escape
from pathlib import Path
import sys
import textwrap
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
from build_architecture_atlas import lookup, model_records, ROOT, ROWS
from readme_chapters import MODEL_GROUPS

WIDTH = 520
PALETTES = {
    False: dict(bg="#FFFFFF", panel="#F6F8FA", rule="#CFD7E1", fg="#1F2328",
                muted="#52606E", blue="#085FCC", amber="#8B4F00", track="#E7EBF0"),
    True: dict(bg="#0D1117", panel="#161B22", rule="#38424F", fg="#F0F6FC",
               muted="#B1BAC4", blue="#76B9FF", amber="#E4AF53", track="#28313C"),
}
# All denominators below are independently located in the original run results.
# Variant counts explicitly exclude the guarded baseline; composition uses a
# mutant and non-mutant run for each of the separate systems.
DENOMINATORS = {
    "epistemic": "retractions", "normalization": "time.cases",
    "geometry": "causalCuts.cases", "composition": lambda r: sum(x["mutant"] for x in r),
    "evolution": "lineage.splits", "intelligence": "cases", "optimization": "allocation.cases",
    "resource": "results.1.edges", "readset": "0.schedules",
    "bounded": lambda r: sum(x["mutant"] != "none" for x in r),
    "contract": "idempotency.traces", "liveness": "stats.noDeadline.traces",
    "physical": "results.1.edges", "authority": "stats.leafOnly.traces",
    "privacy": "result.metadata.pairs", "independence": lambda r: sum(x["disabled"] != "none" for x in r),
    "joint": lambda r: sum(x["mutant"] != "none" for x in r),
}


def records():
    """Check every original archived output against both the replay and atlas."""
    rows = {r["id"]: r for r in model_records()}
    expected = set(DENOMINATORS)
    if set(rows) != expected or set(ROWS) != expected:
        raise ValueError("finite model inventory drift")
    for key, record in rows.items():
        path = ROOT / "research/formal-audit/runs" / (key + ".stdout.json")
        raw = json.loads(path.read_text(encoding="utf-8"))
        if raw != ROWS[key]:
            raise ValueError("raw/replay drift: " + key)
        mapping = DENOMINATORS[key]
        total = mapping(raw) if callable(mapping) else lookup(raw, mapping)
        value = lookup(raw, record["field"])
        if not (isinstance(total, int) and isinstance(value, int) and
                0 <= value <= total and total > 0 and
                total == record["total"] and value == record["value"]):
            raise ValueError("numerator/denominator drift: " + key)
    return rows


def render(lang: int, dark: bool, rows: dict, wide: bool = False):
    p = PALETTES[dark]
    t = lambda en, ru: (en, ru)[lang]
    fmt = lambda n: f"{n:,}".replace(",", " " if lang else ",")
    elements = []
    canvas_width=1040 if wide else WIDTH
    def add(s): elements.append(s)
    def line(x1, y1, x2, y2, color=None):
        add(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color or p["rule"]}" fill="none"/>')
    def rect(x, y, w, h, color, radius=0):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')
    def txt(x, y, value, size, color="fg", weight=400, align="start", mono=False):
        face = "Consolas, Liberation Mono, monospace" if mono else "Arial, Liberation Sans, sans-serif"
        add(f'<text x="{x}" y="{y}" font-family="{face}" font-size="{size}" '
            f'fill="{p[color]}" font-weight="{weight}" text-anchor="{align}">{escape(value)}</text>')
    def wrap(value, width=44):
        return textwrap.wrap(value, width=width, break_long_words=False, break_on_hyphens=False)

    title = t("17 bounded experiments", "17 конечных экспериментов")
    desc = t("Each track is the selected count divided by its own finite denominator. "
             "Denominators and predicates differ; the tracks do not rank systems or estimate production rates.",
             "Каждая полоса — счётчик внутри своей конечной выборки. "
             "Знаменатели и условия различаются; это не рейтинг систем и не частота реальных сбоев.")
    txt(24, 34, "P / 09", 19, "blue", 700, mono=True)
    txt(canvas_width-24, 34, t("FINITE MODEL LEDGER", "РЕЕСТР МОДЕЛЕЙ"), 18, "muted", 700, "end", True)
    line(24, 49, canvas_width-24, 49)
    txt(24, 89, title, 30, weight=700)
    txt(24, 122, t("Selected count / its own denominator", "Счётчик / собственный знаменатель"), 23, "muted")
    txt(24, 151, t("Not a ranking or a production rate.", "Не рейтинг и не частота реальных сбоев."), 23, "muted")

    rect(24, 166, 14, 14, p["blue"], 2)
    txt(46, 179, t("Strategy comparisons", "Сравнение стратегий"), 22, "fg")
    rect(24, 195, 14, 14, p["amber"], 2)
    txt(46, 208, t("Other finite witnesses", "Прочие конечные свидетельства"), 22, "fg")
    # The bars fill separate local frames. A visible amber/blue minimum is not
    # imposed: small fractions retain their precise mathematical proportions.
    # The exact rational numbers, not colors or widths, are the primary data.
    y = 230
    left_end = None
    seen = []
    for n, (en, ru, names) in enumerate(MODEL_GROUPS, 1):
        if wide and n == 3:
            left_end=y
            add('<g transform="translate(520 0)">')
            y=230
        group_title = t(en, ru)
        rect(16, y, 488, 43, p["panel"], 7)
        txt(30, y+28, f"{n:02d}", 21, "blue", 700, mono=True)
        txt(70, y+28, group_title, 23 if n == 4 and lang else 25, weight=700)
        y += 52
        for name in names.split():
            r = rows[name]
            seen.append(name)
            count = fmt(r["value"]) + " / " + fmt(r["total"])
            metric = r["metric"][lang]
            color = "blue" if name in {"intelligence", "optimization"} else "amber"
            # Greedy losses (intelligence) are not system failures; both
            # planning comparison tracks use the blue visual family.
            add(f'<g id="model-{name}">')
            add(f'<title>{escape(r["question"][lang]+" — "+metric+": "+count)}</title>')
            txt(24, y+24, r["title"][lang], 23, weight=700)
            txt(496, y+24, count, 24, color, 700, "end", True)
            metric_lines = wrap(metric, 38)
            for i, words in enumerate(metric_lines):
                txt(24, y+52+25*i, words, 22, "muted")
            bar_y = y+65+25*(len(metric_lines)-1)
            rect(24, bar_y, 472, 7, p["track"], 3)
            rect(24, bar_y, f'{472*r["value"]/r["total"]:.6f}', 7, p[color], 3)
            add('</g>')
            line(24, bar_y+18, 496, bar_y+18)
            y = bar_y + 26
    if wide:
        add("</g>")
        y=max(y,left_end)
        line(520,230,520,y-8)
    if len(seen) != 17 or len(set(seen)) != 17 or set(seen) != set(rows):
        raise ValueError("group coverage drift")
    y += 9
    txt(24, y+18, t("Each frame has its own sample space.", "У каждой полосы собственная выборка."), 21, "muted")
    txt(24, y+45, t("Use the tables for scope, code and output.", "Условия, код и результаты — в таблицах."), 21, "muted")
    height = y+65
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_width}" height="{height}" '
            f'viewBox="0 0 {canvas_width} {height}" role="img" aria-labelledby="atlas-title atlas-desc">')
    body = [head, '<title id="atlas-title">'+escape(title)+'</title>',
            '<desc id="atlas-desc">'+escape(desc)+'</desc>',
            f'<rect x="0.5" y="0.5" width="{canvas_width-1}" height="{height-1}" rx="12" fill="{p["bg"]}" stroke="{p["rule"]}"/>',
            *elements, '</svg>']
    out = ('\n'.join(body)+'\n').encode("utf-8")
    tree = ET.fromstring(out)
    ns = "{http://www.w3.org/2000/svg}"
    for name in seen:
        model = tree.find(f'.//{ns}g[@id="model-{name}"]')
        if model is None or len(model.findall(ns+"rect")) != 2:
            raise ValueError("invalid model plot: " + name)
        ratio = rows[name]["value"] / rows[name]["total"]
        widths = [float(r.attrib["width"]) for r in model.findall(ns+"rect")]
        if abs(widths[1] / widths[0] - ratio) > 2e-8:
            raise ValueError("incorrect plot scale: " + name)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    modes = ap.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="regenerate the eight SVG plates")
    modes.add_argument("--check", action="store_true", help="check existing SVG plates (default)")
    args = ap.parse_args()
    rows = records()
    for i, lang in enumerate(("en", "ru")):
        for dark in (False, True):
            for wide in (False, True):
                path = ROOT / "docs/editorial/guide" / lang / ("atlas-results" + ("" if wide else "-compact") + ("-dark" if dark else "") + ".svg")
                data = render(i, dark, rows, wide)
                if args.write:
                    path.write_bytes(data)
                elif path.read_bytes() != data:
                    raise ValueError("deterministic plate drift: " + str(path.relative_to(ROOT)))
    print(json.dumps({"status": "PASS", "raw_replay_matches": 17,
                      "independently_located_denominators": 17,
                      "svg_files": 8, "ratio_checks": 136,
                      "scope": "finite archived results, layout render separate"}))


if __name__ == "__main__":
    main()
