#!/usr/bin/env python3
"""Reject mutations that would misrepresent the reader example."""
import copy,json
from validate_readers import D,read,validate
F,T,M=map(lambda name:read(D/name),('scenario_fixtures.json','scenario_trace.json','reading_map.json'))
def change(case,f,t,m):
    if case=='production': f['production_side_effect_authority']=True
    elif case=='real_write':t['steps'][13]['production_write']=True
    elif case=='broken_order':t['steps'][1]['predecessor']='T18'
    elif case=='missing_unknown':t['steps'][0]['scenario_unknown']=''
    elif case=='source_mismatch':t['steps'][0]['documented_context'][0]['source_id']='S-999'
    elif case=='claim_promotion':t['steps'][0]['hypothesis_context'][0]['status']='FACT'
    elif case=='admitted_fixture':f['provenance'][0]['registry_admission']=True
    elif case=='duplicated_order':f['alternative_schedules'][1]['receipts'][0]['quantity']=960
    elif case=='wrong_checkpoint':f['checkpoint_results']['WAIT'][3]['stock_after_receipt']=1
    elif case=='missing_level':m['levels'].pop()
    elif case=='missing_audience':m['audiences'].pop()
    elif case=='invented_timing':m['levels'][0]['time_measured']=True
    elif case=='bad_anchor':m['levels'][0]['entry']='docs/reader-paths/reader_journeys.md#not-found'
    elif case=='missing_authority':f['authority'].pop()
cases='production real_write broken_order missing_unknown source_mismatch claim_promotion admitted_fixture duplicated_order wrong_checkpoint missing_level missing_audience invented_timing bad_anchor missing_authority'.split()
validate(F,T,M)
for c in cases:
    f,t,m=map(copy.deepcopy,(F,T,M));change(c,f,t,m)
    try: validate(f,t,m)
    except ValueError: continue
    raise AssertionError('accepted '+c)
print(json.dumps({'status':'PASS','baseline_acceptance':1,'rejected_mutations':len(cases),'cases':cases}))
