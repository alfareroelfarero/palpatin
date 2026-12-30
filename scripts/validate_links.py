#!/usr/bin/env python3
"""Offline Markdown/SVG link, anchor and bilingual structural integrity audit.

This scanner implements the repository's Markdown subset, including fenced and inline
code, comments, Markdown balanced destinations and reference definitions, HTML links,
ATX/setext headings, duplicate Unicode slugs, explicit IDs, and SVG URI fragments.
It is not a browser/GitHub renderer, semantic translation review, or HTTP verifier.
"""
from __future__ import annotations
import argparse, collections, html, json, re, sys, unicodedata, xml.etree.ElementTree as ET
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

NS = '{http://www.w3.org/2000/svg}'
SAFE_EXTERNAL = {'http', 'https', 'mailto', 'tel'}
REFDEF = re.compile(r'^ {0,3}\[([^\]]+)\]:\s*(<[^>]*>|[^\s]+)(?:\s+.*)?$')
ATX = re.compile(r'^ {0,3}(#{1,6})[ \t]+(.+?)\s*$')
SETEXT = re.compile(r'^ {0,3}(=+|-+)\s*$')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')

def unescape_md(s):
    return re.sub(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]\\^_`{|}~])', r'\1', s)

def key(s): return ' '.join(s.split()).casefold()

def blank(s): return re.sub(r'[^\n]', ' ', s)

def active_lines(s):
    """Mask comments, fenced code and inline code, except headings keep inline content."""
    s=re.sub(r'<!--.*?(?:-->|\Z)',lambda m:blank(m.group()),s,flags=re.S)
    out=[]; fence=None; indented=False
    for n,line in enumerate(s.splitlines(),1):
        match=FENCE.match(line)
        if fence:
            if match and match.group(1)[0]==fence[0] and len(match.group(1))>=len(fence) and not match.group(2).strip(): fence=None
            out.append((n,''));continue
        if match:
            fence=match.group(1);out.append((n,''));continue
        # GFM permits indented continuation links under list items; preserve those.
        # Four-space or tab indented standalone code outside lists is conservatively masked.
        is_indent=line.startswith('\t') or line.startswith('    ')
        if is_indent and (indented or not out or not out[-1][1].strip()):
            indented=True;out.append((n,''));continue
        if line.strip():indented=False
        out.append((n,line))
    return out

def mask_inline(s):
    """Only a matching run of backticks closes a code span; preserve line offsets."""
    out=list(s);i=0
    while i<len(s):
        if s[i]!='`': i+=1;continue
        a=i
        while i<len(s) and s[i]=='`': i+=1
        n=i-a;j=i
        while j<len(s):
            if s[j]!='`': j+=1;continue
            b=j
            while j<len(s) and s[j]=='`': j+=1
            if j-b==n:
                for k in range(a,j): out[k]=' '
                i=j;break
        else:continue
    return ''.join(out)

def slug(text):
    """Approximate GitHub slugger Unicode behavior: retain letters, marks, digits, _ and -.
    Remove formatting, HTML tags and punctuation/symbols; preserve repeated spaces as
    repeated hyphens (e.g. 'A — B' -> 'a--b'). Explicit IDs are tracked separately.
    """
    text=re.sub(r'!?\[([^\]]+)\]\([^)]*\)',r'\1',text)
    text=re.sub(r'<[^>]+>','',text)
    text=html.unescape(unescape_md(text)).strip().lower()
    # Emphasis markers are formatting, but literal underscores inside words persist.
    text=re.sub(r'(?<!\w)([*_]{1,3})(?=\S)(.*?)\1(?!\w)',r'\2',text)
    result=[]
    for c in text:
        if c in '-_': result.append(c)
        elif c.isspace(): result.append('-')
        elif unicodedata.category(c)[0] in 'LMN': result.append(c)
    return ''.join(result)

@dataclass(frozen=True)
class Link:
    line:int; target:str; kind:str; alt:str|None=None

class H(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.links=[];self.ids=[];self.errors=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);line=self.getpos()[0]
        if 'id' in a and a['id']: self.ids.append((line,a['id']))
        if tag=='a' and a.get('name'): self.ids.append((line,a['name']))
        if tag=='img' and ('alt' not in a or not (a['alt'] or '').strip()): self.errors.append((line,'missing-image-alt','HTML img lacks nonempty alt'))
        for k in ('href','src','poster'):
            if k in a and a[k] is not None: self.links.append(Link(line,a[k],f'html-{k}',a.get('alt') if tag=='img' else None))
        if 'srcset' in a and a['srcset']:
            # Current srcsets are local SVG URLs; data URLs deliberately not inferred.
            for item in a['srcset'].split(','):
                fields=item.strip().split()
                if fields:self.links.append(Link(line,fields[0],'html-srcset'))
    handle_startendtag=handle_starttag

