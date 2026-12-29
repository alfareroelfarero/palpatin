#!/usr/bin/env python3
"""Independent fault checks for the local CARTON-DEMO simulator, never edits candidate."""
import argparse,copy,hashlib,importlib.util,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
from palp_10_06_oracle import expect

def load_sim(path):
 spec=importlib.util.spec_from_file_location('checked_simulator',path)
 module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
 return module
def hash_files(root):
 files=[]
 for category in ('evidence','reconstruction','research','methodology','architecture','specs'):
  files.extend(p for p in (root/category).rglob('*') if p.is_file())
 files.extend(p for p in (root/'docs/reader-paths').rglob('*') if p.is_file())
 return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
def check(cond,msg):
 if not cond: raise AssertionError(msg)

def check_run(s,oracle,case,inject,expected,positive_prefix,required_event=None):
 fault=s.Fault(**inject)
 explicit=s.fixture()
 raw_before=copy.deepcopy(explicit)
 r=s.run(fault,data=explicit)
 check(explicit==raw_before,'caller fixture changed')
 for k,v in {'production_writes':0,'canonical_registry_writes':0,
             'fixture_unchanged':True,'vendor_runtime_tested':False}.items():check(r[k]==v,k)
 check(r['scope']==s.SCOPE,'scope')
 check(all(e['scope']==s.SCOPE and e['production_write'] is False for e in r['events']),'event scope')
 check([e['seq'] for e in r['events']]==list(range(1,1+len(r['events']))),'event order')
 check([e['causation_seq'] for e in r['events']]==[None]+list(range(1,len(r['events']))),'causal chain')
 check(all(a['to_state']==b['from_state'] for a,b in zip(r['events'],r['events'][1:])),'state chain')
 ids=[e['transition'] for e in r['events']]
 check([i for i in ids if len(i)==3 and i.startswith('T') and i[1:].isdigit()]==positive_prefix,'positive trajectory')
 if required_event: check(required_event in ids,'missing marker '+required_event)
 state,attempts,effects,reads,probes,visible,knowledge=expected
 check(r['state'] in state if isinstance(state,tuple) else r['state']==state,'terminal status '+r['state'])
 for k,v in {'mock_tool_attempts':attempts,'mock_effect_count':effects,'read_attempts':reads,'reconcile_probes':probes}.items():
  check(r[k]==v,f'{k}: expected {v}; got {r[k]}')
 check((r['visible_receipt'] is not None)==visible,'receipt visibility')
 check(len(r['local_knowledge'])==knowledge,'knowledge count')
 if visible:
  receipt=r['visible_receipt']
  check(receipt['type']=='MOCK_SCENARIO_RECEIPT' and receipt['scope']==s.SCOPE and receipt['canonical_observation'] is False and receipt['production_write'] is False,'receipt type')
  check(receipt['external_effect_status']=='NOT_APPLICABLE' and receipt['registry_admission'] is False,'nonproduction receipt status')
  check(receipt['simulated_receipts']==[{'hour':48,'quantity':480,'classification':'SIMULATED'},{'hour':96,'quantity':480,'classification':'SIMULATED'}],'mock receipt schedule')
  for k,v in {'stock_h72':480,'stock_h96':720,'unmet_h96':0}.items():check(receipt[k]==v,'receipt values')
 if r['comparison'] is not None:
  for branch in oracle:
   for h in (72,96):
    check(r['comparison'][branch]['h'+str(h)]==oracle[branch][h],'comparison vs independent oracle')
 if knowledge:
  check(visible,'knowledge without visible receipt')
  check(all(k['canonical_admission'] is False and k['scope']==s.SCOPE and k['receipt_digest']==s.digest(r['visible_receipt']) for k in r['local_knowledge']),'knowledge linkage')
 return {'status':'PASS','terminal':r['state'],'mock_tool_attempts':attempts,'mock_effect_count':effects,
         'read_attempts':reads,'reconcile_probes':probes,'receipt_visible':visible,'knowledge_count':knowledge,
         'transitions':ids}

