#!/usr/bin/env python3
"""Frozen 1.12 public data lock + conservative EWTAR projection. Read-only unless explicit external output.

This verifies represented bytes, IDs and history, not external facts or authenticity.
It does not create review events or rewrite canonical records. A future status change
requires independently retained prior sidecar, explicit new events, and review.
"""
from __future__ import annotations
import argparse, collections, hashlib, importlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode=True

LOCK_VERSION = 'PALPATINE-REGISTRY-LOCK-1'
BASELINE_VERSION = '1.12-local'
BASELINE_DIGEST = 'ae88da2f18b60a7d7ca91161eaa70ddf98df9448fc4c02408ee174dd8efb6cf0'
PUBLIC_MAIN = '417b90586fbae7a7ae41c461e974e2668f7adbdf'
LOCK_SHA256 = 'e255a0e1d923a391362922867b844c75e041658e71a284e8872b89401d29aa53'
CUTOFF = '2026-08-23'
REDACTION_PATH = 'research/unified-core-replay-016.json'
REDACTION_HISTORICAL_SHA = '62bd967ef7399764e63882da7e9020401fb4d3dd5827c31496c61c8bad7c6785'
REDACTION_CURRENT_SHA = 'e969b1435c4627aeec623656278005a888adf3dae7f5ae3a890b017192d876fd'
REGISTRIES = {
    'sources': ('evidence/source-index.json', 'sources',129),
    'observations': ('evidence/observations.json','observations',112),
    'claims': ('reconstruction/CLAIMS.json','claims',24),
    'history': ('reconstruction/provenance/claim_history.json','claims',24),
    'supplemental_log': ('reconstruction/falsification/claim_revision_log.json','records',24),
}
UNKNOWN_PATH = 'reconstruction/UNKNOWNS.md'
LOCK_PREFIXES = ('evidence/', 'research/', 'reconstruction/provenance/', 'reconstruction/falsification/', 'reconstruction/system/', 'methodology/')
EXCLUDED_FILES = {'evidence/README.md','research/README.md','research/FOUNDATIONS.md','research/HISTORY.md','research/REPRODUCTION.md','methodology/README.md','methodology/SCHEMA.md','methodology/PROTOCOL.md','methodology/EWTAR_SPEC.md','methodology/source_admission.md','reconstruction/provenance/README.md','reconstruction/falsification/README.md','reconstruction/system/README.md'}
EXPLICIT_FILES = {'reconstruction/CLAIMS.json',UNKNOWN_PATH}
# Frozen data, schema, existing executable validators, and model files; prose may evolve at later editorial steps.
class RegistryError(ValueError): pass

def require(condition, message):
    if not condition: raise RegistryError(message)

def sha_bytes(content): return hashlib.sha256(content).hexdigest()
def canonical(obj): return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',',':')).encode('utf-8')
def sha(obj): return sha_bytes(canonical(obj))
def read(p): return json.loads(p.read_text(encoding='utf-8'))

def checked_file(root, p):
    rel = Path(p)
    require(not rel.is_absolute() and '..' not in rel.parts, 'unsafe lock path: '+p)
    q = root/rel
    require(q.is_file() and q.resolve().is_relative_to(root.resolve()) and not q.is_symlink(), 'missing/unsafe lock file: '+p)
    return q

def checked_rows(root, registry):
    path, key, count = REGISTRIES[registry]
    rows = read(checked_file(root,path))[key]
    require(len(rows) == count, 'unexpected '+registry+' count')
    require(len({x['id'] for x in rows}) == count, 'duplicate '+registry+' ID')
    return rows

def unknowns(root):
    raw=checked_file(root,UNKNOWN_PATH).read_text(encoding='utf-8')
    hits=list(re.finditer(r'^## (U-\d\d) — (.+)$',raw,re.M))
    require(len(hits)==12 and [x.group(1) for x in hits]==[f'U-{i:02}' for i in range(1,13)],'unknown ID/count/order drift')
    return [dict(id=m.group(1),title=m.group(2),status='UNKNOWN',content_sha256=sha_bytes(raw[m.start():hits[i+1].start() if i+1<len(hits) else len(raw)].encode('utf-8'))) for i,m in enumerate(hits)]

