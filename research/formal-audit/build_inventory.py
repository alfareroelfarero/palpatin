"""Compile recorded inventory from fixed artifacts; no new run is claimed here."""
import csv,json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[1]
r=json.loads((H/'replay_manifest.json').read_text()); run={x['name']:x for x in r['models']}
with (H/'inventory.tsv').open() as f: rows=list(csv.DictReader(f,delimiter='|'))
models=[]
for row in rows:
    runrow=run[row['name']]
    models.append(dict(id='M-'+str(list(run).index(row['name'])+1).zfill(3),**row,origin='MODEL_RESULT',reference_design_origin='OWN_DESIGN',execution_status=runrow['status'],source_path=runrow['source_path'],source_sha256=runrow['source_sha256'],duration_seconds=runrow['duration_seconds'],exit_code=runrow['exit_code'],raw_stdout='runs/'+runrow['stdout_file'],raw_stderr='runs/'+runrow['stderr_file'],stdout_sha256=runrow['stdout_sha256'],prior_parsed_output_equal=runrow['prior_parsed_output_equal'],scope='Finite abstract data/information model; no vendor/physical inference',proof_status='BOUNDED_MODEL_CHECK_ONLY',historical_deployment_verified=False))
assert len(models)==len(run)==17
(H/'model_inventory.json').write_text(json.dumps(dict(baseline_commit=r['baseline_commit'],origin='MODEL_RESULT',models=models,counts=dict(total=17,run_pass=sum(m['execution_status']=='RUN_PASS' for m in models)),limits='Timings local single-run observations, not performance or superiority measurements.'),ensure_ascii=False,indent=2)+'\n')