def balanced(s,i,left,right):
    if i>=len(s) or s[i]!=left:return None
    n=1;j=i+1
    while j<len(s):
        if s[j]=='\\':j+=2;continue
        if s[j]==left:n+=1
        elif s[j]==right:
            n-=1
            if not n:return s[i+1:j],j+1
        j+=1
    return None

def destination(s):
    s=s.strip()
    if s.startswith('<'):
        end=s.find('>')
        return s[1:end] if end!=-1 else None
    # Destination can contain balanced parentheses and escaped spaces, followed by title.
    out=[];i=0
    while i<len(s):
        if s[i]=='\\' and i+1<len(s):out.append(s[i+1]);i+=2;continue
        if s[i].isspace():break
        out.append(s[i]);i+=1
    return ''.join(out)

class Markdown:
    def __init__(self,text):
        lines=active_lines(text);self.headings=[];self.anchors=set();self.links=[];self.errors=[]
        defs={};defs_lines=set()
        for n,s in lines:
            m=REFDEF.match(s)
            if m:
                defs.setdefault(key(m[1]),(n,destination(m[2])))
                defs_lines.add(n)
        for idx,(n,s) in enumerate(lines):
            m=ATX.match(s)
            if m:
                heading=re.sub(r'\s+#+\s*$','',m[2]);self.headings.append((n,len(m[1]),heading))
            elif SETEXT.match(s) and idx and lines[idx-1][1].strip() and not ATX.match(lines[idx-1][1]) and not lines[idx-1][1].startswith(('>','- ','* ','|','    ','\t')):
                self.headings.append((lines[idx-1][0],1 if s.lstrip().startswith('=') else 2,lines[idx-1][1].strip()))
        # Use the actual source lines, with fenced/inline code masked, to retain locations.
        masked='\n'.join(mask_inline(s) for _,s in lines)
        h=H();h.feed(masked);self.links.extend(h.links);self.errors.extend(h.errors)
        for n,x in h.ids:
            if x in self.anchors:self.errors.append((n,'duplicate-explicit-anchor',x))
            self.anchors.add(x)
        # Duplicate slug generation follows GitHub's occupied-anchor rule.
        for n,lev,title in self.headings:
            base=slug(title);x=base;i=0
            while x in self.anchors:i+=1;x=f'{base}-{i}'
            if x:self.anchors.add(x)
        # Parse active lines with original text to preserve inline code within link labels.
        # The masked version is used only to detect opening/closing delimiters.
        for n,s in lines:
            if n in defs_lines:continue
            ms=mask_inline(s);i=0
            while i<len(ms):
                if ms[i]!='[' or (i>0 and ms[i-1]=='\\'):i+=1;continue
                label=balanced(ms,i,'[',']')
                if not label:i+=1;continue
                _,j=label;label_text=s[i+1:j-1];image=i>0 and s[i-1]=='!';link=None
                if j<len(ms) and ms[j]=='(':
                    dest=balanced(ms,j,'(',')')
                    if dest:
                        _,end=dest;link=destination(s[j+1:end-1]);j=end
                    else:
                        self.errors.append((n,'unclosed-markdown-destination',s[i:i+100]));i=j;continue
                elif j<len(ms) and ms[j]=='[':
                    ref=balanced(ms,j,'[',']')
                    if ref:
                        rid,end=ref;rid=s[j+1:end-1] or label_text
                        if key(rid) in defs:link=defs[key(rid)][1];j=end
                        else:
                            # Unresolved full reference is not active in GFM; retain untested count.
                            i=j;continue
                elif key(label_text) in defs:link=defs[key(label_text)][1]
                if link is not None:
                    self.links.append(Link(n,link,'md-image' if image else 'md-link',label_text if image else None))
                    if image and not label_text.strip():self.errors.append((n,'missing-image-alt','Markdown image lacks nonempty alt'))
                i=j
        # Definitions not actually used are not active links; no check on hypothetical references.

