#!/usr/bin/env python3
"""Check exact step joins, executable failure table, subset and source locations."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parents[1]
ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'docs/reader-paths'))
from validate_readers import check_link, validate, read
S=read(D/'agent_states.json');T=read(ROOT/'docs/reader-paths/scenario_trace.json')
F=read(ROOT/'docs/reader-paths/scenario_fixtures.json');M=read(ROOT/'docs/reader-paths/reading_map.json')
validate(F,T,M)
P={x['id']:x for x in T['steps']}
def check(x,m):
 if not x:raise ValueError(m)
seen=set(); joins=claims=design=0
for row in S['transitions']+S['negative_transitions']:
 k=(row['id'],row['from_state'],row['to_state'])
 check(k not in seen and row['from_state'] in S['states'] and row['to_state'] in S['states'],'table state/version')
 seen.add(k)
 for f in ('inputs','preconditions','state_owner','outputs','control_boundary','evidence_location','alternatives','failure','audit_event'):
  check(row[f],f'missing {f}')
 check(row['production_side_effect_authority'] is False,'production authority')
 x=row['evidence_location'];t=T['steps'][int(x['json_pointer'].split('/')[-1])]
 check(x['source_observation_pairs']==t['documented_context'] and x['claim_context']==t['hypothesis_context'] and x['unknown_ids']==t['unknowns'] and x['scenario_unknown']==t['scenario_unknown'] and x['own_design_refs']==t['own_design_context'],'provenance drift')
 joins+=len(x['source_observation_pairs']);claims+=len(x['claim_context']);design+=len(x['own_design_refs'])
check([x['id'] for x in S['transitions']]==list(P),'all 18')
check(S['transitions'][0]['from_state']=='START' and S['transitions'][-1]['to_state']=='COMPLETED','begin/end')
for a,b in zip(S['transitions'],S['transitions'][1:]):check(a['to_state']==b['from_state'],'discontinuous')
tools=read(D/'tool_contracts.json')
check(hashlib.sha256((ROOT/'docs/reader-paths/scenario_fixtures.json').read_bytes()).hexdigest()==tools['fixture_sha256'],'fixture digest')
n=0
for z in tools['tools']:
 check(z['production_side_effect_authority'] is False and z['network_access'] is False,'tool boundary')
 for ctx in z['context_only']:
  s=P[ctx['step_id']]
  check(ctx['source_context']==s['documented_context'] and ctx['claim_context']==s['hypothesis_context'] and ctx['unknown_ids']==s['unknowns'] and ctx['unknown_detail']==s['scenario_unknown'],'tool context drift')
  n+=len(ctx['source_context'])
seq=(D/'agent_sequence.mmd').read_text();guide=(D/'agent_lifecycle.md').read_text()
check(re.findall(r'\bT\d{2}\b',seq)==list(P),'sequence order')
check(guide.split('```mermaid\n',1)[1].split('```',1)[0]==seq,'sequence embedding')
links=0
for p in D.rglob('*.md'):
 for href in re.findall(r'\]\(([^)\s]+)\)',p.read_text()):
  check_link(p,href);links+=1
a=read(D/'scenario_tests/acceptance_result.json')
check(a['status']=='PASS' and a['passing']==a['cases']==31 and a['simulator_sha256']==hashlib.sha256((D/'scenario_simulator/simulate.py').read_bytes()).hexdigest(),'independent acceptance hash')
print(json.dumps(dict(status='PASS',primary_transitions=18,negative_transitions=len(S['negative_transitions']),proposed_alternatives=len(S['proposed_additional_rules']),source_context_joins=joins,claim_context_joins=claims,design_locators=design,tool_source_joins=n,links=links,scenario_cases=a['cases'],scope='static integrity and independently exercised local mock only')))
