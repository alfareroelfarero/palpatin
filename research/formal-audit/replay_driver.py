"""Stage07 reproduction: run existing mathematical toy programs, no network."""
from pathlib import Path
import subprocess, hashlib, json, platform, sys, time, os
base=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]).resolve()
out.mkdir(parents=True,exist_ok=True)
def digest(b):return hashlib.sha256(b).hexdigest()
def filehash(p):return digest(p.read_bytes())
manifest=json.loads((base/'evidence/manifest.json').read_text())
prior=json.loads((base/manifest['replay']['path']).read_text())
expected={r['name']:r['output'] for r in prior['results']}
files=manifest['models'] + [{'path':manifest['replay']['path'],'sha256':manifest['replay']['sha256']}]
integrity=[dict(path=x['path'],expected=x['sha256'],actual=filehash(base/x['path'])) for x in files]
assert all(x['expected']==x['actual'] for x in integrity)
assert len(integrity)==19
def run(label,args,expected_output=None,limit=240):
    t=time.monotonic_ns()
    p=subprocess.run(args,cwd=base,capture_output=True,timeout=limit)
    elapsed=(time.monotonic_ns()-t)/1e9
    (out/f'{label}.stdout.json').write_bytes(p.stdout)
    (out/f'{label}.stderr.txt').write_bytes(p.stderr)
    try:parsed=json.loads(p.stdout)
    except Exception:parsed=None
    compared=(parsed==expected_output) if expected_output is not None else None
    status='RUN_PASS' if p.returncode==0 and parsed is not None and compared is not False else 'FAIL'
    return dict(name=label,command=args,duration_seconds=elapsed,exit_code=p.returncode,stdout_sha256=digest(p.stdout),stderr_sha256=digest(p.stderr),stdout_file=f'{label}.stdout.json',stderr_file=f'{label}.stderr.txt',prior_parsed_output_equal=compared,status=status,seed='deterministic enumeration, no PRNG observed')
node=subprocess.check_output(['node','--version'],text=True).strip()
run_all=run('suite',['node','research/unified-core-run-suite.mjs'],prior)
model_runs=[]
for n,e in expected.items():
    path=f'research/unified-core-{n}-model.mjs'
    r=run(n,['node',path],e)
    r['source_path']=path;r['source_sha256']=filehash(base/path)
    model_runs.append(r)
    print(n,r['status'],r['duration_seconds'],flush=True)
val=run('validate-investigation',['python3','scripts/validate-investigation.py'])
report=dict(baseline_commit='c731ce012bbe3bcaf55b54811ecd8d944d0eeae8',scope='independent rerun of local bounded mathematical models only',actual_runtime=dict(node=node,pinned_prior_node=manifest['replay']['node_version'],node_version_match=node==manifest['replay']['node_version'],python=sys.version,os=platform.system(),machine=platform.machine(),kernel=platform.release()),source_integrity=integrity,suite=run_all,models=model_runs,validator=val,raw_suite_byte_equal=(out/'suite.stdout.json').read_bytes()==(base/manifest['replay']['path']).read_bytes(),all_models_pass=all(r['status']=='RUN_PASS' for r in model_runs),totals=dict(models=len(model_runs),successful=sum(r['status']=='RUN_PASS' for r in model_runs)),timing='Wall time per subprocess, sequential under shared environment; not a benchmark.')
(out/'reproduction_manifest.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('actual_runtime','suite','validator','raw_suite_byte_equal','totals')},indent=2))
