#!/usr/bin/env python3
"""Synthetic negative tests for the release lock; all writes to temporary trees."""
from pathlib import Path
import copy
import json
import shutil
import sys
import tempfile
import zipfile
sys.dont_write_bytecode=True
import release_manifest as rm

results=[]
def check(name, f):
    f(); results.append({'case':name,'expected':'accept','result':'PASS'})
def reject(name, f):
    try: f()
    except (rm.ManifestError, OSError, UnicodeError, ValueError): results.append({'case':name,'expected':'reject','result':'PASS'});return
    raise AssertionError(f'negative case accepted: {name}')

with tempfile.TemporaryDirectory(prefix='palpatine-release-guards-') as td:
    area=Path(td); root=area/'fixture';root.mkdir();(root/'docs').mkdir();(root/'README.md').write_bytes(b'old readme\n');(root/'docs'/'x.md').write_bytes(b'old x\n')
    flat=area/'prior.json';previous={p:v['sha256'] for p,v in rm.scan(root).items()};flat.write_text(json.dumps(previous,indent=2));d=rm.content_digest(previous)
    opts=('1.13','2026-12-29','417b90586fbae7a7ae41c461e974e2668f7adbdf','1.12',flat,d)
    (root/'README.md').write_bytes(b'new readme\n');(root/'docs'/'y.md').write_bytes(b'new y\n')
    m,raw=rm.build(root,*opts,False);lock=root/rm.MANIFEST
    check('authorized_delta',lambda: (m['delta']=={'created':['docs/y.md'],'changed':[{'path':'README.md','old_sha256':previous['README.md'],'new_sha256':rm.sha_bytes(b'new readme\n')}],'unchanged_count':1,'deleted':[]} or (_ for _ in ()).throw(AssertionError())))
    check('verify_pinned_content_baseline_and_detached_lock',lambda:rm.verify(root,m['content']['sha256'],rm.sha_bytes(raw),flat))
    check('metadata_ignored_and_not_archived',lambda:(root/'.git').mkdir())
    (root/'.git'/'synthetic-marker').write_text('not public data')
    a=area/'a.zip';b=area/'b.zip';a_info=rm.deterministic_zip(root,a,*rm.verify(root));b_info=rm.deterministic_zip(root,b,*rm.verify(root))
    check('deterministic_stored_zip',lambda: (a.read_bytes()==b.read_bytes() and a_info==b_info or (_ for _ in ()).throw(AssertionError())))
    with zipfile.ZipFile(a) as z:
        check('exact_archive_members_fixed_metadata',lambda: (z.namelist()==sorted([*m['files'],rm.MANIFEST]) and all(x.date_time==(1980,1,1,0,0,0) and (x.external_attr>>16)&0o777==0o644 and x.compress_type==zipfile.ZIP_STORED for x in z.infolist()) or (_ for _ in ()).throw(AssertionError())))
    reject('wrong_detached_manifest_sha',lambda:rm.verify(root,expected_manifest='0'*64))
    reject('wrong_expected_content_sha',lambda:rm.verify(root,expected_content='0'*64))
    reject('unapproved_rebuild_without_replace',lambda:rm.build(root,*opts,False))
    reject('archive_inside_candidate',lambda:rm.deterministic_zip(root,root/'out.zip',m,raw))
    reject('archive_destination_exists',lambda:rm.deterministic_zip(root,a,m,raw))
    (root/'README.md').write_bytes(b'bad readme\n');reject('same_size_byte_mutation',lambda:rm.verify(root));(root/'README.md').write_bytes(b'new readme\n')
    (root/'docs'/'x.md').unlink();reject('missing_path',lambda:rm.verify(root));reject('baseline_path_deletion_even_on_rebuild',lambda:rm.build(root,*opts,True));(root/'docs'/'x.md').write_bytes(b'old x\n')
    (root/'docs'/'extra.md').write_text('extra');reject('new_unlocked_path',lambda:rm.verify(root));(root/'docs'/'extra.md').unlink()
    for name in ('redaction_report.private.md','fixture.env','.hidden.md','raw.zip','Thumbs.db','vendor-private.json'):
        p=root/'docs'/name;p.write_text('synthetic');reject('unsafe_path_'+name,lambda:rm.scan(root));p.unlink()
    d1=root/'docs'/'__pycache__';d1.mkdir();(d1/'x.pyc').write_bytes(b'x');reject('cache_directory_rejected',lambda:rm.scan(root));shutil.rmtree(d1)
    d1=root/'docs'/'empty';d1.mkdir();reject('empty_directory_rejected',lambda:rm.scan(root));d1.rmdir()
    p=root/'docs'/'X.md';p.write_text('collision');reject('casefold_collision',lambda:rm.scan(root));p.unlink()
    p=root/'docs'/'symlink.md';p.symlink_to(root/'README.md');reject('symlink_rejected',lambda:rm.scan(root));p.unlink()
    bad=copy.deepcopy(m);bad['files'][rm.MANIFEST]={'sha256':'0'*64,'size_bytes':0};lock.write_text(json.dumps(bad));reject('self_hash_inclusion',lambda:rm.verify(root));lock.write_bytes(raw)
    bad=copy.deepcopy(m);bad['delta']['unchanged_count']=0;lock.write_text(json.dumps(bad));reject('falsified_delta_count',lambda:rm.verify(root));lock.write_bytes(raw)
    # A plausible old digest is not itself authentic; supplied prior baseline catches it.
    bad=copy.deepcopy(m);bad['delta']['changed'][0]['old_sha256']='0'*64;lock.write_text(json.dumps(bad));reject('falsified_old_hash_against_prior',lambda:rm.verify(root,prior_path=flat));lock.write_bytes(raw)
    lock.write_bytes(raw[:-2]+b',"state":"LOCAL_CANDIDATE_NOT_PUBLICATION_PROOF"}\n');reject('duplicate_json_key',lambda:rm.verify(root));lock.write_bytes(raw)
    reject('wrong_baseline_digest',lambda:rm.build(root,'1.13','2026-12-29','417b90586fbae7a7ae41c461e974e2668f7adbdf','1.12',flat,'0'*64,True))
    # New explicit CI path only; legacy lock cannot silently allow it.
    ci=root/rm.CI_WORKFLOW;ci.parent.mkdir(parents=True);ci.write_text("name: synthetic workflow")
    check('explicit_ci_workflow_admitted',lambda: (rm.CI_WORKFLOW in rm.scan(root) or (_ for _ in ()).throw(AssertionError())))
    other=ci.with_name("unexpected.yml");other.write_text("synthetic")
    reject('other_workflow_rejected',lambda: rm.scan(root));other.unlink()
    bad=copy.deepcopy(m);bad['policy']=rm.LEGACY_POLICY;bad['files'][rm.CI_WORKFLOW]={'sha256':rm.sha_bytes(ci.read_bytes()),'size_bytes':len(ci.read_bytes())}
    reject('legacy_policy_cannot_admit_ci',lambda:rm.validate_manifest(bad))
    ci.unlink();ci.parent.rmdir();ci.parent.parent.rmdir()
    legacy=copy.deepcopy(m);legacy['policy']=rm.LEGACY_POLICY
    check('legacy_policy_without_workflow_valid',lambda:rm.validate_manifest(legacy))
    # Future transparent regeneration: prior lock retained outside new candidate.
    prior_lock=area/'prior-lock.json';prior_lock.write_bytes(raw)
    (root/'docs'/'z.md').write_text('authorized next')
    next_lock,next_raw=rm.build(root,'1.14','2026-12-29','417b90586fbae7a7ae41c461e974e2668f7adbdf','1.13',prior_lock,m['content']['sha256'],True)
    check('explicit_next_stage_lock_replacement',lambda:rm.verify(root,next_lock['content']['sha256'],rm.sha_bytes(next_raw),prior_lock))
    check('prior_lock_retained_outside_candidate',lambda: (prior_lock.read_bytes()==raw and next_lock['delta']['created']==['docs/z.md'] and next_lock['delta']['unchanged_count']==len(m['files']) or (_ for _ in ()).throw(AssertionError())))
    # Flat full inventory also works when it contains the previous lock byte hash.
    future_flat=area/'future-flat.json';full={p:r['sha256'] for p,r in next_lock['files'].items()};full[rm.MANIFEST]=rm.sha_bytes(next_raw);future_flat.write_text(json.dumps(full))
    future,d_raw=rm.build(root,'1.15','2026-12-29','417b90586fbae7a7ae41c461e974e2668f7adbdf','1.14',future_flat,rm.content_digest(full),True)
    check('flat_inventory_includes_previous_manifest_no_fake_deletion',lambda:rm.verify(root,future['content']['sha256'],rm.sha_bytes(d_raw),future_flat))