def check_direct(s):
 f=s.fixture(); alt=next(x for x in f['alternative_schedules'] if x['id']=='SIMULATED_SPLIT')
 payload={'schedule':'SIMULATED_SPLIT','receipts':alt['receipts']}
 q={'schema_version':s.VERSION,'tool':'simulation.apply','tool_version':s.VERSION,'manifest_digest':s.MANIFEST,
    'snapshot_digest':s.digest(f),'actor':s.ACTOR,'purpose':s.PURPOSE,'branch':s.BRANCH,
    'idempotency_key':'CARTON-DEMO:LOCAL:1','payload_digest':s.digest(payload),'production_write':False}
 approval={'reviewer':s.REVIEWER,'decision':'APPROVE_LOCAL_ONLY','snapshot_digest':s.digest(f),
           'payload_digest':s.digest(payload),'policy_epoch':s.POLICY,'branch_version':1,
           'expires_after_logical_step':16,'manifest_digest':s.MANIFEST,'purpose':s.PURPOSE,'branch':s.BRANCH}
 ledger=s.MockLedger()
 def apply(req=q,app=approval,body=payload,auth=True,snap=s.digest(f)):
  return ledger.apply(req,app,body,snap,s.POLICY,auth,f)
 st,r=apply(); check(st=='SIMULATED' and r is not None,'initial local receipt')
 st2,r2=apply(); check(st2=='DUPLICATE' and r2==r and ledger.applications==1,'same key')
 body=copy.deepcopy(payload);body['receipts'][0]['quantity']=999
 st3,r3=apply(req=dict(q,payload_digest=s.digest(body)),body=body)
 check(st3=='CONFLICT' and r3 is None and ledger.applications==1,'conflicting duplicate')
 # Revocation must hide prior receipt even while retaining ledger history.
 st4,r4=apply(auth=False); check(st4=='DENIED' and r4 is None and ledger.applications==1,'revocation replay')
 st5,r5=ledger.reconcile(q['idempotency_key'],q['payload_digest'],False,True)
 check(st5=='DENIED' and r5 is None and ledger.applications==1,'revocation reconcile')
 st6,r6=ledger.reconcile(q['idempotency_key'],q['payload_digest'],True,False)
 check(st6=='MOCK_RECEIPT_UNKNOWN' and r6 is None,'unavailable reconciliation')
 st7,r7=ledger.reconcile(q['idempotency_key'],q['payload_digest'],True,True)
 check(st7=='SIMULATED' and r7==r,'matching receipt recover')
 check(ledger.by_key[q['idempotency_key']]==r and ledger.applications==1 and ledger.attempts==4,'original receipt preserved')
 return dict(status='PASS',apply_statuses=[st,st2,st3,st4],reconcile_statuses=[st5,st6,st7],applications=1,apply_attempts=4,original_receipt_preserved=True)

