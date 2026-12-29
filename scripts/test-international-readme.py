#!/usr/bin/env python3
"""Editorial structural regression controls on copied inputs; not a language model evaluator."""
import copy,json,importlib.util,sys,tempfile,shutil
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('editorial_renderer',Path(__file__).with_name('generate-international-readme.py'));r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
c=r.load(ROOT,'docs/editorial/readme_content.json')
out=r.render(ROOT,c)
for path,data in out.items():assert (ROOT/path).read_bytes()==data
assert r.render(ROOT,c)==out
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
