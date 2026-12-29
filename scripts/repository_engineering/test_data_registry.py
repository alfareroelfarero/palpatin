#!/usr/bin/env python3
"""Read-only baseline, negative controls on disposable copies only."""
import argparse,copy,json,tempfile,shutil,hashlib,subprocess,sys
from pathlib import Path
sys.dont_write_bytecode=True
from validate_data_registry import verify_lock, semantic_registry, existing_ewtar, read, RegistryError, verify_replay_redaction, REDACTION_PATH

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--lock',type=Path,required=True);a=p.parse_args();root=a.root.resolve();lock=read(a.lock)
 verify_lock(root,lock);baseline,bresult,validator=existing_ewtar(root)
 results=[]
 def record(name,expected,fn):
  try: fn()
  except Exception as e:
   assert isinstance(e,expected),(name,e)
   results.append({'case':name,'status':'REJECTED_EXPECTED','reason':str(e).splitlines()[0][:200]})
  else:raise AssertionError('unsafe mutation accepted: '+name)
 mutations=[
 ('source_url_substitution','evidence/source-index.json',lambda b:b['sources'][0].update(url='https://invalid.example/')),
 ('claim_promotion','reconstruction/CLAIMS.json',lambda b:b['claims'][0].update(status='CONFIRMED')),
 ('claim_statement_rewrite','reconstruction/CLAIMS.json',lambda b:b['claims'][0].update(claim='fabricated test statement')),
 ('observation_admission','evidence/observations.json',lambda b:b['observations'][5].update(status='PUBLISHED_CONTRACT_OBSERVED')),
 ('observation_source_detach','evidence/observations.json',lambda b:b['observations'][0].update(source_id='S-999')),
 ('history_snapshot_removed','reconstruction/provenance/claim_history.json',lambda b:b['claims'][0]['events'].pop()),
 ('history_review_fabricated','reconstruction/provenance/claim_history.json',lambda b:b['claims'][0]['events'][0].update(review_event=True)),
 ('history_parent_rewrite','reconstruction/provenance/claim_history.json',lambda b:b['commits'][1].update(parents=[])),
 ('supplemental_event_fabricated','reconstruction/falsification/claim_revision_log.json',lambda b:b['records'][0].update(canonical_review_event=True)),
 ('supplemental_chain_tampered','reconstruction/falsification/claim_revision_log.json',lambda b:b['records'][1].update(previous_entry_hash='bad')),
 ('schema_changed','methodology/epistemic_schema.json',lambda b:b.update(title='changed in negative fixture')),
 ('model_replay_tampered','evidence/model-replay-local.json',lambda b:b.update(negative_test='tamper')),
 ('replay_revision_reintroduced',REDACTION_PATH,lambda b:b.update(revision='0'*40)),
 ('replay_results_removed',REDACTION_PATH,lambda b:b['results'].pop()),
 ('replay_execution_changed',REDACTION_PATH,lambda b:b.update(execution='fixture')),

 ]
 with tempfile.TemporaryDirectory() as td:
  candidate=Path(td)/'copy';shutil.copytree(root,candidate)
  for name,rel,mutate in mutations:
   f=candidate/rel;before=f.read_bytes();data=json.loads(before);mutate(data);f.write_text(json.dumps(data),encoding='utf-8')
   record(name,RegistryError,lambda:verify_lock(candidate,lock));f.write_bytes(before)
  # Whitespace-only changes are caught at byte level, even when parsed JSON still equals baseline.
  for name,rel in [('unknown_text_byte_change','reconstruction/UNKNOWNS.md'),('model_code_byte_change','research/unified-core-epistemic-model.mjs'),('registry_whitespace_only','evidence/source-index.json')]:
   f=candidate/rel;before=f.read_bytes();f.write_bytes(before+b'\n')
   record(name,RegistryError,lambda:verify_lock(candidate,lock));f.write_bytes(before)
  # Exercise status/history/relationships independently of immutable byte checks.
  for name,rel,mutate in [x for x in mutations if x[0] in ('claim_promotion','observation_admission','observation_source_detach','history_snapshot_removed','history_review_fabricated','history_parent_rewrite','supplemental_event_fabricated','supplemental_chain_tampered')]:
   f=candidate/rel;before=f.read_bytes();data=json.loads(before);mutate(data);f.write_text(json.dumps(data),encoding='utf-8')
   record('semantic_'+name,RegistryError,lambda:semantic_registry(candidate));f.write_bytes(before)
  # The exception does not authorize changing either historical digest or payload.
  for field in ('historical_sha256','results_sha256','execution_sha256'):
   x=copy.deepcopy(lock);x['redaction_exception'][field]='0'*64
   record('redaction_exception_'+field,RegistryError,lambda:verify_replay_redaction(candidate,x))
  # A tampered lock itself must fail the CLI's externally retained raw SHA-256 check.
  fake=Path(td)/'fake-lock.json';x=copy.deepcopy(lock);x['files'].pop('reconstruction/CLAIMS.json');fake.write_text(json.dumps(x))
  r=subprocess.run([sys.executable,str(Path(__file__).with_name('validate_data_registry.py')),'--root',str(root),'--lock',str(fake)],capture_output=True,text=True)
  assert r.returncode and 'pinned lock file SHA-256 mismatch' in r.stderr
  results.append({'case':'lock_file_truncated','status':'REJECTED_EXPECTED','reason':'pinned lock file SHA-256 mismatch'})
  assert verify_lock(candidate,lock)['status']=='PASS'
 # Check append-only semantics on a copied sidecar and independent previous snapshot.
 for name,mutate in [('sidecar_remove_claim',lambda b:b['claims'].pop()),('sidecar_reorder_claims',lambda b:b['claims'].reverse()),('sidecar_rewrite_legacy_record',lambda b:b['claims'][0]['legacy_record'].update(claim='fixture rewrite')),('sidecar_retarget_source',lambda b:b['observations'][0].update(source_id='S-999'))]:
  x=copy.deepcopy(baseline);mutate(x)
  try: validator.validate(x,baseline=root,previous=baseline)
  except Exception as e: results.append({'case':name,'status':'REJECTED_EXPECTED','reason':str(e).splitlines()[0][:200]})
  else:raise AssertionError('sidecar accepted mutation '+name)
 validator.validate(copy.deepcopy(baseline),baseline=root,previous=baseline)
 assert verify_lock(root,lock)['status']=='PASS'
 print(json.dumps({'status':'PASS','baseline_preserved':True,'valid_baseline_and_equal_previous_sidecar':2,'rejected':len(results),'cases':results,'scope':'negative fixtures only; no fabricated review events persisted'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