def check_workflow_static():
    # Static policy check, not execution of a hosted workflow or general YAML validation.
    raw=(Path(__file__).resolve().parents[1]/rm.CI_WORKFLOW).read_text(encoding="utf-8")
    assert "permissions:\n  contents: read" in raw
    assert "branches: [main]" in raw and "workflow_dispatch:" in raw
    assert "persist-credentials: false" in raw
    import re
    uses=re.findall(r"^\s*uses:\s*([^\s#]+)",raw,re.M)
    assert len(uses)==3 and all(re.fullmatch(r"actions/(checkout|setup-python|setup-node)@[0-9a-f]{40}",v) for v in uses)
    assert not any(term in raw for term in ("pull_request_target:", "secrets.", "write-all", "contents: write"))
    assert 'scripts/validate_all.py --log "$RUNNER_TEMP/palpatine-check.json"' in raw
    assert "python-version: '3.12.16'" in raw
    assert "--require-hashes --only-binary=:all: -r scripts/validator-requirements.lock.txt" in raw
    # YAML plain scalars cannot contain colon followed by space; keep the exact command quoted.
    assert 'run: "python -m pip install --require-hashes --only-binary=:all: -r scripts/validator-requirements.lock.txt"' in raw
    assert 'cd "$RUNNER_TEMP/palpatine-presentation"\n          npm ci --ignore-scripts --no-audit --no-fund' in raw
    assert 'node "$RUNNER_TEMP/palpatine-presentation/validate.mjs" "$GITHUB_WORKSPACE"' in raw
    assert raw.count("npm ci")==1
    lock=(Path(__file__).resolve().parents[1]/"scripts/validator-requirements.lock.txt").read_text(encoding="utf-8")
    rows=[line for line in lock.splitlines() if line and not line.startswith("#")]
    assert len(rows)==6 and all(re.fullmatch(r"[a-z0-9-]+==[0-9.]+(?: --hash=sha256:[0-9a-f]{64})+",line) for line in rows)

check("actual_workflow_static_read_only_policy",check_workflow_static)

print(json.dumps({'status':'PASS','cases':len(results),'accepted':sum(r['expected']=='accept' for r in results),'rejected':sum(r['expected']=='reject' for r in results),'results':results,'scope':'synthetic temp-only, no Git/network/publication'},indent=2))
