#!/usr/bin/env python3
"""CARTON-DEMO v2: pure, bounded, in-memory illustration. No network, credentials,
supplier contact, external effects or canonical state writes. Not a vendor implementation."""
from pathlib import Path
import copy, hashlib, json
from dataclasses import dataclass
HERE=Path(__file__).resolve().parent
READER=HERE.parent.parent/'reader-paths'
def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def load(p): return json.loads(p.read_text())
def fixture(): return load(READER/'scenario_fixtures.json')
def schema():
    # Keep the byte-exact historical state table; active v2 adds two explicit guards.
    table=load(HERE.parent/'agent_states.json')
    table['negative_transitions'].extend(load(HERE/'v2_guards.json')['additional_transitions'])
    return table
PURPOSE='READ_AND_SIMULATE_CARTON_DEMO'
ACTOR='DEMO-CALCULATOR'
REVIEWER='DEMO-REVIEWER'
BRANCH='OBJ-BRANCH'
SCOPE='ILLUSTRATIVE_SYNTHETIC_ONLY'
SIMULATOR_EDITION=2
VERSION=1
POLICY=1
MAX_READ_RETRIES=2
MAX_RECONCILE_PROBES=2
# Configuration is constant and in-process; no credential or policy grant is accepted from a prompt.
MANIFEST=digest({'tool':'simulation.apply','version':VERSION,'side_effect':'LOCAL_MOCK_ONLY','purpose':PURPOSE})
@dataclass(frozen=True)
class Fault:
    deny_read: bool=False
    missing_data: bool=False
    contradictory: bool=False
    stale_data: bool=False
    read_timeout_attempts:int=0
    deny_review:bool=False
    revoked:bool=False
    stale_approval:bool=False
    abort_before_commit:bool=False
    timeout_before_commit:bool=False
    duplicate:bool=False
    conflicting_duplicate:bool=False
    lost_receipt:bool=False
    reconcile_unavailable:bool=False
    abort_after_commit:bool=False
    unsafe_tool_request:bool=False
    stale_manifest:bool=False
    incomplete_evidence:bool=False
    unauthorized_reconcile:bool=False
    policy_indeterminate:bool=False
    review_timeout:bool=False
    precommit_stale:bool=False
    expired_approval:bool=False
    revoke_after_receipt:bool=False
    cross_owner:bool=False
    wrong_purpose:bool=False
    wrong_branch:bool=False
    attempted_admission:bool=False
    forged_real_receipt:bool=False

def calculate(data,schedule):
    # Deterministic stock accounting; simultaneous receipts add, not overwrite.
    if not isinstance(data,dict) or not {'t0_stock','demand_sheets_per_hour','comparison_horizon_hours'}<=set(data):
        raise ValueError('Calculator requires stock, demand and horizon')
    stock=data['t0_stock'];rate=data['demand_sheets_per_hour'];horizon=data['comparison_horizon_hours']
    if any(type(x) is not int or x < 0 for x in (stock,rate,horizon)):
        raise ValueError('Stock, demand and horizon must be nonnegative integers')
    # The public calculator explores timings only within this finite demonstration.
    if horizon>96:raise ValueError('Calculator horizon is bounded to 96 hours')
    if not isinstance(schedule,dict) or not isinstance(schedule.get('receipts'),list):
        raise ValueError('Expected list of receipts')
    receipts={}
    for r in schedule['receipts']:
        if not isinstance(r,dict) or set(r)!={'hour','quantity'} or any(type(r[k]) is not int or r[k]<0 for k in ('hour','quantity')) or r['hour']>horizon:
            raise ValueError('Receipt requires integral, nonnegative quantity and in-horizon hour')
        receipts[r['hour']]=receipts.get(r['hour'],0)+r['quantity']
    unmet=0
    out=[]
    for h in range(horizon+1):
        if h:
            served=min(stock,rate);stock-=served;unmet+=rate-served
        before=stock; q=receipts.get(h,0);stock+=q
        out.append({'hour':h,'stock_before_receipt':before,'receipt':q,'stock_after_receipt':stock,'unmet_demand_cumulative':unmet})
    return out