def semantic_registry(root):
    rows={k:checked_rows(root,k) for k in REGISTRIES}
    S,O,C=[{x['id']:x for x in rows[k]} for k in ('sources','observations','claims')]
    for key,prefix,store in [('sources','S',S),('observations','O',O),('claims','C',C)]:
        require(list(store)==[f'{prefix}-{i:03}' for i in range(1, len(store)+1)],f'{key} ID/order drift')
    require(collections.Counter(o['status'] for o in O.values())=={'PUBLISHED_CONTRACT_OBSERVED':5,'PROPOSED_SOURCE_OBSERVATION':107},'observation status drift')
    require(collections.Counter(c['status'] for c in C.values())=={'HYPOTHESIS':22,'UNKNOWN':2},'claim status drift')
    for oid,o in O.items(): require(o['source_id'] in S,'dangling observation source '+oid)
    for cid,c in C.items():
        require(set(c['public_source_ids'])<=S.keys(),'dangling claim source '+cid)
        require(set(c['related_observation_ids']+c['proposed_observation_ids'])<=O.keys(),'dangling claim observation '+cid)
        require(all(O[o]['status']=='PUBLISHED_CONTRACT_OBSERVED' for o in c['related_observation_ids']),'review conflation '+cid)
        require(all(O[o]['status']=='PROPOSED_SOURCE_OBSERVATION' for o in c['proposed_observation_ids']),'proposal conflation '+cid)
    hist=read(checked_file(root,REGISTRIES['history'][0]));commits=hist['commits']
    require(len(commits)==6 and commits[0]['registry_state']=='NOT_AVAILABLE','historical chain coverage drift')
    known=[x for x in commits if x['registry_state']=='RETRIEVED']
    require(len(known)==5 and known[-1]['sha']==hist['baseline_sha'],'history baseline drift')
    for i,c in enumerate(commits): require(c['parents']==([commits[i-1]['sha']] if i else []),'history parent drift')
    require({x['id'] for x in rows['history']}==C.keys(),'history claim coverage')
    for rec in rows['history']:
        cid=rec['id'];events=rec['events'];claim=C[cid]
        require(rec['statement']==claim['claim'],'historical statement drift '+cid)
        require(len(events)==len(known),'historical snapshot count drift '+cid)
        links=dict(events[0]['initial_source_links']);
        for i,event in enumerate(events):
            require(event['commit']==known[i]['sha'] and event['recorded_at']==known[i]['date'] and event['previous_commit']==(known[i-1]['sha'] if i else None),'historical snapshot order drift '+cid)
            require(event['status']==claim['status'] and event['review_event'] is False,'historical status/review fabricated '+cid)
            if i:
                require(set(event['changed_fields'])==set(event['changes']),'historical changes mismatch '+cid)
                links.update(event['changes'])
        require(all(links[k]==claim[k] for k in ('public_source_ids','related_observation_ids','proposed_observation_ids')),'historical link reconstruction drift '+cid)
        if 'source_verification' in links: require(links['source_verification']==claim['source_verification'],'source verification history drift '+cid)
    log=read(checked_file(root,REGISTRIES['supplemental_log'][0]));require(log['canonical_review_events_added']==0 and log['previous_history_preserved'] is True,'supplemental log review semantics drift')
    require({x['claim_id'] for x in rows['supplemental_log']}==C.keys(),'supplemental log claim coverage')
    previous=None
    for e in rows['supplemental_log']:
        c=C[e['claim_id']];require(e['record_hash']==sha(c),'supplemental record digest drift')
        require(e['prior_status']==e['after_status']==c['status'] and e['prior_statement']==e['after_statement']==c['claim'] and e['canonical_review_event'] is False,'supplemental promotion fabricated')
        require(e['previous_entry_hash']==previous and e['entry_hash']==sha({k:v for k,v in e.items() if k!='entry_hash'}),'supplemental hash chain drift')
        previous=e['entry_hash']
    return rows,unknowns(root)

