from pathlib import Path
import copy,hashlib,json
from jsonschema import Draft202012Validator
W=Path(__file__).resolve().parent
D=json.loads((W.parent/'tool_contracts.json').read_text())
F=json.loads((W.parent.parent/'reader-paths/scenario_fixtures.json').read_text())
sha=D['fixture_sha256']
refs=['F-001','F-002','F-003','F-004','F-005']
H='a'*64
V=Draft202012Validator(D['request_schema']); R=Draft202012Validator(D['receipt_schema'])
Draft202012Validator.check_schema(D['request_schema']);Draft202012Validator.check_schema(D['receipt_schema'])
def fingerprint(r):
    keys=['tool_id','tool_version','tool_manifest_digest','scenario_id','fixture_sha256','actor','purpose','policy_epoch','arguments']
    return hashlib.sha256(json.dumps({k:r[k] for k in keys},sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
mock={'branch_id':'OBJ-BRANCH','schedule':'SIMULATED_SPLIT','receipt_id':'MOCK-01','mock_commit_digest':H,'receipt_class':'MOCK_ONLY','stock_h72':480,'unmet_h96':0,'production_write':False}
payloads=[
 {'record_ids':refs},
 {'fixture_sha256':sha,'record_ids':refs},
 {'fixture_sha256':sha,'record_ids':refs,'as_of_known_hour':0},
 {'fixture_sha256':sha,'planning_horizon_hours':72,'comparison_horizon_hours':96,'alternatives':['WAIT','SIMULATED_SPLIT']},
 {'branch_id':'OBJ-BRANCH','proposal_digest':H,'approval_ref':'APPROVAL-1','expected_branch_head':H,'schedule':'SIMULATED_SPLIT'},
 {'branch_id':'OBJ-BRANCH','logical_operation_key':'KEY-01','request_fingerprint':H},
 {'branch_id':'OBJ-BRANCH','verified_mock_receipt_id':'MOCK-01','expected_branch_head':H}
]
outputs=[
 {'record_ids':refs,'fixture_sha256':sha,'complete':True,'supersedes':{'current':'F-003','previous':'F-002'}},
 {'valid':True,'fixture_sha256':sha,'units':'cardboard sheets','object_ids':['OBJ-PLANT','OBJ-STOCK','OBJ-ORDER','OBJ-DEMAND','OBJ-BRANCH']},
 {'fixture_sha256':sha,'record_ids':refs,'t0_stock':720,'demand_sheets_per_hour':10,'eta_hour':96,'quantity':960,'context_class':'ILLUSTRATIVE_SYNTHETIC_ONLY','complete':True,'ready':True,'old_eta_retained':48},
 {'comparison':F['checkpoint_results'],'scope':'ILLUSTRATIVE_SYNTHETIC_ONLY','real_arrival_known':False,'feasibility_known':False,'production_write':False},
 mock,
 {'branch_id':'OBJ-BRANCH','receipt':mock,'classification':'MOCK_RECEIPT_RECOVERED','real_arrival_known':False},
 {'conclusion':'CONDITIONAL_SPLIT_AVOIDS_MODELED_UNMET_DEMAND','fixture_sha256':sha,'origin':'AUTHOR_CREATED_SYNTHETIC_FIXTURE','registry_admission':False,'production_knowledge_changed':False,'real_arrival_known':False}
]
requests=[]; receipts=[]
for j,(t,p,o) in enumerate(zip(D['tools'],payloads,outputs),1):
    req={'schema_version':1,'request_id':f'REQ-{j}','trace_id':'TRACE-1','causation_id':'CAUSE-1','tool_version':'1','actor':t['permitted_fixture_roles'][0],'purpose':'READ_AND_SIMULATE_CARTON_DEMO','scenario_id':'CARTON-DEMO','fixture_sha256':sha,'policy_epoch':1,'idempotency_key':f'KEY-{j}','attempt':1,'classification':'ILLUSTRATIVE_SYNTHETIC_ONLY','production_write':False,'tool_id':t['tool_id'],'tool_manifest_digest':t['manifest_digest'],'step_id':t['stage09_transitions'][0],'arguments':p}
    req['request_fingerprint']=fingerprint(req)
    v=copy.deepcopy(t); md=v.pop('manifest_digest')
    assert md==hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    V.validate(req); requests.append(req)
    rc={'schema_version':1,'receipt_id':f'RCPT-{j}','request_id':req['request_id'],'trace_id':'TRACE-1','scenario_id':'CARTON-DEMO','request_fingerprint':req['request_fingerprint'],'classification':'ILLUSTRATIVE_SYNTHETIC_ONLY','external_effect_status':'NOT_APPLICABLE','production_write':False,'registry_admission':False,'tool_id':req['tool_id'],'status':'SUCCEEDED','mock_effect_status':'MOCK_COMMITTED' if t['side_effect_class']=='LOCAL_MOCK_BRANCH_WRITE' or t['tool_id']=='simulation.reconcile' else 'NOT_APPLICABLE','result':o}
    R.validate(rc);receipts.append(rc)
# valid typed denied and unknown receipts, no result exposed
err=copy.deepcopy(receipts[4]);err.pop('result');err.update(status='REJECTED_OR_STOPPED',mock_effect_status='NOT_COMMITTED',error={'code':'DENIED','stage':'AUTHORIZATION','message':'POLICY_DENIED','retry_allowed':False})
unknown=copy.deepcopy(err);unknown.update(status='MOCK_RECEIPT_UNKNOWN',mock_effect_status='UNKNOWN',error={'code':'MOCK_RECEIPT_UNKNOWN','stage':'POSTCOMMIT','message':'MOCK_RECEIPT_UNAVAILABLE','retry_allowed':False})
R.validate(err);R.validate(unknown)
cases=[]
def reject(name,validator,original,mutate):
    x=copy.deepcopy(original); mutate(x)
    assert not validator.is_valid(x),name
    cases.append(name)
reject('real-production request',V,requests[4],lambda x:x.update(production_write=True))
reject('injected endpoint',V,requests[4],lambda x:x['arguments'].update(endpoint='not permitted'))
reject('unknown tool',V,requests[4],lambda x:x.update(tool_id='other'))
reject('role mismatch',V,requests[4],lambda x:x.update(actor='DEMO-READER'))
reject('forged reviewer role',V,requests[4],lambda x:x.update(actor='DEMO-REVIEWER'))
reject('wrong step',V,requests[4],lambda x:x.update(step_id='T01'))
reject('unbound manifest',V,requests[4],lambda x:x.update(tool_manifest_digest='b'*64))
reject('other fixture digest',V,requests[0],lambda x:x.update(fixture_sha256='b'*64))
reject('mock mutation second attempt',V,requests[4],lambda x:x.update(attempt=2))
reject('read fourth attempt',V,requests[0],lambda x:x.update(attempt=4))
reject('reconcile third probe',V,requests[5],lambda x:x.update(attempt=3))
valid_read_retry=copy.deepcopy(requests[0]);valid_read_retry.update(attempt=3);V.validate(valid_read_retry)
valid_second_probe=copy.deepcopy(requests[5]);valid_second_probe.update(attempt=2);V.validate(valid_second_probe)
reject('partial fixture',V,requests[0],lambda x:x['arguments'].update(record_ids=['F-001']))
reject('duplicate fixture records',V,requests[0],lambda x:x['arguments'].update(record_ids=['F-001']*5))
reject('unsupported alternative',V,requests[3],lambda x:x['arguments'].update(alternatives=['WAIT','PURCHASE']))
reject('production branch',V,requests[4],lambda x:x['arguments'].update(branch_id='LIVE'))
reject('unbounded horizon',V,requests[3],lambda x:x['arguments'].update(comparison_horizon_hours=97))
reject('forged production receipt',R,receipts[4],lambda x:x.update(external_effect_status='CONFIRMED'))
reject('evidence promotion',R,receipts[6],lambda x:x['result'].update(registry_admission=True))
reject('real outcome injection',R,receipts[5],lambda x:x['result'].update(real_arrival_known=True))
reject('unknown receipt plus retry',R,unknown,lambda x:x['error'].update(retry_allowed=True))
reject('unknown receipt plus success payload',R,unknown,lambda x:x.update(result=mock))
reject('unknown effect called failure',R,unknown,lambda x:x.update(status='REJECTED_OR_STOPPED'))
reject('success without payload',R,receipts[4],lambda x:x.pop('result'))
reject('fake complete query',R,receipts[2],lambda x:x['result'].update(complete=False))
reject('unknown tool status',R,receipts[4],lambda x:x.update(status='CONFIRMED'))
print(json.dumps({'status':'PASS','valid_requests':len(requests),'valid_success_receipts':len(receipts),'valid_stop_receipts':2,'negative_mutations':len(cases),'cases':cases,'manifest_digests':len(requests),'scope':'schema-shape only, no runtime authorization, semantic checks or external effects'},indent=2))
