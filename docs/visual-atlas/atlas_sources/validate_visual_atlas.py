#!/usr/bin/env python3
"""Read-only validation of catalogue, scope, links, classifications and regenerated SVGs."""
from pathlib import Path
import collections,json,re,hashlib,subprocess,tempfile,sys,xml.etree.ElementTree as ET
D=Path(__file__).resolve().parents[1];ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'docs/reader-paths'))
from validate_readers import check_link
c=json.loads((D/'atlas_catalog.json').read_text());fs=c['figures'];counts=collections.Counter();cache={}
assert len(fs)==40 and len(c['categories'])==10 and len(c['legacy_figures'])==13
assert collections.Counter(f['category'] for f in fs)=={x['id']:x['count'] for x in c['categories']}
assert len({f['id'] for f in fs})==40
kind={'FACT','INDIRECT_TRACE','LOGICAL_RECONSTRUCTION','HYPOTHESIS','UNKNOWN'}
origin={'PUBLIC_SOURCE','VENDOR_PUBLIC','RESEARCH_SYNTHESIS','OWN_DESIGN','MODEL_RESULT','ILLUSTRATIVE'}
reviews={'OWN_DESIGN_ONLY','PROPOSED_SOURCE_CONTEXT','UNKNOWN_UNCHANGED','HYPOTHESIS_UNCHANGED','MODEL_RESULT_BOUNDED','MIXED_CONTEXT','REVIEWED_PUBLIC_CONTRACT'}
for f in fs:
 assert f['alt_en'] and f['alt_ru'] and f['scope'] and f['historical_cutoff']=='2026-08-23' and f['source_review_date']=='2026-12-27'
 assert json.loads((D/f['editable_source']).read_text())['figures']==[f]
 ids={n['id'] for n in f['nodes']};assert len(ids)==len(f['nodes'])
 for e in f['edges']:assert e['from'] in ids and e['to'] in ids
 for row in [f]+f['nodes']+f['edges']:
  assert set(row['refs'])=={l['ref'] for l in row['reference_locators']}
  for l in row['reference_locators']:
   p=(ROOT/l['path']).resolve();assert p.is_relative_to(ROOT) and p.is_file(),l
   if 'json_pointer' in l:
    if p not in cache:cache[p]=json.loads(p.read_text())
    z=cache[p]
    for key in l['json_pointer'].split('/')[1:]:z=z[int(key)] if isinstance(z,list) else z[key]
    assert z['id']==l['ref'] and l['record_status']==z.get('status',z.get('scope','ILLUSTRATIVE_SYNTHETIC_ONLY'))
    if 'source_id' in l:assert l['source_id']==z['source_id'] and z['source_id'] in row['refs']
    counts['pointers']+=1
   elif 'heading' in l:
    assert re.search(r'^## '+re.escape(l['heading'])+'$',p.read_text(),re.M);counts['headings']+=1
   else:counts['artifact_paths']+=1
  if row is not f:
   assert row['epistemic'] in kind and row['origin'] in origin and row['review_status'] in reviews
   counts['tagged_node_edge']+=1
   if row['review_status']=='PROPOSED_SOURCE_CONTEXT' and row['epistemic']=='FACT':counts['proposed_fact_types']+=1
   if row['review_status']=='REVIEWED_PUBLIC_CONTRACT':
    o=[l for l in row['reference_locators'] if l['kind']=='observations'];assert o and all(l['record_status']=='PUBLISHED_CONTRACT_OBSERVED' for l in o)
 if f['kind']=='bars':
  for n in f['nodes']:assert 0<=n['value']<=n['denominator'] and n['denominator']>0
ns='{http://www.w3.org/2000/svg}'
g=fs[0];assert g['id']=='G01' and {n['epistemic'] for n in g['nodes']}=={e['epistemic'] for e in g['edges']}==kind
svgs=[D/f[k] for f in fs for k in ('svg_light','svg_dark')];assert len(set(svgs))==80
for p in svgs:
 r=ET.parse(p).getroot()
 assert r.tag==ns+'svg' and r.get('role')=='img' and r.findtext(ns+'title') and r.findtext(ns+'desc')
 assert not any(e.tag in {ns+'script',ns+'foreignObject',ns+'image'} for e in r.iter())
 assert not any('href' in k and isinstance(v,str) and not v.startswith('#') for e in r.iter() for k,v in e.attrib.items())
assert g['svg_light']=='atlas_light_dark/G01.svg' and g['svg_dark']=='atlas_light_dark/G01-dark.svg'
assert not (D/'general_architecture.svg').exists() and not (D/'general_architecture-dark.svg').exists()
with tempfile.TemporaryDirectory() as t:
 subprocess.run([sys.executable,str(D/'atlas_sources/generate_visual_atlas.py'),str(D/'atlas_catalog.json'),t],check=True,capture_output=True)
 assert {p.name for p in Path(t).glob('*.svg')}=={p.name for p in svgs}
 for p in svgs:assert p.read_bytes()==(Path(t)/p.name).read_bytes(),p
for p in D.glob('*.md'):
 for href in re.findall(r'\]\(([^)\s]+)\)',p.read_text())+re.findall(r'(?:href|src|srcset)="([^"]+)"',p.read_text()):
  check_link(p,href);counts['local_link_occurrences']+=1
legacy=json.loads((ROOT/'docs/atlas/index.json').read_text())['figures']
for l,x in zip(c['legacy_figures'],legacy):assert all(l[k]==v for k,v in x.items())
print(json.dumps({'status':'PASS','figures':40,'categories':10,'svg':80,'general_aliases':0,'legacy':13,**counts,'deterministic':True,'scope':'static evidence reference integrity; no new canonical admission or vendor truth'},indent=2))
