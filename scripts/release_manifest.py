#!/usr/bin/env python3
"""Local-only, deterministic PALPATINE release inventory, verification and archive.

This is content integrity, not a signature, authorisation, redaction or truth test.
No network, git writes, branch creation, tags, or publishing. The root lock file
(repo_manifest.json) is excluded from its own content digest and included in ZIP.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile
import unicodedata
import zipfile

MANIFEST = 'repo_manifest.json'
SCHEMA_VERSION = 'PALPATINE-REPO-LOCK/1'
PUBLIC_ROOTS = frozenset({'architecture', 'docs', 'evidence', 'methodology', 'reconstruction', 'research', 'scripts', 'specs'})
ROOT_FILES = frozenset({'ARCHITECTURE.md', 'CHANGELOG.md', 'CONTRIBUTING.md', 'README.md', 'README.ru.md', 'RELEASE.md', 'SECURITY.md', '.gitignore', '.gitattributes', 'CITATION.cff', 'requirements.txt', 'pyproject.toml', 'package.json', 'package-lock.json'})
ALLOWED_EXTENSIONS = frozenset({'.md', '.json', '.svg', '.py', '.mjs', '.txt', '.tsv', '.mmd', '.csv', '.yaml', '.yml', '.cff', '.bib', '.toml', '.html', '.css', '.js', '.pdf', '.png', '.jpg', '.jpeg', '.webp'})
DENIED_COMPONENTS = frozenset({'__pycache__', 'node_modules', 'dist', 'build', 'coverage', 'cache', 'caches', 'private', 'private_root', 'private-root', 'raw_archive', 'raw-archive', 'raw_chats', 'raw-chats', 'chat-export', 'chat_export', 'attachments', 'secrets', 'credentials', 'thumbs.db', 'desktop.ini'})
HEX64 = re.compile(r'^[0-9a-f]{64}$')
HEX40 = re.compile(r'^[0-9a-f]{40}$')
VERSION = re.compile(r'^[0-9]+\.[0-9]+(?:\.[0-9]+)?(?:[-+][A-Za-z0-9.-]+)?$')
WIN_BAD = re.compile(r'^(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)', re.I)
POLICY = {
    'content_digest_algorithm': 'SHA-256 of UTF-8 compact JSON mapping relative POSIX paths to lowercase SHA-256, keys sorted, ensure_ascii=true',
    'manifest_excluded_from_content': MANIFEST,
    'zip_includes_manifest': True,
    'ignored_metadata': ['root .git only; never traversed, read or archived'],
    'forbidden_policy': 'Reject private/cache-like names, other hidden entries, unsupported extensions, empty directories, symlink/special files, unsafe paths; verify rejects all unexpected files.',
    'public_top_level_directories': sorted(PUBLIC_ROOTS),
    'permitted_top_level_files': sorted(ROOT_FILES),
    'permitted_extensions_under_public_roots': sorted(ALLOWED_EXTENSIONS),
    'normalization': 'content bytes only; ZIP names POSIX, time 1980-01-01 00:00:00, mode 0644, stored (uncompressed), lexical order',
}


# Narrow explicit exception for this reviewed, read-only validation workflow.
# Legacy locks retain their exact prior policy for historical verification.
LEGACY_POLICY = dict(POLICY)
CI_WORKFLOW = ".github/workflows/validate.yml"
POLICY = {**POLICY, "explicit_workflow_paths": [CI_WORKFLOW],
          "forbidden_policy": POLICY["forbidden_policy"] + " Only the exact named CI workflow and its parent directories are additionally admitted."}

# Reviewed 1.16.1 archival migration; not a general deletion permission.
ARCHIVE_PARENT = '17b2b22f21099f2b7150dbc08284edc71f0a4942'
ARCHIVE_BASELINE_CONTENT = '6c0b27b0085a982be3508d679bb45f6ebf6cb9a2c83344c89188b81566d67bff'
ARCHIVE_BASELINE_FULL = 'd59601bdf42aa20d49e0bf794886a77ea3bca500cbeefbf20dbd88958c914208'
ARCHIVE_REMOVALS = ['docs/editorial/archive/README.1.13.en.txt', 'docs/editorial/archive/README.1.13.ru.txt', 'docs/editorial/archive/README.md', 'docs/reader-paths/archive/README.md', 'docs/reader-paths/archive/maintenance-en.md', 'docs/reader-paths/archive/maintenance-ru.md', 'docs/reader-paths/archive/reading-guide.md', 'docs/visual-atlas/general_architecture-dark.svg', 'docs/visual-atlas/general_architecture.svg']


# Reviewed header-only replacement of obsolete SVG art by two theme-specific images.
BANNER_PARENT = '3597afac8e32ac4a8a5ddaaae7cdbc69f25c49f9'
BANNER_BASELINE_CONTENT = '577fe157f9e1d109d38ea8d006a9aaa61b124d35bc7646f7fd50709ef88d0b6e'
BANNER_BASELINE_FULL = 'bb5a02528be590027adcf9e2e594812d0d6aeb7b9b95b1f1fd6e9bd27affe8c6'
BANNER_REMOVALS = ['docs/plates/cover-dark.svg','docs/plates/cover-ru-dark.svg','docs/plates/cover-ru.svg','docs/plates/cover.svg']

class ManifestError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ManifestError(message)


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def packed(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def content_digest(entries: dict) -> str:
    return sha_bytes(packed({p: rec['sha256'] if isinstance(rec, dict) else rec for p, rec in entries.items()}))


def strict_json(raw: bytes):
    def pairs(items):
        d = {}
        for k, v in items:
            require(k not in d, f'duplicate JSON key: {k}')
            d[k] = v
        return d
    def reject_constant(text):
        raise ManifestError(f'invalid JSON constant: {text}')
    return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=reject_constant)


def check_component(name: str, root_level: bool) -> None:
    low = name.casefold()
    require(name not in ('', '.', '..'), f'unsafe path component: {name!r}')
    require(unicodedata.normalize('NFC', name) == name and not any(ord(c) < 32 or ord(c) == 127 for c in name), f'nonportable path component: {name!r}')
    require(not any(c in name for c in '\\/:*?"<>|') and not name.endswith((' ', '.')) and not WIN_BAD.match(name), f'nonportable path component: {name!r}')
    require(low not in DENIED_COMPONENTS and not re.search(r'(?:^|[._-])private(?:$|[._-])', low), f'private/cache-like item rejected: {name}')
    require(not name.startswith('.') or root_level and name in ('.gitignore', '.gitattributes'), f'hidden item rejected: {name}')


def check_path(path: str, is_file=True) -> None:
    require(isinstance(path, str) and path and PurePosixPath(path).as_posix() == path and not PurePosixPath(path).is_absolute(), f'unsafe relative path: {path!r}')
    if is_file and path == CI_WORKFLOW:
        return
    if not is_file and path in (".github", ".github/workflows"):
        return
    parts = PurePosixPath(path).parts
    for i, part in enumerate(parts):
        check_component(part, i == 0)
    if len(parts) == 1:
        permitted = parts[0] in ROOT_FILES or parts[0] == MANIFEST if is_file else parts[0] in PUBLIC_ROOTS
        require(permitted, f'unapproved top-level item: {path}')
    else:
        require(parts[0] in PUBLIC_ROOTS, f'unapproved directory: {path}')
        if is_file:
            require(PurePosixPath(parts[-1]).suffix.lower() in ALLOWED_EXTENSIONS, f'unsupported public extension: {path}')


def scan(root: Path) -> dict:
    root = root.resolve(strict=True)
    require(root.is_dir(), 'root must be a directory')
    entries, seen = {}, set()
    def walk(folder: Path, rel: str):
        children = sorted(folder.iterdir(), key=lambda p: p.name)
        require(bool(children), f'empty directory rejected: {rel or "."}')
        for p in children:
            path = f'{rel}/{p.name}' if rel else p.name
            if path == '.git':
                require(not p.is_symlink() and (p.is_dir() or p.is_file()), 'unsafe root .git metadata')
                continue
            mode = p.lstat().st_mode
            require(not stat.S_ISLNK(mode), f'symlink rejected: {path}')
            isfile = stat.S_ISREG(mode)
            require(isfile or stat.S_ISDIR(mode), f'nonregular item rejected: {path}')
            check_path(path, isfile)
            folded = path.casefold()
            require(folded not in seen, f'casefold path collision: {path}')
            seen.add(folded)
            if isfile:
                if path == MANIFEST:
                    continue
                raw = p.read_bytes()
                entries[path] = {'sha256': sha_bytes(raw), 'size_bytes': len(raw)}
            else:
                walk(p, path)
    walk(root, '')
    require(bool(entries), 'no public files found')
    return dict(sorted(entries.items()))


def validate_files(entries) -> None:
    require(isinstance(entries, dict) and entries, 'files must be a nonempty object')
    folded = set()
    for path, rec in entries.items():
        check_path(path)
        require(path != MANIFEST, 'manifest cannot include its own file entry')
        require(path.casefold() not in folded, f'casefold path collision: {path}')
        folded.add(path.casefold())
        require(isinstance(rec, dict) and set(rec) == {'sha256', 'size_bytes'}, f'invalid file record: {path}')
        require(isinstance(rec['sha256'], str) and HEX64.fullmatch(rec['sha256']) and type(rec['size_bytes']) is int and rec['size_bytes'] >= 0, f'invalid file hash/size: {path}')


def load_baseline(path: Path, expected_digest: str) -> tuple[dict, str, str]:
    raw = path.read_bytes()
    data = strict_json(raw)
    require(isinstance(data, dict) and data, 'baseline manifest is not a JSON object')
    if data.get('schema_version') == SCHEMA_VERSION:
        validate_manifest(data)
        hashes = {k: v['sha256'] for k, v in data['files'].items()}
        form = 'previous_release_content_lock'
    else:
        hashes = data
        form = 'external_flat_path_hash_inventory'
        require(all(isinstance(v, str) and HEX64.fullmatch(v) for v in hashes.values()), 'baseline flat map must contain lowercase SHA-256 values')
        for p in hashes:
            check_path(p)
    require(isinstance(expected_digest, str) and HEX64.fullmatch(expected_digest), 'expected baseline digest must be SHA-256')
    actual = content_digest(hashes)
    require(actual == expected_digest, f'baseline digest mismatch; observed {actual}')
    result = dict(hashes)
    # Previous external archive inventory includes its own earlier release lock;
    # the current content lock does not. This is explicit, never a path deletion.
    result.pop(MANIFEST, None)
    return result, form, sha_bytes(raw)


def delta(entries, baseline):
    current = {p: r['sha256'] for p, r in entries.items()}
    deleted = sorted(set(baseline) - set(current))
    require(not deleted or (deleted == ARCHIVE_REMOVALS and content_digest(baseline) == ARCHIVE_BASELINE_CONTENT) or (deleted == BANNER_REMOVALS and content_digest(baseline) == BANNER_BASELINE_CONTENT), f'prior tracked paths removed without exact archival approval ({len(deleted)}): {", ".join(deleted[:10])}')
    changed = [{'path': p, 'old_sha256': baseline[p], 'new_sha256': current[p]} for p in sorted(set(baseline) & set(current)) if baseline[p] != current[p]]
    created = sorted(set(current) - set(baseline))
    return {'created': created, 'changed': changed, 'unchanged_count': len(baseline) - len(changed) - len(deleted), 'deleted': deleted}


def validate_manifest(m):
    required = {'schema_version', 'candidate_version', 'state', 'as_of_date', 'public_main_at_stage_start', 'baseline', 'policy', 'content', 'delta', 'files'}
    require(isinstance(m, dict) and set(m) == required, 'invalid manifest root fields')
    require(m['schema_version'] == SCHEMA_VERSION, 'unsupported schema version')
    require(isinstance(m['candidate_version'], str) and VERSION.fullmatch(m['candidate_version']), 'bad candidate version')
    require(m['state'] == 'LOCAL_CANDIDATE_NOT_PUBLICATION_PROOF', 'invalid release state')
    require(isinstance(m['as_of_date'], str), 'bad date')
    require(dt.date.fromisoformat(m['as_of_date']).isoformat() == m['as_of_date'], 'bad date')
    require(isinstance(m['public_main_at_stage_start'], str) and HEX40.fullmatch(m['public_main_at_stage_start']), 'bad SHA-1 public ref')
    require(m['policy'] in (POLICY, LEGACY_POLICY), 'policy drift')
    require(isinstance(m['files'], dict), 'files must be an object')
    if m['policy'] == LEGACY_POLICY:
        require(CI_WORKFLOW not in m['files'], 'legacy policy cannot admit workflow')
    prev = m['baseline']
    require(isinstance(prev, dict) and set(prev) == {'version', 'input_format', 'inventory_sha256', 'input_file_sha256', 'content_paths_count'}, 'bad baseline record')
    require(isinstance(prev['version'], str) and VERSION.fullmatch(prev['version']), 'bad baseline version')
    require(prev['input_format'] in ('previous_release_content_lock', 'external_flat_path_hash_inventory'), 'bad baseline form')
    require(all(isinstance(prev[x], str) and HEX64.fullmatch(prev[x]) for x in ('inventory_sha256', 'input_file_sha256')), 'bad baseline digest')
    require(type(prev['content_paths_count']) is int and prev['content_paths_count'] >= 1, 'bad baseline count')
    files = m['files']; validate_files(files)
    require(isinstance(m['content'], dict) and type(m['content'].get('file_count')) is int and type(m['content'].get('total_bytes')) is int, 'invalid content count types')
    require(m['content'] == {'file_count':len(files), 'total_bytes':sum(r['size_bytes'] for r in files.values()), 'sha256':content_digest(files)}, 'content metadata mismatch')
    d = m['delta']; require(isinstance(d, dict) and set(d) == {'created','changed','unchanged_count','deleted'}, 'bad delta')
    require(d['deleted'] == [] or (d['deleted'] == ARCHIVE_REMOVALS and m['candidate_version'] == '1.16.1' and m['public_main_at_stage_start'] == ARCHIVE_PARENT and prev['version'] == '1.16' and prev['inventory_sha256'] in (ARCHIVE_BASELINE_CONTENT, ARCHIVE_BASELINE_FULL) and not set(d['deleted']) & set(files)) or (d['deleted'] == BANNER_REMOVALS and m['candidate_version'] == '1.17.1' and m['public_main_at_stage_start'] == BANNER_PARENT and prev['version'] == '1.17' and prev['inventory_sha256'] in (BANNER_BASELINE_CONTENT, BANNER_BASELINE_FULL) and not set(d['deleted']) & set(files)), 'deletions forbidden outside exact reviewed archival migrations')
    require(type(d['unchanged_count']) is int and d['unchanged_count'] >= 0, 'bad unchanged count')
    require(isinstance(d['created'], list) and all(isinstance(p, str) and p in files for p in d['created']) and d['created'] == sorted(set(d['created'])), 'bad created list')
    require(isinstance(d['changed'], list), 'bad changed list')
    seen = []
    for x in d['changed']:
        require(isinstance(x, dict) and set(x) == {'path','old_sha256','new_sha256'}, 'bad changed entry')
        require(isinstance(x['path'], str) and x['path'] in files and x['path'] not in d['created'], 'bad changed path')
        require(isinstance(x['old_sha256'], str) and HEX64.fullmatch(x['old_sha256']) and x['new_sha256'] == files[x['path']]['sha256'] and x['old_sha256'] != x['new_sha256'], 'bad changed digest')
        seen.append(x['path'])
    require(seen == sorted(set(seen)), 'bad changed ordering/duplicates')
    require(d['unchanged_count'] + len(d['changed']) + len(d['deleted']) == prev['content_paths_count'], 'baseline count equation mismatch')
    require(d['unchanged_count'] + len(d['changed']) + len(d['created']) == len(files), 'current count equation mismatch')


def build(root, version, date, public_main, prior_version, prior_path, prior_digest, replace):
    path = root / MANIFEST
    require(replace or not path.exists(), 'manifest already exists; preserve external prior lock and use explicit --replace')
    require(not path.is_symlink(), 'manifest symlink rejected')
    baseline, form, raw_hash = load_baseline(prior_path, prior_digest)
    files = scan(root)
    m = {'schema_version':SCHEMA_VERSION, 'candidate_version':version, 'state':'LOCAL_CANDIDATE_NOT_PUBLICATION_PROOF', 'as_of_date':date, 'public_main_at_stage_start':public_main,
         'baseline':{'version':prior_version, 'input_format':form, 'inventory_sha256':prior_digest, 'input_file_sha256':raw_hash, 'content_paths_count':len(baseline)},
         'policy':POLICY, 'content':{'file_count':len(files), 'total_bytes':sum(r['size_bytes'] for r in files.values()), 'sha256':content_digest(files)}, 'delta':delta(files,baseline), 'files':files}
    validate_manifest(m)
    raw = (json.dumps(m, sort_keys=True, ensure_ascii=True, indent=2, allow_nan=False)+'\n').encode('utf-8')
    # Only explicit build writes; .tmp is removed even if replace fails.
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(prefix='.repo_manifest-', suffix='.tmp', dir=root, delete=False) as f:
            f.write(raw); tmp = Path(f.name)
        tmp.chmod(0o644)
        tmp.replace(path)
    finally:
        if tmp is not None and tmp.exists(): tmp.unlink()
    return m, raw


def verify(root, expected_content=None, expected_manifest=None, prior_path=None):
    p = root / MANIFEST
    require(p.is_file() and not p.is_symlink(), 'missing or nonregular repo_manifest.json')
    raw = p.read_bytes(); m = strict_json(raw); validate_manifest(m)
    if expected_manifest is not None:
        require(sha_bytes(raw) == expected_manifest, 'detached manifest SHA-256 mismatch')
    if expected_content is not None:
        require(m['content']['sha256'] == expected_content, 'pinned content SHA-256 mismatch')
    actual = scan(root)
    missing = sorted(set(m['files']) - set(actual)); extra = sorted(set(actual) - set(m['files'])); changed = sorted(k for k in set(actual) & set(m['files']) if actual[k] != m['files'][k])
    require(not (missing or extra or changed), f'content mismatch: missing={missing[:10]}, unexpected={extra[:10]}, changed={changed[:10]}')
    if prior_path is not None:
        prev = m['baseline']; baseline, form, raw_hash = load_baseline(prior_path, prev['inventory_sha256'])
        require(form == prev['input_format'] and raw_hash == prev['input_file_sha256'] and len(baseline) == prev['content_paths_count'], 'pinned baseline metadata mismatch')
        require(delta(actual, baseline) == m['delta'], 'baseline delta mismatch')
    return m, raw


def deterministic_zip(root, output, m, raw):
    output = output.resolve()
    require(not output.is_relative_to(root), 'archive output must be outside locked repository')
    require(not output.exists(), 'archive destination already exists')
    require(output.parent.is_dir(), 'archive output parent missing')
    # Verify each exact byte sequence again before writing to guard accidental races.
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(prefix='.release-', suffix='.zip', dir=output.parent, delete=False) as f:
            tmp = Path(f.name)
        with zipfile.ZipFile(tmp, 'w', compression=zipfile.ZIP_STORED) as z:
            for path in sorted([*m['files'], MANIFEST]):
                p = root/path
                require(p.is_file() and not p.is_symlink(), f'archive input missing or symlink: {path}')
                data = p.read_bytes()
                if path == MANIFEST:
                    require(data == raw, 'manifest changed during archive')
                else:
                    require({'sha256':sha_bytes(data), 'size_bytes':len(data)} == m['files'][path], f'file changed during archive: {path}')
                info = zipfile.ZipInfo(path, date_time=(1980,1,1,0,0,0))
                info.create_system = 3; info.external_attr = (stat.S_IFREG | 0o644) << 16; info.compress_type = zipfile.ZIP_STORED
                z.writestr(info, data)
        # Recheck full inventory after archiving, not just members.
        require(scan(root) == m['files'], 'tree changed during archive')
        require((root/MANIFEST).read_bytes() == raw, 'manifest changed during archive')
        tmp.replace(output)
    finally:
        if tmp is not None and tmp.exists(): tmp.unlink()
    with zipfile.ZipFile(output) as z:
        require(z.namelist() == sorted([*m['files'], MANIFEST]), 'archive member mismatch')
        require(z.testzip() is None, 'archive CRC mismatch')
    return {'zip_sha256':sha_bytes(output.read_bytes()), 'zip_entries':len(m['files'])+1, 'zip_bytes':output.stat().st_size}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='public candidate root (not work/output area)')
    sub = parser.add_subparsers(dest='command', required=True)
    b = sub.add_parser('build'); b.add_argument('--version', required=True); b.add_argument('--date', required=True); b.add_argument('--public-main', required=True); b.add_argument('--baseline-version', required=True); b.add_argument('--baseline-manifest', type=Path, required=True); b.add_argument('--baseline-digest', required=True); b.add_argument('--replace', action='store_true')
    for cmd in ('verify','zip'):
        q = sub.add_parser(cmd); q.add_argument('--expect-content-digest'); q.add_argument('--expect-manifest-sha256'); q.add_argument('--baseline-manifest', type=Path)
        if cmd == 'zip': q.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv); root = args.root.resolve(strict=True)
    try:
        if args.command == 'build':
            m, raw = build(root,args.version,args.date,args.public_main,args.baseline_version,args.baseline_manifest,args.baseline_digest,args.replace)
        else:
            m, raw = verify(root,args.expect_content_digest,args.expect_manifest_sha256,args.baseline_manifest)
        result = {'status':'PASS','operation':args.command,'candidate_version':m['candidate_version'],'public_main_at_stage_start':m['public_main_at_stage_start'],'content_files':m['content']['file_count'],'content_bytes':m['content']['total_bytes'],'content_sha256':m['content']['sha256'],'manifest_sha256':sha_bytes(raw),'archive_files_including_lock':m['content']['file_count']+1,'baseline_verified':args.command == 'build' or args.baseline_manifest is not None,'scope':'local bytes and policy only; no publication, signature, rights or redaction proof'}
        if args.command == 'zip': result.update(deterministic_zip(root,args.output,m,raw))
        print(json.dumps(result,sort_keys=True));return 0
    except (ManifestError, OSError, UnicodeError, json.JSONDecodeError, ValueError) as e:
        print(json.dumps({'status':'FAIL','operation':args.command,'error':str(e)}, sort_keys=True),file=sys.stderr);return 1

if __name__ == '__main__':
    raise SystemExit(main())
