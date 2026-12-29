"""Integrity, scope and replay verification of stage-07 supplemental audit artifacts."""
import hashlib,json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[1]
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate(inv,r,prior,g,sm):
    assert inv['baseline_commit']==r['baseline_commit']=='c731ce012bbe3bcaf55b54811ecd8d944d0eeae8'
    assert inv['origin']=='MODEL_RESULT' and inv['counts']=={'total':17,'run_pass':17}
    assert r['actual_runtime']['node']==r['actual_runtime']['pinned_prior_node']=='v24.24.0' and r['actual_runtime']['node_version_match']
    assert len(r['source_integrity'])==19 and r['raw_suite_byte_equal'] and r['all_models_pass']
    canon={m['name']:m for m in prior['results']}; nodes={n['id']:n for n in g['nodes'] if n['type']=='MODEL'}
    runs={x['name']:x for x in r['models']}
    assert len(runs)==len(r['models'])==17 and set(runs)==set(canon)
    assert {m['id'] for m in inv['models']}==set(nodes) and len(inv['models'])==17
    for m in inv['models']:
        n=nodes[m['id']];q=runs[m['name']]
        assert n['name']==m['name'] and n['artifact']['sha256']==m['source_sha256']==q['source_sha256']
        assert m['source_path']==q['source_path'] and m['source_sha256']==sha(ROOT/m['source_path'])
        assert m['origin']=='MODEL_RESULT' and m['reference_design_origin']=='OWN_DESIGN' and not m['historical_deployment_verified'] and m['proof_status']=='BOUNDED_MODEL_CHECK_ONLY'
        assert m['execution_status']==q['status']=='RUN_PASS' and m['exit_code']==q['exit_code']==0 and m['prior_parsed_output_equal'] and q['prior_parsed_output_equal']
        assert m['duration_seconds']==q['duration_seconds']>=0 and m['state_domain'] and m['method'] and m['limits']
        assert sha(H/m['raw_stdout'])==m['stdout_sha256']==q['stdout_sha256']
        assert sha(H/m['raw_stderr'])==q['stderr_sha256']
        assert read(H/m['raw_stdout'])==canon[m['name']]['output']
    for x in r['source_integrity']:assert x['expected']==x['actual']==sha(ROOT/x['path'])
    suite=H/'runs/suite.stdout.json'; assert sha(suite)==r['suite']['stdout_sha256'] and read(suite)==prior and suite.read_bytes()==(ROOT/'evidence/model-replay-local.json').read_bytes()
    assert r['suite']['status']=='RUN_PASS' and r['suite']['exit_code']==0
    assert len(sm)==9 and len({s['id'] for s in sm})==9
    for s in sm:
        assert s['version']=='1' and s['origin']=='MODEL_RESULT' and s['scope']=='OWN_DESIGN finite generic information model; vendor evidence NONE'
        assert s['source_sha256']==sha(H/s['source']) and s['result_sha256']==sha(H/s['result'])
    return {'models':len(runs),'source_integrity':len(r['source_integrity']),'supplemental':len(sm)}
def inputs():return read(H/'model_inventory.json'),read(H/'replay_manifest.json'),read(ROOT/'evidence/model-replay-local.json'),read(ROOT/'reconstruction/provenance/evidence_graph.json'),read(H/'supplemental_manifest.json')
def main():
    a=inputs();print(validate(*a))
    before=sha(H/'model_inventory.json');subprocess.run([sys.executable,str(H/'build_inventory.py')],check=True);assert before==sha(H/'model_inventory.json')
    for s in a[-1]:
        expect=read(H/s['result']);actual=json.loads(subprocess.check_output([sys.executable,str(H/s['source'])],text=True,timeout=180))
        for k in s['nondeterministic_fields']:expect.pop(k);actual.pop(k)
        assert expect==actual,s['id']
        print(s['id'],'replayed exact parsed result (duration excluded only when declared)')
    print('PASS: 17 raw model records, 19 hash checks and 9 supplemental replays; no vendor assertion.')
if __name__=='__main__':main()
