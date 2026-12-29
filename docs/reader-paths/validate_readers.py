#!/usr/bin/env python3
"""Read-only validator for illustrative CARTON-DEMO and seven reader routes."""
import json,re
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'docs/reader-paths'
def read(p):return json.loads(p.read_text())
def require(x,msg):
    if not x: raise ValueError(msg)
def check_link(base,ref):
    if ref.startswith(('https:','http:','mailto:')): return
    path,_,frag=unquote(ref).partition('#')
    p=(base.parent/path).resolve() if path else base.resolve()
    require(p.is_relative_to(ROOT) and p.exists(),f'missing {base.name}: {ref}')
    if frag and p.suffix=='.md':
        headings=re.findall(r'^#{1,6}\s+(.+)$',p.read_text(),re.M)
        anchors={re.sub(r'[^\w -]','',s.lower()).replace(' ','-') for s in headings}
        require(frag in anchors,f'anchor {ref}')
def sim(f,s):
    demand=f['demand_sheets_per_hour'];stock=f['t0_stock'];unmet=0
    receipts={x['hour']:x['quantity'] for x in s['receipts']}
    r=[dict(hour=0,stock_before_receipt=stock,receipt=0,stock_after_receipt=stock,unmet_demand_cumulative=0)]
    initial=stock;received=0
    for h in range(1,f['comparison_horizon_hours']+1):
        fulfilled=min(stock,demand); before=stock-fulfilled;unmet+=demand-fulfilled
        receipt=receipts.get(h,0);received+=receipt;stock=before+receipt
        require(stock>=0 and initial+received==stock+demand*h-unmet,'conservation')
        r.append(dict(hour=h,stock_before_receipt=before,receipt=receipt,stock_after_receipt=stock,unmet_demand_cumulative=unmet))
    return r
def validate(f,t,m):
    require(f['status']==t['status']=='ILLUSTRATIVE_SYNTHETIC_ONLY' and f['simulation_only'] and f['production_side_effect_authority'] is False,'simulation scope')
    require(f['scenario_id']==t['scenario_id']=='CARTON-DEMO','single scenario')
    require(f['t0_stock']==720 and f['demand_sheets_per_hour']==10 and f['planning_horizon_hours']==72 and f['comparison_horizon_hours']==96,'fixed assumptions')
    fids={r['id'] for r in f['fixture_records']}; ids={r['id'] for r in f['objects']}
    require(len(fids)==5 and len(ids)==5,'fixture object coverage')
    require(all(r['from'] in ids and r['to'] in ids for r in f['relationships']) and len(f['relationships'])==4,'relationships')
    require({r['record'] for r in f['provenance']}==fids and all(r['registry_admission'] is False for r in f['provenance']),'synthetic provenance')
    require(len(f['resources'])==3 and len(f['authority'])==3 and all(r['production_write'] is False and all('PRODUCTION' not in x for x in r['permit']) for r in f['authority']),'authority')
    require(all(x['fixture_ref'] in fids and x['transition'] in {s['id'] for s in t['steps']} for x in f['events']) and len(f['events'])==5,'event refs')
    require(f['original_promise']['quantity']==f['delay_notice']['quantity']==960 and f['original_promise']['arrival_hour']==48 and f['delay_notice']['eta_hour']==96,'same order')
    result={}
    for s in f['alternative_schedules']:
        require(sum(x['quantity'] for x in s['receipts'])==960 and len({x['hour'] for x in s['receipts']})==len(s['receipts']),'order not duplicated')
        result[s['id']]=sim(f,s)
        require([result[s['id']][h] for h in (0,24,48,72,96)]==f['checkpoint_results'][s['id']],'checkpoint mismatch')
    a=result['WAIT'];b=result['SIMULATED_SPLIT']
    require(a[72]['stock_after_receipt']==0 and a[96]['unmet_demand_cumulative']==240 and a[96]['stock_after_receipt']==960,'wait endpoint')
    require(b[72]['stock_after_receipt']==480 and b[96]['stock_before_receipt']==240 and b[96]['stock_after_receipt']==720 and b[96]['unmet_demand_cumulative']==0,'split endpoint')
    obs={x['id']:x for x in read(ROOT/'evidence/observations.json')['observations']}
    claim={x['id']:x for x in read(ROOT/'reconstruction/CLAIMS.json')['claims']}
    src={x['source_id'] for x in obs.values()}
    unk=set(re.findall(r'^## (U-\d+)',(ROOT/'reconstruction/UNKNOWNS.md').read_text(),re.M))
    interfaces={x['id'] for x in read(ROOT/'reconstruction/system/interface_matrix.json')['interfaces']}
    n_o=n_c=n_d=0;distinct_design=set()
    require(len(t['steps'])==18,'18 steps')
    for i,x in enumerate(t['steps'],1):
        require(x['id']==f'T{i:02d}' and x['predecessor']==(f'T{i-1:02d}' if i>1 else None),'trace order')
        require(x['production_write'] is False and x['scope']=='ILLUSTRATIVE_SYNTHETIC_ONLY' and x['scenario_unknown'] and x['vendor_boundary'] and x['example_ru'],'step scope/unknown')
        require(set(x['interface_context'])<=interfaces and set(x['unknowns'])<=unk,'context')
        require(x['documented_context'] and x['hypothesis_context'] and x['own_design_context'],'missing reference')
        for q in x['documented_context']:
            require(q['observation_id'] in obs and obs[q['observation_id']]['source_id']==q['source_id'] and q['source_id'] in src and q['relation']=='CONTEXT_ONLY','O/S relation');n_o+=1
        for q in x['hypothesis_context']:
            require(q['claim_id'] in claim and claim[q['claim_id']]['status']==q['status'] and q['relation']=='CONTEXT_ONLY','claim promotion/mismatch');n_c+=1
        for q in x['own_design_context']:
            require(q.startswith(('architecture/','specs/')) and (ROOT/q).is_file(),'own design reference');n_d+=1;distinct_design.add(q)
    require([l['id'] for l in m['levels']]==[f'L{i}' for i in range(7)] and len(m['audiences'])==7 and len({a['audience'] for a in m['audiences']})==7,'levels/audiences')
    require({a['entry'] for a in m['audiences']}=={l['id'] for l in m['levels']},'audience coverage')
    links=0
    for i,l in enumerate(m['levels']):
        require(l['time_measured'] is False and l['minimum_navigation']['home']=='L0' and l['minimum_navigation']['next']==(f'L{i+1}' if i<6 else None),'navigation/timing')
        for ref in l['baseline_references']+[l['entry'],l['scenario']]:
            check_link(ROOT/'README.md',ref);links+=1
    for p in D.rglob('*.md'):
        for ref in re.findall(r'\]\(([^)\s]+)\)',p.read_text())+re.findall(r'(?:href|src|srcset)="([^"]+)"',p.read_text()):
            check_link(p,ref);links+=1
    return dict(status='PASS',levels=7,audiences=7,transitions=18,observation_source_joins=n_o,claim_status_joins=n_c,design_refs=n_d,distinct_design_refs=len(distinct_design),local_link_occurrences=links,stock_states=194,conservation_checks=192,human_tests='NOT_RUN')
if __name__=='__main__':print(json.dumps(validate(read(D/'scenario_fixtures.json'),read(D/'scenario_trace.json'),read(D/'reading_map.json'))))