def replay_redaction_from_original(raw):
    require(sha_bytes(raw)==REDACTION_HISTORICAL_SHA,'historical replay digest mismatch')
    original=json.loads(raw)
    require(set(original)=={'revision','execution','results'} and isinstance(original['revision'],str),'historical replay shape mismatch')
    revised,count=re.subn(rb'("revision"\s*:\s*)"[0-9a-f]{40}"',rb'\g<1>null',raw,count=1)
    require(count==1 and sha_bytes(revised)==REDACTION_CURRENT_SHA,'unexpected replay redaction bytes')
    redacted=json.loads(revised)
    require(redacted=={**original,'revision':None},'replay redaction changed payload')
    return dict(path=REDACTION_PATH,historical_sha256=REDACTION_HISTORICAL_SHA,current_sha256=REDACTION_CURRENT_SHA,
                transformation='Only root revision changed to null; unverifiable historical revision identifier omitted.',
                execution_sha256=sha(original['execution']),results_sha256=sha(original['results']),
                result_count=len(original['results']))

def verify_replay_redaction(root,lock):
    r=lock['redaction_exception']
    require(r['path']==REDACTION_PATH and r['historical_sha256']==REDACTION_HISTORICAL_SHA and r['current_sha256']==REDACTION_CURRENT_SHA,
            'replay redaction exception mismatch')
    require(lock['files'][REDACTION_PATH]==REDACTION_CURRENT_SHA,'replay current lock digest mismatch')
    raw=checked_file(root,REDACTION_PATH).read_bytes()
    require(sha_bytes(raw)==REDACTION_CURRENT_SHA,'replay current redacted byte digest mismatch')
    replay=json.loads(raw)
    require(set(replay)=={'revision','execution','results'} and replay['revision'] is None,'replay root revision must be null')
    require(sha(replay['execution'])==r['execution_sha256'] and sha(replay['results'])==r['results_sha256'] and len(replay['results'])==r['result_count']==17,
            'replay results/execution payload mismatch')
    return r

def build_lock(root, baseline_manifest):
    """Explicit generation from an independently pinned 1.12 manifest only."""
    m=read(baseline_manifest)
    require(sha_bytes(json.dumps(m,sort_keys=True,separators=(',',':')).encode())==BASELINE_DIGEST and len(m)==641,'unrecognized independent 1.12 baseline manifest')
    for p,d in m.items():require(sha_bytes(checked_file(root,p).read_bytes())==d,'1.12 baseline byte mismatch '+p)
    rows,U=semantic_registry(root)
    files={p:d for p,d in sorted(m.items()) if (p.startswith(LOCK_PREFIXES) and p not in EXCLUDED_FILES and not p.endswith('.md')) or p in EXPLICIT_FILES}
    require(files[REDACTION_PATH]==REDACTION_HISTORICAL_SHA,'historical replay absent from frozen manifest')
    redaction=replay_redaction_from_original(checked_file(root,REDACTION_PATH).read_bytes())
    files[REDACTION_PATH]=REDACTION_CURRENT_SHA
    projections={k:[dict(id=x['id'],path=REGISTRIES[k][0],json_pointer=f'/{REGISTRIES[k][1]}/{i}',status=x.get('status',x.get('after_status')),record_sha256=sha(x)) for i,x in enumerate(v)] for k,v in rows.items()}
    return dict(schema_version=LOCK_VERSION,baseline_version=BASELINE_VERSION,baseline_manifest_sha256=BASELINE_DIGEST,public_main_sha=PUBLIC_MAIN,historical_cutoff=CUTOFF,public_review_date='2026-12-27',scope='Immutable byte lock and per-record lookup with one explicit replay metadata redaction; not external truth or authenticity. No new reviews.',redaction_exception=redaction,files=files,record_index=projections,unknown_index=U,canonical_review_events_added=0,history_claim_snapshots=120,history_git_registry_snapshots=5,supplemental_nonpromoting_entries=24)

