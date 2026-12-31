#!/usr/bin/env python3
"""Read-only bounded publication hygiene scan. Emits family and location, never matched text.

This scanner is not an entitlement/license opinion, exhaustive secret detection, history
scan, or access to private archives. It is intentionally limited to an explicit public
candidate, with no network or private-root access.
"""
import argparse
import collections
import tempfile
import json
import os
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

CI_WORKFLOW = '.github/workflows/validate.yml'
TEXT_EXT = {'.md', '.json', '.mjs', '.py', '.svg', '.txt', '.csv', '.tsv', '.mmd', '.bib'}
EXHIBIT_TEXT = {'docs/atlas-v2/index.html','docs/atlas-v2/atlas.js','docs/atlas-v2/explore.js','docs/atlas-v2/atlas.css','docs/exhibition/index.html','docs/exhibition/src/index.template.html','docs/exhibition/src/simulator.js','docs/exhibition/src/graph.js','docs/exhibition/src/app.js','docs/exhibition/src/exhibit.css','docs/exhibition/src/graph.css','docs/exhibition/src/test_simulator.js','docs/exhibition/src/test_graph.js','docs/exhibition/src/test_frontend_state.js','docs/exhibition/src/test_projected.js'}
# Two explicitly reviewed, metadata-free lossless visual assets only. Do not
# generalize raster admission to arbitrary repository paths.
BANNER_WEBP = {"docs/plates/palpatine-banner-light.webp", "docs/plates/palpatine-banner-dark.webp"}

def approved_banner(raw):
    # RIFF / WEBP / exactly one VP8L chunk (no EXIF, XMP, ICC or animation).
    if not (25 < len(raw) <= 2_500_000 and raw[:4]==b'RIFF' and raw[8:16]==b'WEBPVP8L'):
        return False
    if int.from_bytes(raw[4:8],'little')+8 != len(raw): return False
    n=int.from_bytes(raw[16:20],'little')
    if n < 5 or 20+n+(n%2) != len(raw) or raw[20] != 0x2f: return False
    if n%2 and raw[-1] != 0: return False
    bits=int.from_bytes(raw[21:25],'little')
    return ((bits & 0x3fff)+1, ((bits>>14)&0x3fff)+1)==(2048,768) and (bits>>28)==0

ROOT_TEXT_NAMES = {'CITATION.cff','.gitignore','.gitattributes','.editorconfig','LICENSE','COPYING','NOTICE'}
BLOCKED_PARTS = {'.git','.env','.ssh','.aws','.config','__pycache__','.pytest_cache', 'node_modules','private_root','private-root','corpus','attachments','raw-chats','chat-export'}
BLOCKED_SUFFIXES = {'.private','.pem','.key','.pfx','.p12','.sqlite','.db','.zip','.tar','.gz','.7z','.pdf','.docx','.xlsx','.png','.jpeg','.jpg'}
# Deliberately do not embed a token-shaped sample in source. Regex strings are only patterns.
SIGNATURES = {
    'private-key': r'-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----',
    'github-token': r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',
    'cloud-access-key': r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'api-key-prefix': r'\b(?:sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[A-Za-z0-9_-]{35})\b',
    'jwt': r'\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',
    'credential-uri': r'(?i)\b(?:https?|postgres(?:ql)?|mongodb(?:\+srv)?|redis|amqp)://[^\s/:@]+:[^\s/@]+@[^\s/]+',
    'bearer-literal': r'(?i)\bBearer\s+[A-Za-z0-9_-]{24,}\b',
    'chat-attachment-id': r'(?i)\b(?:libfile|CalpicoFile|Sentinel)_[A-F0-9]{24,}\b',
    'absolute-workspace-path': r'(?:/workspace[/](?:scratch|shared)/|/home[/]agent/|[A-Za-z]:\\(?:Users|Documents and Settings)\\)',
    'email-address': r'(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',
    'raw-chat-shape': r'(?i)["\'](?:conversation_id|message_id|assistant_message|chat_history|chat_transcript|attachment_id)["\']\s*:',
    'secret-literal-assignment': r'''(?i)\b(?:api[_-]?key|client[_-]?secret|access[_-]?token|password|secret[_-]?key)\s*["']?\s*[:=]\s*["'][^"'\n]{16,}["']''',
    'secret-query-parameter': r'(?i)[?&](?:access_token|api_key|client_secret|password|signature|x-amz-signature)=[A-Za-z0-9%_\-]{12,}'
}

