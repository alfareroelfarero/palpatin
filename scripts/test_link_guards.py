#!/usr/bin/env python3
"""Deterministic negative and positive fixtures for validate_links.py (no repo writes)."""
from pathlib import Path
import json, tempfile, shutil, sys
sys.dont_write_bytecode=True
from validate_links import Audit, Markdown, slug

SV='<svg xmlns="http://www.w3.org/2000/svg" role="img"><title>Demo</title><desc>Diagram</desc><defs><marker id="edge"/></defs><path marker-end="url(#edge)"/><g id="node"/></svg>'
BASE='''# Начало
[Repeat](#повтор-1) [Collision](#повтор-2) [Collision two](#повтор-1-1)

## Повтор
## Повтор
## Повтор-1
## Повтор

## **Важный** `термин` — пример
[Heading with formatting](#важный-термин--пример)

Setext title
===========
[Setext](#setext-title)

<a id="manual-id"></a><a name="legacy"></a>
[Explicit](#manual-id) [Legacy](#legacy)
[Percent unicode](#%D0%BF%D0%BE%D0%B2%D1%82%D0%BE%D1%80)
[Encoded path](encoded%20space.md#target)
[Balanced](a(b).md#heading)
[Reference][target-ref] [target-ref][] [target-ref]
[target-ref]: target.md#there "example title"

![Graph](graph.svg#node)
<picture><source srcset="graph.svg 1x, graph.svg 2x"><img src="graph.svg" alt="A meaningful alt"></picture>

[External](https://example.invalid/not-checked)
[Line range](lines.txt#L1-L2)

`[inline code fake](missing-inline.md)`
<!-- [comment fake](missing-comment.md) -->
```md
[code fake](missing-fenced.md)
## fake-heading
```
~~~md
[fake](missing-tilde.md)
~~~

    [indented code](missing-indented.md)
    [second code line](missing-second-indented.md)
'''

def fixture(root:Path):
    (root/'README.md').write_text(BASE,encoding='utf-8')
    (root/'target.md').write_text('# There\n',encoding='utf-8')
    (root/'encoded space.md').write_text('# Target\n',encoding='utf-8')
    (root/'a(b).md').write_text('# Heading\n',encoding='utf-8')
    (root/'lines.txt').write_text('one\ntwo\n',encoding='utf-8')
    (root/'graph.svg').write_text(SV,encoding='utf-8')

def main():
    cases=[]
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);fixture(root)
        result=Audit(root).run(False)
        assert result['status']=='PASS',result['issues']
        assert result['external_links_not_fetched']=={'https':1}
        m=Markdown(BASE); assert {'повтор','повтор-1','повтор-1-1','повтор-2','manual-id','legacy','важный-термин--пример','setext-title'}<=m.anchors
        assert 'fake-heading' not in m.anchors
        cases.append({'case':'positive Unicode/duplicate/explicit/reference/encoded/balanced/alt/SVG/css/line/ignored-code fixture','status':'PASS','links':result['counts']['links']})
    mutations=[
        ('missing-file','missing-path','[bad](missing.md)'),
        ('missing-fragment','missing-markdown-anchor','[bad](target.md#unknown)'),
        ('path-escape','path-escapes-root','[bad](../unapproved.md)'),
        ('missing-alt','missing-image-alt','![](graph.svg)'),
        ('html-missing-alt','missing-image-alt','<img src="graph.svg">'),
        ('html-anchor','missing-markdown-anchor','<a href="target.md#unknown">bad</a>'),
        ('duplicate-html-anchor','duplicate-explicit-anchor','<a id="manual-id"></a>'),
        ('unsupported-scheme','unsupported-uri-scheme','[bad](javascript:alert(1))'),
        ('missing-svg-id','missing-svg-anchor','[bad](graph.svg#missing)'),
        ('invalid-line-range','invalid-line-anchor','[bad](lines.txt#L2-L5)'),
        ('unclosed-destination','unclosed-markdown-destination','[bad](target.md'),
        ('empty-target','empty-target','[bad]()'),
    ]
    for name,kind,append in mutations:
        with tempfile.TemporaryDirectory() as t:
            r=Path(t);fixture(r)
            with (r/'README.md').open('a',encoding='utf8') as f:f.write('\n'+append+'\n')
            result=Audit(r).run(False); assert result['status']=='FAIL' and kind in {e['kind'] for e in result['issues']},(name,result)
            cases.append({'case':name,'expected_error':kind,'status':'PASS'})
    for name,kind,svg in [('invalid-svg','invalid-svg-xml','<svg>'),('missing-svg-css-target','missing-svg-anchor',SV.replace('url(#edge)','url(#unavailable)')),('duplicate-svg-id','duplicate-svg-id',SV.replace('id="node"','id="edge"')),('missing-svg-description','svg-accessible-name-description',SV.replace('<desc>Diagram</desc>',''))]:
        with tempfile.TemporaryDirectory() as t:
            r=Path(t);fixture(r);(r/'graph.svg').write_text(svg,encoding='utf8'); result=Audit(r).run(False)
            assert result['status']=='FAIL' and kind in {e['kind'] for e in result['issues']},(name,result)
            cases.append({'case':name,'expected_error':kind,'status':'PASS'})
    with tempfile.TemporaryDirectory() as t:
        r=Path(t);(r/'README.md').write_text('# EN\n[RU](README.ru.md)\n[Release](RELEASE.md)\n');(r/'README.ru.md').write_text('# RU\n[EN](README.md)\n');(r/'CHANGELOG.md').write_text('## 1.13 — draft\n');(r/'RELEASE.md').write_text('# PALPATINE — Public Research Edition 1.12 / draft\n')
        result=Audit(r).run(True); assert result['status']=='FAIL'; assert {'root-parity-targets','release-version-mismatch'}<={e['kind'] for e in result['issues']},result
        cases.append({'case':'root-parity and release-version-drift','status':'PASS','expected_error':['root-parity-targets','release-version-mismatch']})
    print(json.dumps({'status':'PASS','cases':len(cases),'results':cases,'scope':'Local synthetic fixture checks; not live GitHub/HTTP or semantic translation testing'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
