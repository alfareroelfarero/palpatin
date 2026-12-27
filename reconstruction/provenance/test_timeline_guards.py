#!/usr/bin/env python3
"""Synthetic temporal mutations, using temporary public projection copies."""
import argparse,copy,json,tempfile
from pathlib import Path
from validate_timeline import validate,read
def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('directory',type=Path);a=p.parse_args()
 names=['historical_timeline.json','version_timeline.json','claim_history.json']
 base={n:read(a.directory,n) for n in names};r=[]
 tests=[
 ('fabricated deployment date','version_timeline.json',lambda d:d['events'][0].update(technical_deployment_date='2023-01-01'),'deployment claim'),
 ('invalid source date','version_timeline.json',lambda d:d['sources'][0].update(date_publication='2020-01-01'),'source temporal drift'),
 ('observation source changed','version_timeline.json',lambda d:d['observations'][0].update(source_id='S-001'),'observation timeline drift'),
 ('live artifact event backdated','historical_timeline.json',lambda d:next(x for x in d['events'] if x['event_type']=='LIVE_SOURCE_OBSERVATION').update(event_date='2026-08-01'),'live doc backdated'),
 ('missing historical source','historical_timeline.json',lambda d:d['events'][0].update(source_id='T-S-999',source_ids=['T-S-999']),'event source missing'),
 ('invented historical applicability','historical_timeline.json',lambda d:d['events'][0].update(valid_from='2013-01-01'),'applicability interval'),
 ('claim history parent changed','claim_history.json',lambda d:d['commits'][-1].update(parents=[]),'commit parent discontinuity'),
 ('invented review event','claim_history.json',lambda d:d['claims'][0]['events'][0].update(review_event=True),'review fabricated'),
 ('history snapshot removed','claim_history.json',lambda d:d['claims'][0]['events'].pop(),'snapshot sequence')]
 for label,name,mutate,expected in tests:
  d=copy.deepcopy(base);mutate(d[name])
  with tempfile.TemporaryDirectory() as td:
   w=Path(td)
   for k,v in d.items():(w/k).write_text(json.dumps(v))
   try:validate(a.baseline,w)
   except (ValueError,TypeError,KeyError) as e:
    if expected not in str(e):raise AssertionError(f'{label}: {e}') from e
    r.append({'case':label,'status':'PASS','rejected_with':str(e)})
   else:raise AssertionError(label+' accepted')
 print(json.dumps({'status':'PASS','baseline':validate(a.baseline,a.directory),'negative_cases':r,'total':len(r),'passed':len(r),'scope':'Local synthetic mutations, not actual external tests'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