def scan(root: Path):
    root = root.resolve()
    issues=[]; counts=collections.Counter(); extension=collections.Counter()
    def issue(path, family, line=None):
        x={'path':path,'family':family}
        if line is not None: x['line']=line
        issues.append(x)
    # Prune denied directories before descending: never read private payloads or Git object history.
    # The clone's own root .git is worktree metadata, not a released file; skip without opening.
    def blocked(p):
        parts=set(x.lower() for x in p.relative_to(root).parts)
        return (parts & BLOCKED_PARTS or any(x.endswith('.private') or x.endswith('.private.md') for x in parts) or any(x.startswith('.env.') for x in parts))
    files=[]
    for dirname,dirs,names in os.walk(root,followlinks=False):
        here=Path(dirname)
        for name in sorted(dirs):
            child=here/name;rel=child.relative_to(root).as_posix()
            if here==root and name=='.git':dirs.remove(name);counts['worktree_git_metadata_skipped']+=1
            elif child.is_symlink():dirs.remove(name);issue(rel,'symlink')
            elif blocked(child):dirs.remove(name);issue(rel,'blocked-path')
        for name in sorted(names):
            child=here/name
            if here==root and name=='.git':counts['worktree_git_metadata_skipped']+=1;continue
            files.append(child)
    for p in sorted(files):
        rel=p.relative_to(root).as_posix()
        if p.is_symlink():
            issue(rel,'symlink');continue
        if blocked(p) or (rel.startswith('.github/') and rel != CI_WORKFLOW):issue(rel,'blocked-path');continue
        if p.is_dir(): continue
        if not p.is_file(): issue(rel,'special-file');continue
        counts['files']+=1
        suffix=p.suffix.lower();extension[suffix]+=1
        if rel in BANNER_WEBP:
            raw=p.read_bytes();counts['bytes']+=len(raw);counts['editorial_image_files']+=1
            if not approved_banner(raw):issue(rel,'unapproved-banner-structure')
            continue
        if suffix in BLOCKED_SUFFIXES or (suffix not in TEXT_EXT and rel != CI_WORKFLOW and rel not in EXHIBIT_TEXT and not (p.parent==root and p.name in ROOT_TEXT_NAMES)):
            issue(rel,'unexpected-file-type');continue
        raw=p.read_bytes();counts['bytes']+=len(raw)
        try: text=raw.decode('utf-8');counts['utf8_files']+=1
        except UnicodeDecodeError: issue(rel,'non-utf8');continue
        if '\x00' in text: issue(rel,'nul-byte');continue
        if not raw:counts['empty_files']+=1
        for name,pattern in SIGNATURES.items():
            for m in re.finditer(pattern,text):
                issue(rel,name,text.count('\n',0,m.start())+1)
        if suffix=='.svg':
            counts['svg_files']+=1
            try:r=ET.fromstring(raw)
            except ET.ParseError:issue(rel,'svg-xml-error');continue
            counts['svg_xml_valid']+=1
            if '<!DOCTYPE' in text.upper() or '<!ENTITY' in text.upper():issue(rel,'svg-doctype-or-entity')
            for e in r.iter():
                tag=e.tag.rsplit('}',1)[-1].lower()
                if tag in {'script','foreignobject','image','iframe','object','embed'}:issue(rel,'svg-external-media-or-script')
                for key,val in e.attrib.items():
                    local=key.rsplit('}',1)[-1].lower()
                    if local.startswith('on'):issue(rel,'svg-event-handler')
                    if local in {'href','src'} and not val.startswith('#'):issue(rel,'svg-external-reference')
                    if re.search(r'url\(\s*["\']?\s*(?!#)[^)]',val,re.I):issue(rel,'svg-external-css-reference')
                if tag=='style' and re.search(r'@import|url\(\s*["\']?\s*(?!#)[^)]',e.text or '',re.I):issue(rel,'svg-external-css-reference')
    return {'scope':'explicit public candidate files only; no private archive, network, or Git history','status':'REVIEW_REQUIRED' if issues else 'PASS','counts':dict(counts),'extensions':dict(sorted(extension.items())),'findings':issues,'limitations':'Pattern and structural checks only; absence of matches is not proof of no secrets, hidden data, closed identifiers or third-party rights.'}