class MockLedger:
    """One local logical receipt/key, not exactly-once external delivery."""
    def __init__(self):
        self.by_key={}; self.fingerprints={}; self.attempts=0; self.applications=0
    def apply(self,request,approval,payload,current_snapshot,current_policy,authorized, data, current_manifest=MANIFEST):
        self.attempts+=1
        exact={'schema_version','tool','tool_version','manifest_digest','snapshot_digest','actor','purpose','branch','idempotency_key','payload_digest','production_write'}
        if set(request)!=exact or request.get('schema_version')!=VERSION or request.get('tool')!='simulation.apply' or request.get('tool_version')!=VERSION or request.get('manifest_digest')!=current_manifest or current_manifest!=MANIFEST:
            return 'INVALID',None
        if request['production_write'] is not False or request['actor']!=ACTOR or request['purpose']!=PURPOSE or request['branch']!=BRANCH or not authorized:
            return 'DENIED',None
        if request['payload_digest']!=digest(payload):return 'INVALID',None
        if request['snapshot_digest']!=current_snapshot:return 'STALE_APPROVAL',None
        # A conflicting reuse is rejected without disclosure or mutation, even when the approval is stale for the new payload.
        key=request['idempotency_key']
        if key!='CARTON-DEMO:LOCAL:1':return 'INVALID',None
        fingerprint=digest({'request':request,'policy_epoch':current_policy})
        if key in self.by_key and self.fingerprints[key]!=fingerprint:
            return 'CONFLICT',None
        if approval!={
           'reviewer':REVIEWER,'decision':'APPROVE_LOCAL_ONLY','snapshot_digest':current_snapshot,'payload_digest':request['payload_digest'],'policy_epoch':current_policy,'branch_version':1,'expires_after_logical_step':16,'manifest_digest':MANIFEST,'purpose':PURPOSE,'branch':BRANCH}:
            return 'STALE_APPROVAL',None
        if key in self.by_key:return 'DUPLICATE',copy.deepcopy(self.by_key[key])
        # Do not let a caller provide an unrelated data object under the supplied snapshot hash.
        if digest(data)!=current_snapshot or digest(data)!=digest(fixture()):return 'STALE_APPROVAL',None
        if set(payload)!={'schedule','receipts'} or payload['schedule']!='SIMULATED_SPLIT':
            return 'INVALID',None
        schedule=next(s for s in data['alternative_schedules'] if s['id']=='SIMULATED_SPLIT')
        if payload['receipts']!=schedule['receipts']:return 'INVALID',None
        rows=calculate(data,schedule)
        receipt={'type':'MOCK_SCENARIO_RECEIPT','scope':SCOPE,'production_write':False,'idempotency_key':key,'payload_digest':request['payload_digest'],'snapshot_digest':current_snapshot,'input_state_version':1,'output_state_version':2,'stock_h72':rows[72]['stock_after_receipt'],'stock_h96':rows[96]['stock_after_receipt'],'unmet_h96':rows[96]['unmet_demand_cumulative'],'canonical_observation':False,'registry_admission':False,'external_effect_status':'NOT_APPLICABLE','simulated_receipts':[{'hour':x['hour'],'quantity':x['quantity'],'classification':'SIMULATED'} for x in payload['receipts']]}
        self.by_key[key]=copy.deepcopy(receipt);self.fingerprints[key]=fingerprint;self.applications+=1
        return 'SIMULATED',receipt
    def reconcile(self,key,expected_payload,authorized,available,*,expected_snapshot,expected_policy):
        if not authorized:return 'DENIED',None
        if not available:return 'MOCK_RECEIPT_UNKNOWN',None
        r=self.by_key.get(key)
        if r is None or r['payload_digest']!=expected_payload:return 'MOCK_RECEIPT_UNKNOWN',None
        if r['snapshot_digest']!=expected_snapshot:return 'MOCK_RECEIPT_UNKNOWN',None
        # Reconcile against the original exact scoped request.
        req={'schema_version':VERSION,'tool':'simulation.apply','tool_version':VERSION,'manifest_digest':MANIFEST,'snapshot_digest':expected_snapshot,'actor':ACTOR,'purpose':PURPOSE,'branch':BRANCH,'idempotency_key':key,'payload_digest':expected_payload,'production_write':False}
        if self.fingerprints[key]!=digest({'request':req,'policy_epoch':expected_policy}):return 'MOCK_RECEIPT_UNKNOWN',None
        return 'SIMULATED',copy.deepcopy(r)