def verify_lock(root,lock):
    require(lock['schema_version']==LOCK_VERSION and lock['baseline_manifest_sha256']==BASELINE_DIGEST and lock['public_main_sha']==PUBLIC_MAIN,'lock baseline drift')
    require(lock['historical_cutoff']==CUTOFF and lock['canonical_review_events_added']==0,'lock scope/review drift')
    for p,d in lock['files'].items():require(sha_bytes(checked_file(root,p).read_bytes())==d,'frozen byte digest mismatch '+p)
    redaction=verify_replay_redaction(root,lock)
    rows,U=semantic_registry(root)
    for k,v in rows.items():
        expected=[dict(id=x['id'],path=REGISTRIES[k][0],json_pointer=f'/{REGISTRIES[k][1]}/{i}',status=x.get('status',x.get('after_status')),record_sha256=sha(x)) for i,x in enumerate(v)]
        require(lock['record_index'][k]==expected,'record lookup/hash drift '+k)
    require(lock['unknown_index']==U,'unknown section fingerprint drift')
    return dict(status='PASS',frozen_files=len(lock['files']),byte_identical_baseline_files=len(lock['files'])-1,explicit_metadata_redactions=1,replay_payload_preserved=True,sources=len(rows['sources']),observations=len(rows['observations']),claims=len(rows['claims']),unknowns=len(U),history_snapshots=sum(len(x['events']) for x in rows['history']),supplemental_nonpromoting_entries=len(rows['supplemental_log']),canonical_review_events_added=0)

def existing_ewtar(root):
    path=root/'methodology/validator_tests'
    sys.path.insert(0,str(path.resolve()))
    # This verified local source implements existing canonical projected semantics.
    migrate=importlib.import_module('migrate');validate=importlib.import_module('validate')
    bundle=migrate.build(root)
    result=validate.validate(bundle,baseline=root)
    require(not bundle['claim_reviews'] and not bundle['observation_reviews'],'frozen migration introduced review events')
    return bundle,result,validate

def write_external(path,root,obj):
    require(not path.resolve().is_relative_to(root.resolve()),'output must be outside frozen checkout')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);p.add_argument('--lock',type=Path,required=True)
    p.add_argument('--build-from-pinned-manifest',type=Path,help='generate lock only from exact independently retained 641-file 1.12 manifest')
    p.add_argument('--expected-lock-sha256',default=LOCK_SHA256,help='expected raw lock file SHA-256 independently retained; use committed default only for this frozen audit')
    p.add_argument('--emit-sidecar',type=Path,help='optional typed sidecar output outside immutable checkout')
    p.add_argument('--previous-sidecar',type=Path);p.add_argument('--previous-sha256');p.add_argument('--candidate-sidecar',type=Path)
    a=p.parse_args();root=a.root.resolve()
    if a.build_from_pinned_manifest:
        lock=build_lock(root,a.build_from_pinned_manifest);write_external(a.lock,root,lock)
        require(sha_bytes(a.lock.read_bytes())==a.expected_lock_sha256,'pinned lock file SHA-256 mismatch')
        print(json.dumps({'status':'LOCK_BUILT_FROM_ORIGINAL','note':'Verify against the separately redacted candidate; historical baseline remains unchanged.'}));return
    else:lock=read(a.lock)
    require(sha_bytes(a.lock.read_bytes())==a.expected_lock_sha256,'pinned lock file SHA-256 mismatch')
    r=verify_lock(root,lock);bundle,bresult,validator=existing_ewtar(root);r['ewtar']=bresult;r['sidecar_canonical_sha256']=sha(bundle)
    if any((a.previous_sidecar,a.previous_sha256,a.candidate_sidecar)):
        require(all((a.previous_sidecar,a.previous_sha256,a.candidate_sidecar)),'extension requires independently retained previous sidecar/hash and proposed candidate')
        require(sha_bytes(a.previous_sidecar.read_bytes())==a.previous_sha256,'previous sidecar hash mismatch')
        prev=read(a.previous_sidecar);future=read(a.candidate_sidecar)
        validator.validate(prev,baseline=root);r['append_only_extension']=validator.validate(future,baseline=root,previous=prev)
    if a.emit_sidecar:write_external(a.emit_sidecar,root,bundle)
    print(json.dumps(r,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
