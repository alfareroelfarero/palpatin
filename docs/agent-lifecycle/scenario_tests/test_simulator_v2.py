#!/usr/bin/env python3
"""Active v2 synthetic receipt/inventory regression and historical-baseline comparison.
Runs without writes, external services or vendor credentials."""
import copy
import hashlib
import json
from pathlib import Path
import runpy
import sys
import unittest

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
S=runpy.run_path(str(HERE.parent/'scenario_simulator'/'simulate_v2.py'))
BASE=runpy.run_path(str(HERE.parent/'scenario_simulator'/'simulate.py'))
BASE_RESULT=json.loads((HERE/'acceptance_result.json').read_text(encoding='utf-8'))
COUNTS={'historical_cases_replayed':0,'corrupted_receipt_variants':0,'missing_fixture_variants':0,'malformed_fixture_variants':0,'inventory_balance_hours':0,'invalid_calculator_variants':0,'combined_fault_variants':0}

class SimulatorV2Tests(unittest.TestCase):
    def test_historical_baseline_frozen_and_active_31_cases(self):
        self.assertEqual(hashlib.sha256((HERE.parent/'scenario_simulator'/'simulate.py').read_bytes()).hexdigest(),BASE_RESULT['simulator_sha256'])
        self.assertEqual(len(BASE_RESULT['results']),31)
        for case in BASE_RESULT['results']:
            with self.subTest(case=case['case']):
                args=case['fault']
                r=S['run'](S['Fault'](**args))
                b=BASE['run'](BASE['Fault'](**args))
                self.assertEqual(r.pop('simulator_edition'),2)
                for result in (r,b):
                    for event in result['events']:
                        if event['transition']=='T17':event.pop('detail')
                self.assertEqual(r,b)
                self.assertEqual(r['state'],case['terminal'])
                self.assertEqual(r['mock_effect_count'],case['mock_effect_count'])
                self.assertEqual(len(r['local_knowledge']),case['knowledge_count'])
                COUNTS['historical_cases_replayed']+=1

    def assert_rejected_receipt(self,method,transform,fault):
        cls=S['MockLedger'];original=getattr(cls,method)
        def modified(*args,**kwargs):
            status,r=original(*args,**kwargs)
            return status,transform(r) if r is not None else r
        setattr(cls,method,modified)
        try:
            r=S['run'](fault)
            self.assertEqual(r['state'],'UNKNOWN_RECEIPT')
            self.assertIsNone(r['visible_receipt'])
            self.assertEqual(r['local_knowledge'],[])
            self.assertEqual(r['mock_effect_count'],1)
            self.assertEqual(r['mock_tool_attempts'],1)
            self.assertEqual(r['events'][-1]['transition'],'NEG_RECEIPT_MISMATCH')
            self.assertNotIn('T17',[e['transition'] for e in r['events']])
            self.assertNotIn('T18',[e['transition'] for e in r['events']])
        finally:setattr(cls,method,original)

    def test_corrupted_direct_and_reconciled_receipts(self):
        changes=[
            lambda r:dict(r,payload_digest='incorrect'),
            lambda r:dict(r,snapshot_digest='incorrect'),
            lambda r:dict(r,idempotency_key='incorrect'),
            lambda r:dict(r,scope='REAL'),
            lambda r:dict(r,stock_h96=0,unmet_h96=123),
            lambda r:dict(r,registry_admission=0),
            lambda r:dict(r,unexpected=True),
            lambda r:{k:v for k,v in r.items() if k!='type'},
            lambda r:dict(r,simulated_receipts=[]),
            lambda r:dict(r,output_state_version=True),
            lambda r:None
        ]
        for method,fault in [('apply',S['Fault']()),('reconcile',S['Fault'](lost_receipt=True))]:
            for i,change in enumerate(changes):
                # If an allegedly successful reply has no receipt it is also a mismatch.
                with self.subTest(method=method,variant=i):
                    self.assert_rejected_receipt(method,change,fault)
                    COUNTS['corrupted_receipt_variants']+=1
        self.check_combined_unknown_reply_never_redispatches()

    def check_combined_unknown_reply_never_redispatches(self):
        for fault in (S['Fault'](lost_receipt=True,duplicate=True),S['Fault'](lost_receipt=True,conflicting_duplicate=True),S['Fault'](abort_after_commit=True,duplicate=True),S['Fault'](abort_after_commit=True,conflicting_duplicate=True)):
            with self.subTest(fault=fault):
                r=S['run'](fault)
                self.assertEqual(r['mock_tool_attempts'],1)
                self.assertEqual(r['mock_effect_count'],1)
                if fault.abort_after_commit:
                    self.assertEqual(r['state'],'UNKNOWN_RECEIPT')
                    self.assertEqual(r['local_knowledge'],[])
                else:
                    self.assertEqual(r['state'],'COMPLETED')
                    self.assertEqual(r['reconcile_probes'],1)
                COUNTS['combined_fault_variants']+=1

    def test_missing_and_malformed_fixed_fixture(self):
        fixture=S['fixture']()
        for field in ('t0_stock','delay_notice','original_promise','comparison_horizon_hours','fixture_records','units'):
            data=copy.deepcopy(fixture);data.pop(field)
            with self.subTest(field=field):
                r=S['run'](data=data)
                self.assertEqual(r['state'],'INSUFFICIENT_DATA')
                self.assertEqual(r['mock_effect_count'],0)
                COUNTS['missing_fixture_variants']+=1
        data=copy.deepcopy(fixture);data['original_promise'].pop('arrival_hour')
        self.assertEqual(S['run'](data=data)['state'],'INSUFFICIENT_DATA')
        COUNTS['missing_fixture_variants']+=1
        for field,value in [('original_promise',None),('comparison_horizon_hours',True),('t0_stock',-1),('units','unknown'),('fixture_records',{}),('alternative_schedules',None)]:
            data=copy.deepcopy(fixture);data[field]=value
            with self.subTest(field=field,value=value):
                r=S['run'](data=data)
                self.assertEqual(r['state'],'CONFLICT')
                self.assertEqual(r['mock_effect_count'],0)
                COUNTS['malformed_fixture_variants']+=1

    def test_inventory_conservation_and_same_hour(self):
        f=S['fixture']()
        receipts=[{'hour':48,'quantity':240},{'hour':48,'quantity':240},{'hour':96,'quantity':480}]
        rows=S['calculate'](f,{'receipts':receipts})
        self.assertEqual(rows[48]['receipt'],480)
        self.assertEqual(rows[96]['stock_after_receipt'],720)
        for row in rows:
            h=row['hour'];arrivals=sum(r['quantity'] for r in receipts if r['hour']<=h)
            self.assertEqual(row['stock_after_receipt'],f['t0_stock']+arrivals-h*f['demand_sheets_per_hour']+row['unmet_demand_cumulative'])
            COUNTS['inventory_balance_hours']+=1
        for receipt in ({'hour':-1,'quantity':3},{'hour':97,'quantity':3},{'hour':48,'quantity':-1},{'hour':48,'quantity':True},{'hour':48.0,'quantity':3}):
            with self.subTest(receipt=receipt):
                with self.assertRaises(ValueError):S['calculate'](f,{'receipts':[receipt]})
                COUNTS['invalid_calculator_variants']+=1

    def test_context_and_policy_key_binding(self):
        f=S['fixture'](); alt=next(x for x in f['alternative_schedules'] if x['id']=='SIMULATED_SPLIT')
        payload={'schedule':'SIMULATED_SPLIT','receipts':alt['receipts']}
        snap=S['digest'](f)
        request={'schema_version':1,'tool':'simulation.apply','tool_version':1,'manifest_digest':S['MANIFEST'],
                 'snapshot_digest':snap,'actor':S['ACTOR'],'purpose':S['PURPOSE'],'branch':S['BRANCH'],
                 'idempotency_key':'CARTON-DEMO:LOCAL:1','payload_digest':S['digest'](payload),'production_write':False}
        approval={'reviewer':S['REVIEWER'],'decision':'APPROVE_LOCAL_ONLY','snapshot_digest':snap,'payload_digest':request['payload_digest'],
                  'policy_epoch':1,'branch_version':1,'expires_after_logical_step':16,'manifest_digest':S['MANIFEST'],'purpose':S['PURPOSE'],'branch':S['BRANCH']}
        ledger=S['MockLedger']()
        def apply(q=request,a=approval,body=payload,snapshot=snap,epoch=1,auth=True,data=f):
            return ledger.apply(q,a,body,snapshot,epoch,auth,data)
        st,first=apply();self.assertEqual(st,'SIMULATED')
        self.assertEqual(apply(),('DUPLICATE',first))
        changed=copy.deepcopy(f);changed['t0_stock']=800;other=S['digest'](changed)
        self.assertEqual(apply(q=dict(request,snapshot_digest=other),a=dict(approval,snapshot_digest=other),snapshot=other,data=changed),('CONFLICT',None))
        self.assertEqual(apply(a=dict(approval,policy_epoch=2),epoch=2),('CONFLICT',None))
        self.assertEqual(apply(auth=False),('DENIED',None))
        self.assertEqual(ledger.applications,1)
        key=request['idempotency_key'];pd=request['payload_digest']
        self.assertEqual(ledger.reconcile(key,pd,True,True,expected_snapshot=other,expected_policy=1),('MOCK_RECEIPT_UNKNOWN',None))
        self.assertEqual(ledger.reconcile(key,pd,True,True,expected_snapshot=snap,expected_policy=2),('MOCK_RECEIPT_UNKNOWN',None))
        self.assertEqual(ledger.reconcile(key,pd,False,True,expected_snapshot=snap,expected_policy=1),('DENIED',None))
        self.assertEqual(ledger.reconcile(key,pd,True,True,expected_snapshot=snap,expected_policy=1),('SIMULATED',first))
        self.assertEqual(ledger.by_key[key],first)

if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SimulatorV2Tests))
    print(json.dumps({'status':'PASS' if result.wasSuccessful() else 'FAIL',
        'test_methods':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
        **COUNTS,'scope':'local synthetic, no vendor or network test'}))
    sys.exit(0 if result.wasSuccessful() else 1)
