#!/usr/bin/env python3
"""Independent synthetic mutations; no published artifacts changed."""
import argparse,copy,json
from pathlib import Path
from validate_graph import read,validate
def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('directory',type=Path);a=p.parse_args()
 g=read(a.directory,'evidence_graph.json');l=read(a.directory,'claim_lineage.json')
 baseline=validate(a.baseline,g,l);r=[]
 def n(g,id):return next(x for x in g['nodes'] if x['id']==id)
 def test(name,mutate,expected):
  x,y=copy.deepcopy(g),copy.deepcopy(l);mutate(x,y)
  try:validate(a.baseline,x,y)
  except (ValueError,KeyError,TypeError) as e:
   if expected not in str(e):raise AssertionError(f'{name}: {e}') from e
   r.append({'case':name,'status':'PASS','rejected_with':str(e)})
  else:raise AssertionError(name+' accepted')
 test('source ID removed',lambda g,l:g['nodes'].remove(n(g,'S-001')),'coverage mismatch')
 test('duplicate graph node',lambda g,l:g['nodes'].append(copy.deepcopy(g['nodes'][0])),'duplicate ID')
 test('observation proposal promoted',lambda g,l:n(g,'O-112').update(review_state='PUBLISHED_CONTRACT_OBSERVED'),'observation statement/status/source mismatch')
 test('historic scope falsified',lambda g,l:n(g,'O-112')['time'].update(historical_relation='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION'),'observation scope/root/time mismatch')
 test('source root drift',lambda g,l:n(g,'S-036').update(root_id='SYNTHETIC-ROOT'),'source root mismatch')
 test('claim promoted',lambda g,l:n(g,'C-016').update(verification_status='CONFIRMED'),'claim immutable')
 test('dangling edge',lambda g,l:g['edges'][0].update(target='S-999'),'dangling edge')
 test('self proof cycle',lambda g,l:g['edges'][0].update(target=g['edges'][0]['source']),'self cycle')
 test('unreviewed supports edge',lambda g,l:g['edges'][0].update(relation='supports'),'unadmitted proof')
 test('observation parent detached',lambda g,l:g['edges'][0].update(target='S-001'),'wrong provenance edge')
 test('missing edge scope',lambda g,l:g['edges'][0].update(scope=''),'missing edge scope')
 test('invalid JSON locator',lambda g,l:g['nodes'][0]['locator'].update(json_pointer='/sources/999'),'unresolved JSON pointer')
 test('unknown gap falsely closed',lambda g,l:l['unknowns'][0].update(direct_mechanism_evidence_count=1),'unknown gap/status drift')
 test('model result presented as vendor',lambda g,l:n(g,'M-001').update(origin='VENDOR_PUBLIC'),'model/design origin drift')
 test('source content admitted despite restriction',lambda g,l:n(g,'S-001').update(summary='synthetic restricted material'),'source summary or restricted content drift')
 test('lineage claim gap removed',lambda g,l:l['claims'][0].update(evidence_gap=''),'claim gap or proof promotion')
 print(json.dumps({'status':'PASS','baseline':baseline,'negative_cases':r,'total':len(r),'passed':len(r),'scope':'Synthetic mutations of in-memory graph projection; no production test'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