def receipt_matches(receipt,request,payload,forecast):
    if not isinstance(receipt,dict):return False
    expected={'type':'MOCK_SCENARIO_RECEIPT','scope':SCOPE,'production_write':False,
        'idempotency_key':request['idempotency_key'],'payload_digest':request['payload_digest'],
        'snapshot_digest':request['snapshot_digest'],'input_state_version':1,'output_state_version':2,
        'stock_h72':forecast['h72']['stock_after_receipt'],'stock_h96':forecast['h96']['stock_after_receipt'],
        'unmet_h96':forecast['h96']['unmet_demand_cumulative'],'canonical_observation':False,
        'registry_admission':False,'external_effect_status':'NOT_APPLICABLE',
        'simulated_receipts':[{'hour':x['hour'],'quantity':x['quantity'],'classification':'SIMULATED'} for x in payload['receipts']]}
    try:return digest(receipt)==digest(expected)
    except (TypeError,ValueError):return False

def run(fault=Fault(),data=None):
    if type(fault.read_timeout_attempts) is not int or fault.read_timeout_attempts<0: raise ValueError('invalid fault injection')
    original=fixture() if data is None else copy.deepcopy(data)
    initial_digest=digest(original); d=copy.deepcopy(original)
    design=schema(); table={x['id']:x for x in design['transitions']}
    allowed={(x['id'],x['from_state'],x['to_state']) for x in design['transitions']+design['negative_transitions']}
    state='START'; events=[]; ledger=MockLedger(); receipt=None; knowledge=[]; approval=None; comparison=None; reads=0; probes=0
    def add(id,to,detail):
        nonlocal state
        assert (id,state,to) in allowed,(id,state,to)
        events.append({'seq':len(events)+1,'transition':id,'from_state':state,'to_state':to,'detail':detail,'scope':SCOPE,'production_write':False,'fixture_digest':initial_digest,'policy_epoch':POLICY,'causation_seq':len(events) or None})
        state=to
    def success(i,detail):
        x=table[f'T{i:02d}'];assert state==x['from_state'],(state,x)
        add(x['id'],x['to_state'],detail)
    def end(id,s,why):
        add(id,s,why);return result()
    def result():
        assert digest(original)==initial_digest
        return {'simulator_edition':SIMULATOR_EDITION,'scope':SCOPE,'state':state,'events':events,'read_attempts':reads,'reconcile_probes':probes,'mock_tool_attempts':ledger.attempts,'mock_effect_count':ledger.applications,'mock_intent_count':sum(e['transition']=='T15' for e in events),'visible_receipt':receipt,'local_knowledge':knowledge,'comparison':comparison,'production_writes':0,'canonical_registry_writes':0,'fixture_unchanged':True,'vendor_runtime_tested':False}
    success(1,'Local risk explanation requested.')
    if fault.deny_read or fault.policy_indeterminate:return end('NEG_DENY_READ','DENIED','Read policy denied or indeterminate.')
    success(2,'Fictional purpose-scoped read authorization.')
    for attempt in range(MAX_READ_RETRIES+1):
        reads+=1
        if attempt>=fault.read_timeout_attempts:break
        add('READ_TIMEOUT',state,'Bounded local read attempt timed out; no write.')
    else:return end('NEG_READ_EXHAUSTED','RETRY_EXHAUSTED','Three read attempts failed.')
    if isinstance(d,dict):
        if fault.missing_data:d.pop('t0_stock',None)
        if fault.contradictory and isinstance(d.get('delay_notice'),dict):d['delay_notice']['quantity']=1000
        if fault.incomplete_evidence and isinstance(d.get('fixture_records'),list):d['fixture_records']=d['fixture_records'][:-1]
    pinned=fixture()
    def missing(expected,actual):
        if isinstance(expected,dict) and isinstance(actual,dict):
            return bool(set(expected)-set(actual)) or any(missing(v,actual[k]) for k,v in expected.items() if k in actual)
        if isinstance(expected,list) and isinstance(actual,list):
            return len(actual)<len(expected) or any(missing(x,y) for x,y in zip(expected,actual))
        return False
    if missing(pinned,d):
        return end('NEG_INSUFFICIENT','INSUFFICIENT_DATA','Incomplete fictional inputs; no default zero.')
    success(3,'Read five local fixture records.')
    if fault.stale_data:return end('NEG_STALE','STALE_DATA','Read snapshot is stale; stop.')
    success(4,'Preserve original promise and synthetic supersession.')
    # Exact pinned JSON is the allowed scenario. Checking canonical identity before
    # any field arithmetic also rejects malformed types and extra/changed fields.
    if digest(d)!=digest(pinned):return end('NEG_CONFLICT','CONFLICT','Inconsistent or out-of-scope fixture; stop.')
    success(5,'Validate fixed input and unit assumptions.')
    success(6,'Link fictional plant, stock, order, demand.')
    success(7,'Read-only derived fixture projection.')
    success(8,'Read all five fixture records under snapshot.')
    snapshot=digest(d)
    success(9,'Context is local compiled input, not a model call.')
    base=next(x for x in d['alternative_schedules'] if x['id']=='WAIT');alt=next(x for x in d['alternative_schedules'] if x['id']=='SIMULATED_SPLIT')
    result_wait=calculate(d,base);result_split=calculate(d,alt)
    success(10,'Compute 72-hour exhaustion under WAIT assumptions.')
    success(11,'Compare two hypothetical schedules of same order.')
    comparison={'WAIT':{'h72':result_wait[72],'h96':result_wait[96]},'SIMULATED_SPLIT':{'h72':result_split[72],'h96':result_split[96]}}
    success(12,'Local deterministic comparison; no effect.')
    payload={'schedule':'SIMULATED_SPLIT','receipts':alt['receipts']}
    success(13,'Conditional proposal only; feasibility unknown.')
    if fault.review_timeout:return end('NEG_REVIEW_TIMEOUT','TIMED_OUT','Simulated reviewer did not respond.')
    if fault.deny_review:return end('NEG_DENY_REVIEW','DENIED','Simulated reviewer denies proposal.')
    approval={'reviewer':REVIEWER,'decision':'APPROVE_LOCAL_ONLY','snapshot_digest':snapshot,'payload_digest':digest(payload),'policy_epoch':POLICY,'branch_version':1,'expires_after_logical_step':16,'manifest_digest':MANIFEST,'purpose':PURPOSE,'branch':BRANCH}
    success(14,'Separate synthetic reviewer bound to exact snapshot, policy, purpose and payload.')
    if fault.abort_before_commit:return end('NEG_ABORT','ABORTED','Aborted before mock intent.')
    if fault.timeout_before_commit:return end('NEG_PRECOMMIT_TIMEOUT','TIMED_OUT','Timeout before any mock dispatch.')
    if fault.revoked:return end('NEG_REVOKED','DENIED','Revoked authority before commit.')
    if fault.stale_approval or fault.precommit_stale or fault.expired_approval:return end('NEG_STALE_APPROVAL','STALE_DATA','Approval or snapshot stale; no dispatch.')
    req={'schema_version':VERSION,'tool':'simulation.apply','tool_version':VERSION,'manifest_digest':MANIFEST,'snapshot_digest':snapshot,'actor':ACTOR,'purpose':PURPOSE,'branch':BRANCH,'idempotency_key':'CARTON-DEMO:LOCAL:1','payload_digest':digest(payload),'production_write':False}
    if fault.unsafe_tool_request:req['production_write']=True
    if fault.stale_manifest:req['manifest_digest']='stale'
    if fault.cross_owner:req['actor']='DEMO-REVIEWER'
    if fault.wrong_purpose:req['purpose']='UNAPPROVED'
    if fault.wrong_branch:req['branch']='UNAPPROVED'
    if req['manifest_digest']!=MANIFEST:return end('NEG_MANIFEST_PRECOMMIT','STALE_DATA','Tool manifest changed; reject before intent.')
    if req['production_write'] or req['actor']!=ACTOR or req['purpose']!=PURPOSE or req['branch']!=BRANCH:return end('NEG_SCOPE_PRECOMMIT','DENIED','Invalid request scope; reject before intent.')
    success(15,'Commit local mock intent; no production action.')
    status,r=ledger.apply(req,approval,payload,snapshot,POLICY,True,d)
    if status not in ('SIMULATED','DUPLICATE'):return end('NEG_TOOL_REQUEST','DENIED' if status=='DENIED' else 'FAILED',status)
    if fault.duplicate and not (fault.lost_receipt or fault.abort_after_commit):
        # The duplicate exercise is explicit, never a strategy for receipt recovery.
        if not receipt_matches(r,req,payload,comparison['SIMULATED_SPLIT']):
            return end('NEG_RECEIPT_MISMATCH','UNKNOWN_RECEIPT','Initial mock receipt mismatch; no duplicate exercise or knowledge admission.')
        s2,r2=ledger.apply(req,approval,payload,snapshot,POLICY,True,d)
        if s2!='DUPLICATE' or not receipt_matches(r2,req,payload,comparison['SIMULATED_SPLIT']):
            return end('NEG_RECEIPT_MISMATCH','UNKNOWN_RECEIPT','Duplicate mock reply mismatch; no knowledge admission.')
        add('DUPLICATE_REPLAY',state,'Same exact key returns same mock receipt; no additional application.')
    if fault.conflicting_duplicate and not (fault.lost_receipt or fault.abort_after_commit):
        if not receipt_matches(r,req,payload,comparison['SIMULATED_SPLIT']):
            return end('NEG_RECEIPT_MISMATCH','UNKNOWN_RECEIPT','Initial mock receipt mismatch; no conflicting duplicate exercise.')
        new=copy.deepcopy(payload);new['receipts'][0]['quantity']=999
        req2=dict(req,payload_digest=digest(new));s2,_=ledger.apply(req2,approval,new,snapshot,POLICY,True,d);assert s2=='CONFLICT'
        add('NEG_DUPLICATE_CONFLICT',state,'Conflicting duplicate rejected independently; original workflow and local receipt preserved.')
    if fault.lost_receipt or fault.abort_after_commit:
        add('NEG_LOST_RECEIPT','RECEIPT_UNKNOWN','Mock effect may have committed; no visible receipt and no redispatch.')
        if fault.abort_after_commit:return end('NEG_ABORT_AFTER_COMMIT','UNKNOWN_RECEIPT','Abort stops further work; not confirmed failure.')
        add('RECONCILE_START','RECONCILING','Only bounded local status lookup.')
        for _ in range(MAX_RECONCILE_PROBES):
            probes+=1;st,r_seen=ledger.reconcile(req['idempotency_key'],req['payload_digest'],not fault.unauthorized_reconcile,not fault.reconcile_unavailable,expected_snapshot=snapshot,expected_policy=POLICY)
            if st=='SIMULATED':
                if not receipt_matches(r_seen,req,payload,comparison['SIMULATED_SPLIT']):
                    return end('NEG_RECEIPT_MISMATCH','UNKNOWN_RECEIPT','Mock receipt identity or forecast mismatch; no knowledge admission.')
                receipt=r_seen;break
            if st=='DENIED':return end('NEG_RECONCILE_DENIED','UNKNOWN_RECEIPT','Status read denied; receipt remains unknown.')
            add('RECONCILE_PROBE_UNKNOWN',state,'Status unavailable; no redispatch.')
        else:return end('NEG_RECONCILE_EXHAUSTED','UNKNOWN_RECEIPT','No visible receipt after bounded probes; no redispatch.')
        add('RECONCILE_CONFIRMED','MOCK_RECEIPT_CONFIRMED','Verified matching local mock receipt.')
    else:
        if not receipt_matches(r,req,payload,comparison['SIMULATED_SPLIT']):
            return end('NEG_RECEIPT_MISMATCH','UNKNOWN_RECEIPT','Mock receipt identity or forecast mismatch; no knowledge admission.')
        receipt=r;success(16,'Matching local mock receipt, tagged synthetic.')
    success(17,'Validated receipt identity, scope and numerical values against deterministic prediction.')
    if fault.revoke_after_receipt:
        receipt=None;comparison=None
        return end('NEG_KNOWLEDGE_DENIED','DENIED','Visibility revoked; previous local receipt not disclosed, no knowledge append.')
    if fault.attempted_admission or fault.forged_real_receipt:
        return end('NEG_ADMISSION_DENIED','DENIED','Canonical admission or real receipt label rejected; mock history unchanged.')
    knowledge.append({'scope':SCOPE,'conclusion':'Under fixture assumptions split avoids modeled unmet demand.','snapshot_digest':snapshot,'receipt_digest':digest(receipt),'canonical_admission':False,'model_result':'LOCAL_ILLUSTRATION_ONLY'})
    success(18,'Append fictional conclusion to in-memory trace only.')
    return result()

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fault',choices=[x for x in Fault.__dataclass_fields__ if x!='read_timeout_attempts'],default=None)
    ns=parser.parse_args();print(json.dumps(run(Fault(**({ns.fault:True} if ns.fault else {}))),ensure_ascii=False,indent=2))