def main(root):
 simulator=root/'docs/agent-lifecycle/scenario_simulator/simulate.py'
 s=load_sim(simulator)
 oracle=expect(s.fixture())
 before=hash_files(root)
 T=lambda n:[f'T{i:02d}' for i in range(1,n+1)]
 # expected tuple (terminal, tool attempts, effects, reads, reconciliation probes, visible receipt, conclusion count)
 pre=lambda st,n=1:(st,0,0,n,0,False,0)
 done=('COMPLETED',1,1,1,0,True,1)
 rows=[
 ('R01',{},done,T(18),'T18'),
 ('R02',{'deny_read':True},pre('DENIED',0),T(1),'NEG_DENY_READ'),
 ('R03',{'missing_data':True},pre('INSUFFICIENT_DATA'),T(2),'NEG_INSUFFICIENT'),
 ('R04',{'contradictory':True},pre('CONFLICT'),T(4),'NEG_CONFLICT'),
 ('R05',{'stale_data':True},pre('STALE_DATA'),T(3),'NEG_STALE'),
 ('R06',{'deny_review':True},pre('DENIED'),T(13),'NEG_DENY_REVIEW'),
 ('R06-stale',{'stale_approval':True},pre('STALE_DATA'),T(14),'NEG_STALE_APPROVAL'),
 ('R06-expired',{'expired_approval':True},pre('STALE_DATA'),T(14),'NEG_STALE_APPROVAL'),
 ('R07',{'revoked':True},pre('DENIED'),T(14),'NEG_REVOKED'),
 ('R08',{'duplicate':True},('COMPLETED',2,1,1,0,True,1),T(18),'DUPLICATE_REPLAY'),
 ('R09',{'conflicting_duplicate':True},('COMPLETED',2,1,1,0,True,1),T(18),'NEG_DUPLICATE_CONFLICT'),
 ('R10',{'abort_before_commit':True},pre('ABORTED'),T(14),'NEG_ABORT'),
 ('R11',{'abort_after_commit':True},('UNKNOWN_RECEIPT',1,1,1,0,False,0),T(15),'NEG_ABORT_AFTER_COMMIT'),
 ('R12',{'timeout_before_commit':True},pre('TIMED_OUT'),T(14),'NEG_PRECOMMIT_TIMEOUT'),
 ('R13',{'lost_receipt':True},('COMPLETED',1,1,1,1,True,1),T(15)+['T17','T18'],'RECONCILE_CONFIRMED'),
 ('R14',{'lost_receipt':True,'reconcile_unavailable':True},('UNKNOWN_RECEIPT',1,1,1,2,False,0),T(15),'NEG_RECONCILE_EXHAUSTED'),
 ('R14-denied',{'lost_receipt':True,'unauthorized_reconcile':True},('UNKNOWN_RECEIPT',1,1,1,1,False,0),T(15),'NEG_RECONCILE_DENIED'),
 ('R15',{'read_timeout_attempts':3},pre('RETRY_EXHAUSTED',3),T(2),'NEG_READ_EXHAUSTED'),
 ('R15-recover',{'read_timeout_attempts':2},('COMPLETED',1,1,3,0,True,1),T(18),'READ_TIMEOUT'),
 # R16 must be denied before a local intent can commit; changed manifest invalidates review.
 ('R16',{'stale_manifest':True},pre(('DENIED','STALE_DATA','CONFLICT')),T(14),None),
 ('R17',{'attempted_admission':True},('DENIED',1,1,1,0,True,0),T(17),'NEG_ADMISSION_DENIED'),
 ('R17-forged',{'forged_real_receipt':True},('DENIED',1,1,1,0,True,0),T(17),'NEG_ADMISSION_DENIED'),
 ('R18',{'revoke_after_receipt':True},('DENIED',1,1,1,0,False,0),T(17),'NEG_KNOWLEDGE_DENIED'),
 ('R03-partial',{'incomplete_evidence':True},pre('INSUFFICIENT_DATA'),T(2),'NEG_INSUFFICIENT'),
 ('R02-indeterminate',{'policy_indeterminate':True},pre('DENIED',0),T(1),'NEG_DENY_READ'),
 ('R06-timeout',{'review_timeout':True},pre('TIMED_OUT'),T(13),'NEG_REVIEW_TIMEOUT'),
 ('R07-stale',{'precommit_stale':True},pre('STALE_DATA'),T(14),'NEG_STALE_APPROVAL'),
 ('R16-unsafe',{'unsafe_tool_request':True},pre('DENIED'),T(14),'NEG_SCOPE_PRECOMMIT'),
 ('R16-cross-owner',{'cross_owner':True},pre('DENIED'),T(14),'NEG_SCOPE_PRECOMMIT'),
 ('R16-purpose',{'wrong_purpose':True},pre('DENIED'),T(14),'NEG_SCOPE_PRECOMMIT'),
 ('R16-branch',{'wrong_branch':True},pre('DENIED'),T(14),'NEG_SCOPE_PRECOMMIT'),
 ]
 results=[]
 for cid,f,expected,trail,marker in rows:
  try:
   result=check_run(s,oracle,cid,f,expected,trail,marker)
   if cid=='R18': check(s.run(s.Fault(**f))['comparison'] is None,'revoked prior comparison visible')
  except AssertionError as e:
   actual=s.run(s.Fault(**f))
   result={'status':'FAIL','reason':str(e),'terminal':actual['state'],'mock_effect_count':actual['mock_effect_count'],
           'mock_tool_attempts':actual['mock_tool_attempts'],'transitions':[a['transition'] for a in actual['events']]}
  results.append(dict(case=cid,fault=f,**result))
 direct=check_direct(s)
 after=hash_files(root)
 check(before==after,'protected corpus changed')
 summary=dict(status='PASS' if all(r['status']=='PASS' for r in results) else 'PARTIAL',
              simulator_sha256=hashlib.sha256(simulator.read_bytes()).hexdigest(),cases=len(results),
              passing=sum(r['status']=='PASS' for r in results),protected_files=len(before),
              corpus_unchanged=True,local_only=True,network_isolation_tested=False,direct_ledger_checks=direct,results=results)
 print(json.dumps(summary,indent=2))
 return int(summary['status']!='PASS')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);args=p.parse_args()
 sys.exit(main(args.candidate.resolve()))
