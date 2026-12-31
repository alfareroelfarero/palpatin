#!/usr/bin/env python3
"""Editorial structural regression controls on copied inputs; not a language model evaluator."""
import re,copy,json,importlib.util,sys,tempfile,shutil
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('editorial_renderer',Path(__file__).with_name('generate-international-readme.py'));r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
c=r.load(ROOT,'docs/editorial/readme_content.json')
out=r.render(ROOT,c)
for path,data in out.items():assert (ROOT/path).read_bytes()==data
assert r.render(ROOT,c)==out
def check_walkthrough():
 """Compare the published examples with the CLI and the frozen case records."""
 import subprocess
 def run(*args):
  return subprocess.check_output([sys.executable,*args],cwd=ROOT,text=True)
 simulator='docs/agent-lifecycle/scenario_simulator/simulate.py'
 cases=r.load(ROOT,'docs/agent-lifecycle/scenario_tests/acceptance_result.json')['results']
 published=[out[path].decode() for path in ('README.md','README.ru.md')]
 for lang,page in zip(('en','ru'),published):
  assert "python3 scripts/recount_atlas.py" in page.splitlines()
  assert "node research/unified-core-epistemic-model.mjs" in page.splitlines()
  lines=run('scripts/quickstart.py','--lang',lang).splitlines()
  assert '\n'.join(lines[2:4]) in page
  prefix=f'docs/editorial/guide/{lang}/'
  assert page.index(prefix+'outcome') < page.index("python3 scripts/quickstart.py") < page.index(prefix+'public-flow') < page.index(prefix+'interfaces') < page.index(prefix+'decision-map')
  visible=re.sub(r'<details(?:\s[^>]*)?>.*?</details>', '', page, flags=re.S)
  assert len(re.findall(r'component_catalog\.md#v\d\d--',visible))==28
  assert len(set(re.findall(r'runs/([a-z]+)\.stdout\.json',visible)))==17
  from readme_chapters import PROJECTS
  assert all(f'(https://github.com/{project[1]})' in visible for project in PROJECTS)
  assert len(PROJECTS)==8
  assert all(f'T{i:02}' in visible for i in range(1,19))
  assert len(re.findall(r'<picture>',page))==10
  assert len(re.findall(r'^```mermaid$',page,re.M))>=5
  assert len(re.findall(r'^```math$',page,re.M))==5
  assert page.count('> [!IMPORTANT]')==1
  assert ('# PALPATINE — Architecture Atlas' if lang=='en' else '# PALPATINE — архитектурный атлас') in page
  assert 'id="'+r.anchor(c["blocks"][0]["heading_"+lang])+'"' in page
  assert 'id="technology-map"' in page
  assert 'docs/editorial/guide/atlas-badges.svg' in page
  assert 'actions/workflows/validate.yml/badge.svg?branch=main' in page
  assert 'methodology/ewtar2/demo_packet.json' in page
  assert 'UNANIMOUS_CLOSED_MODEL' in page
  assert 'docs/exhibition/README.md' in page
  for i,pic in enumerate(re.findall(r'<picture>(.*?)</picture>',page,re.S)):
   if i:
    small=re.findall(r'<source media="\(max-width: 640px\) and \(prefers-color-scheme: (?:dark|light)\)" srcset="([^"]+)">',pic)
    assert len(small)==2 and small[0].endswith('-compact-dark.svg') and small[1].endswith('-compact.svg')
    assert all((ROOT/item).is_file() for item in small)
    assert pic.index(small[0]) < pic.index(small[1]) < pic.index('<source media="(prefers-color-scheme: dark)"')
   dark,light=re.findall(r'<source media="\(prefers-color-scheme: (?:dark|light)\)" srcset="([^"]+)">',pic)
   assert 'dark.' in dark and 'dark.' not in light and f'<img src="{light}"' in pic
   assert (ROOT/dark).is_file() and (ROOT/light).is_file()
  lab,=re.findall(r'```python\n(.*?)\n```',page,re.S)
  assert run('-B','-c',lab).splitlines()==['48 0','72 0','73 10','84 120']
 for fault in ('deny_review','lost_receipt','abort_after_commit'):
  assert all(f'python3 -X utf8 {simulator} --fault {fault}' in page for page in published)
  case=next(x for x in cases if x['fault']=={fault:True})
  result=json.loads(run(simulator,'--fault',fault))
  assert result['state']==case['terminal']
  assert len(result['local_knowledge'])==case['knowledge_count']
  for key in ('mock_tool_attempts','mock_effect_count','reconcile_probes'):
   assert result[key]==case[key]
check_walkthrough()

cases=[]
def reject(name,mutate):
 x=copy.deepcopy(c);mutate(x)
 try:r.render(ROOT,x)
 except ValueError:cases.append(name);return
 raise AssertionError('unexpectedly accepted '+name)
reject('missing block',lambda x:x['blocks'].pop())
reject('duplicate block',lambda x:x['blocks'][0].update(id='B02'))
reject('unmapped metric',lambda x:x['blocks'][1].update(en=x['blocks'][1]['en']+' {{unknown_metric}}',ru=x['blocks'][1]['ru']+' {{unknown_metric}}'))
reject('metric parity mismatch',lambda x:x['blocks'][1].update(ru=x['blocks'][1]['ru'].replace('{{sources}}','129',1)))
reject('interface ID drift',lambda x:x['blocks'][2].update(ru=x['blocks'][2]['ru'].replace('I08','I09',1)))
reject('explicit ID drift',lambda x:x['blocks'][5].update(ru=x['blocks'][5]['ru'].replace('T16','T99',1)))
reject('shared target missing',lambda x:x['blocks'][0]['links'][0].update(path='does-not-exist.md'))
reject('unsafe external path',lambda x:x['blocks'][0]['links'][0].update(path='../README.md'))
reject('obsolete anchor lost',lambda x:x['blocks'][4].update(heading_en='Other heading'))
reject('duplicate headings',lambda x:x['blocks'][1].update(heading_en=x['blocks'][0]['heading_en']))
def unordered(x):
 for k in ('en','ru'):
  x['blocks'][5][k]=x['blocks'][5][k].replace('T01','TEMP').replace('T02','T01').replace('TEMP','T02')
reject('trace reordering both languages',unordered)
print(json.dumps({'status':'PASS','baseline_exact_projections':len(out),'independent_rerender_equal':True,'rejected_mutations':len(cases),'cases':cases,'scope':'structural parity and preservation controls, not automatic translation assessment'}))