class Audit:
    def __init__(self,root):self.root=root.resolve();self.md={};self.svg={};self.errors=[];self.counts=collections.Counter();self.ext=collections.Counter()
    def fail(self,p,line,kind,target):self.errors.append(dict(file=p.relative_to(self.root).as_posix(),line=line,kind=kind,target=target))
    def read_svg(self,p):
        if p in self.svg:return self.svg[p]
        try:root=ET.parse(p).getroot()
        except ET.ParseError as e:self.fail(p,e.position[0],'invalid-svg-xml',str(e));self.svg[p]=(set(),[]);return self.svg[p]
        ids=set();links=[]
        if root.tag!=NS+'svg':self.fail(p,1,'not-svg-root',root.tag)
        if root.get('role')!='img' or not (root.findtext(NS+'title') or '').strip() or not (root.findtext(NS+'desc') or '').strip():self.fail(p,1,'svg-accessible-name-description','role/title/desc missing')
        for e in root.iter():
            x=e.get('id')
            if x:
                if x in ids:self.fail(p,1,'duplicate-svg-id',x)
                ids.add(x)
            for k,v in e.attrib.items():
                if k.split('}')[-1] in ('href','src'):links.append(Link(1,v,'svg-uri'))
                for ref in re.findall(r'url\(\s*[\'\"]?([^\)\'\"]+)[\'\"]?\s*\)',v):links.append(Link(1,ref.strip(),'svg-css-url'))
            if e.tag==NS+'style' and e.text:
                for ref in re.findall(r'url\(\s*[\'\"]?([^\)\'\"]+)[\'\"]?\s*\)',e.text):links.append(Link(1,ref.strip(),'svg-style-url'))
        self.svg[p]=(ids,links);return self.svg[p]
    def read_md(self,p):
        if p not in self.md:self.md[p]=Markdown(p.read_text(encoding='utf-8'))
        return self.md[p]
    def resolve(self,p,l):
        v=l.target.strip();self.counts['links']+=1
        try:u=urlsplit(v)
        except ValueError:self.fail(p,l.line,'malformed-uri',v);return
        if u.scheme or u.netloc:
            scheme=u.scheme.lower() or 'https'
            if scheme in SAFE_EXTERNAL:self.ext[scheme]+=1
            else:self.fail(p,l.line,'unsupported-uri-scheme',v)
            return
        self.counts['local_links']+=1
        file=unquote(u.path);frag=unquote(u.fragment)
        if not v:self.fail(p,l.line,'empty-target',v);return
        if file.startswith('/') or '\x00' in file:self.fail(p,l.line,'invalid-local-path',v);return
        q=(p.parent/file).resolve() if file else p.resolve()
        if not q.is_relative_to(self.root):self.fail(p,l.line,'path-escapes-root',v);return
        if not q.exists():self.fail(p,l.line,'missing-path',v);return
        if not frag:return
        self.counts['local_fragments']+=1
        if q.is_dir():
            q=q/'README.md'
            if not q.is_file():self.fail(p,l.line,'fragment-on-directory-without-readme',v);return
        if q.suffix.lower() in ('.md','.markdown'):
            if frag not in self.read_md(q).anchors:self.fail(p,l.line,'missing-markdown-anchor',v)
        elif q.suffix.lower()=='.svg':
            if frag not in self.read_svg(q)[0]:self.fail(p,l.line,'missing-svg-anchor',v)
        elif (m:=re.fullmatch(r'L([1-9]\d*)(?:-L([1-9]\d*))?',frag)):
            try:n=len(q.read_text(encoding='utf-8').splitlines())
            except UnicodeError:self.fail(p,l.line,'line-anchor-on-binary',v);return
            start=int(m[1]);end=int(m[2] or m[1])
            if not 1<=start<=end<=n:self.fail(p,l.line,'invalid-line-anchor',v)
        else:self.fail(p,l.line,'unsupported-local-fragment',v)
    def parity(self):
        r=self.root
        en,ru=r/'README.md',r/'README.ru.md'
        if not en.is_file() or not ru.is_file():self.fail(en,1,'root-language-pair-missing','README.md / README.ru.md');return
        self.counts['root_language_pair']=1
        # Structural parity only; translations may differ in wording.
        def targets(p):
            a=set()
            for l in self.read_md(p).links:
                s=l.target
                if s.startswith('#') or s in ('README.md','README.ru.md'):continue
                s=s.replace('docs/editorial/guide/ru/','docs/editorial/guide/en/')
                s=s.replace('docs/atlas-v2/interfaces-ru','docs/atlas-v2/interfaces').replace('docs/atlas-v2/relations.ru.md','docs/atlas-v2/relations.md').replace('docs/atlas-v2/cycle-ru','docs/atlas-v2/cycle').replace('docs/atlas-v2/decision-map-ru','docs/atlas-v2/decision-map').replace('docs/atlas-v2/walk.ru.md','docs/atlas-v2/walk.md').replace('docs/atlas-v2/gallery.ru.md','docs/atlas-v2/gallery.md')
                s=re.sub(r'^(docs/editorial/figures/(?:architecture|decision|evidence|receipts))-ru(?=-dark\.svg$|\.svg$)',r'\1',s)
                s=re.sub(r'^(docs/editorial/architecture/(?:public-flow|public-landscape|reference-design|interface-index))-ru(?=-dark\.svg$|\.svg$)',r'\1',s)
                a.add(re.sub(r'(cover|map|retraction)-ru(?=-dark|\.svg)',r'\1',s))
            return a
        if targets(en)!=targets(ru):self.fail(en,1,'root-parity-targets',json.dumps({'en_only':sorted(targets(en)-targets(ru)),'ru_only':sorted(targets(ru)-targets(en))},ensure_ascii=False))
        if [x[1] for x in self.read_md(en).headings]!=[x[1] for x in self.read_md(ru).headings]:self.fail(en,1,'root-parity-heading-structure','EN/RU heading depth mismatch')
        cat=r/'docs/visual-atlas/atlas_catalog.json'
        if cat.is_file():
            data=json.loads(cat.read_text());all_ids=set()
            for f in data['figures']:
                fid=f['id']; all_ids.add(fid)
                if not all(str(f.get(k,'')).strip() for k in ('title_en','title_ru','takeaway_en','takeaway_ru','alt_en','alt_ru')):self.fail(cat,1,'figure-language-fields',fid)
                page=cat.parent/(f['category'].lower()+'.md')
                if not page.is_file():self.fail(cat,1,'figure-category-missing',fid);continue
                body=page.read_text();m=re.search(r'^## '+re.escape(fid)+r'\s*$\n(.*?)(?=^## |\Z)',body,re.M|re.S)
                if not m:self.fail(page,1,'figure-heading-missing',fid);continue
                block=m.group(1)
                if f['title_en'] not in block or f['title_ru'] not in block or not all(f[k] in block for k in ('takeaway_en','takeaway_ru')):self.fail(page,1,'figure-language-transcript-drift',fid)
                # Rendered category source must expose both themes and bilingual alt.
                expected={f['svg_light'],f['svg_dark']};links=Markdown(block).links
                if not expected<={l.target for l in links}:self.fail(page,1,'figure-theme-link-missing',fid)
                if not any(l.alt and f['alt_en'] in l.alt and f['alt_ru'] in l.alt for l in links):self.fail(page,1,'figure-bilingual-alt-drift',fid)
                self.counts['atlas_bilingual_figures']+=1
            idx=Markdown((cat.parent/'README.md').read_text()); index_targets={l.target for l in idx.links}
            if not all(any(t.endswith('#'+fid.lower()) for t in index_targets) for fid in all_ids):self.fail(cat,1,'atlas-index-figure-missing','one or more figure IDs not indexed')
        journeys=r/'docs/reader-paths/reader_journeys.md';mapping=r/'docs/reader-paths/reading_map.json'
        if journeys.is_file() and mapping.is_file():
            text=journeys.read_text();data=json.loads(mapping.read_text());expected=[f'L{i}' for i in range(7)]
            if [x['id'] for x in data['levels']]!=expected or re.findall(r'^## (L\d+)\s*$',text,re.M)!=expected:self.fail(journeys,1,'reader-level-parity','expected L0..L6')
            for level in expected:
                m=re.search(r'^## '+level+r'\s*$\n(.*?)(?=^## |\Z)',text,re.M|re.S)
                if not m or not re.search(r'[A-Za-z]{3}',m[1]) or not re.search(r'[А-Яа-яЁё]{3}',m[1]):self.fail(journeys,1,'reader-level-language-missing',level)
                self.counts['bilingual_reader_levels']+=1
        change,release=r/'CHANGELOG.md',r/'RELEASE.md'
        if change.is_file() and release.is_file():
            c=re.search(r'^## (\d+\.\d+(?:\.\d+)?)\b',change.read_text(),re.M);d=re.search(r'^# .*?Edition (\d+\.\d+(?:\.\d+)?)\b',release.read_text(),re.M)
            if not c or not d or c[1]!=d[1]:self.fail(release,1,'release-version-mismatch','CHANGELOG first section vs RELEASE heading')
            else:self.counts['matching_release_version']=1
    def run(self,parity=True):
        files=sorted(p for p in self.root.rglob('*') if p.is_file() and not any(x in ('.git','__pycache__') for x in p.relative_to(self.root).parts))
        for p in files:
            if p.suffix.lower() in ('.md','.markdown'):
                m=self.read_md(p);self.counts['markdown_files']+=1;self.counts['headings']+=len(m.headings)
                for n,k,t in m.errors:self.fail(p,n,k,t)
                for l in m.links:self.resolve(p,l)
            elif p.suffix.lower()=='.svg':
                self.counts['svg_files']+=1
                for l in self.read_svg(p)[1]:self.resolve(p,l)
        if parity:self.parity()
        return {'status':'PASS' if not self.errors else 'FAIL','counts':dict(self.counts),'external_links_not_fetched':dict(self.ext),'issues':self.errors,'limits':['Offline Markdown subset and Unicode slug approximation; not GitHub rendered DOM or external HTTP','Bilingual structural parity, not semantic translation quality','XML element source positions unavailable in stdlib; SVG URI errors point at line 1']}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--no-parity',action='store_true');a=p.parse_args();result=Audit(a.root).run(not a.no_parity);print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result['status']=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())