def self_test():
    """Generated fake strings are isolated in temporary fixture directories only."""
    cases={
        'private-key': ('example.md', '-'*5+'BEGIN '+'PRIVATE KEY'+'-'*5),
        'github-token': ('example.md','gh'+'p_'+'a'*36),
        'email-address': ('example.md','synthetic'+'@'+'example.invalid'),
        'chat-attachment-id': ('example.md','lib'+'file_'+'a'*32),
        'raw-chat-shape': ('example.json','{"conversation'+'_id":"synthetic-only"}'),
        'absolute-workspace-path': ('example.md','/workspace'+'/scratch/'+'synthetic'),
        'secret-query-parameter': ('example.md','https://example.invalid/?access_'+'token='+'x'*16),
        'secret-literal-assignment': ('example.md','api'+'_key='+chr(34)+'x'*20+chr(34)),
        'blocked-path': ('notes.private.md','local-only'),
        'email-address-bib': ('references.bib','synthetic'+'@'+'example.invalid'),
        'unexpected-file-type': ('payload.zip','not an archive'),
        'unexpected-file-type-html': ('unscoped.html','<p>synthetic</p>'),
        'unexpected-file-type-webp': ('unscoped.webp','synthetic unapproved raster'),
        'svg-external-media-or-script': ('image.svg','<svg xmlns="http://www.w3.org/2000/svg"><'+'script'+'>1</'+'script'+'></svg>'),
        'svg-external-reference': ('image.svg','<svg xmlns="http://www.w3.org/2000/svg"><use href="https://example.invalid/visual.svg"/></svg>'),
    }
    passed=[]
    for family,(name,synthetic) in cases.items():
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/name).write_text(synthetic,encoding='utf-8');res=scan(root)
            assert res['status']=='REVIEW_REQUIRED' and (family.removesuffix('-bib').removesuffix('-html').removesuffix('-webp')) in {v['family'] for v in res['findings']},family
            assert synthetic not in json.dumps(res), 'scan emits fixture value'
            passed.append(family)
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);(root/'example.md').write_text('Synthetic public citation: https://example.invalid/article.');metadata=root/'.git';metadata.mkdir();(metadata/'tmp').write_text('not public candidate data');res=scan(root);assert res['status']=='PASS' and res['counts']['worktree_git_metadata_skipped']==1 and res['counts']['files']==1
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);(root/'references.bib').write_text('@misc{Sample, title={Synthetic reference}}');res=scan(root);assert res['status']=='PASS' and res['counts']['utf8_files']==1
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);p=root/'docs/exhibition/index.html';p.parent.mkdir(parents=True);p.write_text('<p>synthetic local exhibit</p>');res=scan(root);assert res['status']=='PASS' and res['counts']['utf8_files']==1
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);p=root/'docs/plates/palpatine-banner-dark.webp';p.parent.mkdir(parents=True);p.write_bytes(b'RIFF-not-a-WebP');res=scan(root)
        assert any(v['family']=='unapproved-banner-structure' for v in res['findings'])
        passed.append('unapproved-banner-structure')
    return {'status':'PASS','negative_fixture_count':len(passed),'rejected_families':passed,'clean_positive_fixture_count':3,'scope':'constructed fake data and local temporary directories only'}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('root',type=Path,nargs='?');parser.add_argument('--self-test',action='store_true');args=parser.parse_args()
    if args.self_test: print(json.dumps(self_test(),ensure_ascii=False,indent=2));return
    if args.root is None or not args.root.is_dir(): parser.error('expected candidate directory')
    result=scan(args.root);print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(0 if result['status']=='PASS' else 1)
if __name__=='__main__':main()
