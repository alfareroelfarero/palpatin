#!/usr/bin/env python3
"""Offline, disposable-copy PALPATINE regression orchestration (stdlib runner).

Run from a repository snapshot:
    python3 scripts/validate_all.py --log /tmp/palpatine-test-log.json
The runner invokes existing trusted local validators; it does not install
dependencies, fetch external content, execute a GitHub workflow or publish.
Local commands are not an OS-level network/sandbox guarantee.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

@dataclass(frozen=True)
class Check:
    name: str
    command: tuple[str, ...]
    requires: tuple[str, ...] = ()
    after: tuple[str, ...] = ()
    result: str = "json_pass"
    timeout: int = 180

# Exact legacy terminal contracts, checked against archived scripts without
# editing their historical output. Negative guard transcripts have N rejection lines.
LEGACY_SUCCESS = {
    "system-catalog": ("Scope, exact provenance joins, open questions, complete claim crosswalk, figure edge matches and deterministic output: PASS", None),
    "system-guards-15": ("15/15 negative controls pass; these tests check representation, not external architecture.", 15),
    "falsification": ("PASS: complete coverage, provenance, immutable statuses, scope, nonpromotion, deterministic generation and synthetic replay", None),
    "falsification-guards-18": ("18/18 negative guards pass; no validation of vendor implementation.", 18),
    "formal-audit-and-nine-supplementals": ("PASS: 17 raw model records, 19 hash checks and 9 supplemental replays; no vendor assertion.", None),
    "formal-guards-12": ("12/12 negative integrity/scope guards pass.", 12),
    "benchmark-frozen-recount": ("PASS: frozen packet and predictions, key, all 50 scored rows, separate synthetic fixture, independent 910-field recount.", None),
    "benchmark-guards-12": ("12/12 negative integrity/scope guards pass.", 12),
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def file_digest(p: Path) -> str:
    with p.open("rb") as f:
        d=hashlib.sha256()
        for block in iter(lambda: f.read(1024*1024), b""):
            d.update(block)
    return d.hexdigest()

def inventory(base: Path) -> dict[str, str]:
    """Inventory the exact non-VCS regular-file snapshot; reject symlinks."""
    out={}
    for folder, dirs, files in os.walk(base, topdown=True, followlinks=False):
        root=Path(folder)
        if root == base:
            dirs[:]=[d for d in dirs if d != ".git"]
            files=[f for f in files if f != ".git"]
        for d in dirs:
            p=root/d
            if p.is_symlink() or not p.is_dir():
                raise ValueError(f"unsupported directory entry: {p.relative_to(base).as_posix()}")
        for f in files:
            p=root/f
            if p.is_symlink() or not stat.S_ISREG(p.stat().st_mode):
                raise ValueError(f"unsupported file entry: {p.relative_to(base).as_posix()}")
            out[p.relative_to(base).as_posix()]=file_digest(p)
    return dict(sorted(out.items()))

def manifest_digest(mapping: dict[str, str]) -> str:
    # Matches release candidate canonical manifest digest convention.
    return sha(json.dumps(mapping, sort_keys=True, separators=(",",":")).encode())

def diff(a: dict[str,str], b: dict[str,str]) -> dict[str,list[str]]:
    return {"added": sorted(b.keys()-a.keys()),
            "deleted": sorted(a.keys()-b.keys()),
            "changed": sorted(k for k in a.keys() & b.keys() if a[k]!=b[k])}

def strict_result_json(data: bytes):
    def pairs(items):
        result={}
        for key,value in items:
            if key in result: raise ValueError("duplicate key in validator JSON")
            result[key]=value
        return result
    def constant(_): raise ValueError("nonfinite validator JSON value")
    return json.loads(data,object_pairs_hook=pairs,parse_constant=constant)

def check_json_pass(data: bytes) -> dict:
    obj=strict_result_json(data)
    if not isinstance(obj, dict) or obj.get("status") != "PASS":
        raise ValueError("expected structured status PASS")
    return obj

def summary_fields(obj: dict) -> dict:
    # Small, noninvented flattened facts from the invoked check.
    return {k:v for k,v in obj.items() if isinstance(v,(str,int,float,bool,type(None)))}

def run_command(c: Check, base: Path, temp: Path, env: dict[str,str],
                prerequisites: dict[str,bool], prior: dict[str,str]) -> dict:
    started=time.monotonic()
    record={"name":c.name,"command":list(c.command),"requires":list(c.requires),
            "depends_on":list(c.after)}
    missing=[r for r in c.requires if not prerequisites.get(r,False)]
    blocked=[r for r in c.after if prior.get(r)!="PASS"]
    if missing or blocked:
        return {**record,"status":"NOT_RUN","reason":f"missing prerequisites={missing}; upstream non-PASS={blocked}","duration_seconds":0}
    p_args=[x.replace("$TEMP",str(temp)) for x in c.command]
    p_args[0]=sys.executable if p_args[0]=="$PYTHON" else shutil.which("node") or "node"
    p=Path(p_args[1]) if len(p_args)>1 else None
    if p is None or not (base/p).is_file():
        return {**record,"status":"FAIL","reason":"required local validator missing","duration_seconds":0}
    try:
        proc=subprocess.run(p_args,cwd=base,env=env,capture_output=True,timeout=c.timeout,check=False)
    except subprocess.TimeoutExpired as e:
        return {**record,"status":"FAIL","reason":f"timeout ({c.timeout}s)","duration_seconds":round(time.monotonic()-started,6),
                "stdout_sha256":sha(e.stdout or b""),"stderr_sha256":sha(e.stderr or b"")}
    except OSError as e:
        return {**record,"status":"FAIL","reason":f"subprocess error: {e.__class__.__name__}","duration_seconds":round(time.monotonic()-started,6)}
    record.update(returncode=proc.returncode,duration_seconds=round(time.monotonic()-started,6),
                  stdout_sha256=sha(proc.stdout),stderr_sha256=sha(proc.stderr),
                  stdout_bytes=len(proc.stdout),stderr_bytes=len(proc.stderr),
                  stdout_tail=proc.stdout.decode("utf-8",errors="replace")[-2000:],
                  stderr_tail=proc.stderr.decode("utf-8",errors="replace")[-2000:])
    if c.name=="public-candidate-scan":
        # A scanner may encounter private strings: preserve status and digests,
        # never copy scanner output into the aggregate log.
        record.pop("stdout_tail",None)
        record.pop("stderr_tail",None)
        record["output_redacted"]=True
    if proc.returncode:
        return {**record,"status":"FAIL","reason":"nonzero validator exit"}
    try:
        if c.result=="json_pass":
            obj=check_json_pass(proc.stdout)
            if c.name!="public-candidate-scan": record["observed"]=summary_fields(obj)
        elif c.result=="typed_migration":
            x=strict_result_json(proc.stdout)
            if x!={"sources":129,"observations":112,"claims":24,"claim_reviews":0,"observation_reviews":0}:
                raise ValueError("unexpected frozen typed migration shape")
            record["observed"]=x
        elif c.result=="typed_validation":
            x=strict_result_json(proc.stdout)
            if not isinstance(x,dict) or x.get("sources")!=129 or x.get("observations")!=112 or x.get("claims")!=24:
                raise ValueError("unexpected typed validation counts")
            record["observed"]=summary_fields(x)
        elif c.result=="suite_bytes":
            expected=base/"evidence/model-replay-local.json"
            if proc.stdout!=expected.read_bytes():
                raise ValueError("fresh model suite bytes differ from frozen replay")
            x=strict_result_json(proc.stdout)
            if x.get("passed")!=17 or x.get("total")!=17 or len(x.get("results",[]))!=17 or not all(v.get("pass") is True for v in x["results"]):
                raise ValueError("not all original 17 models passed")
            record["observed"]={"models":17,"passed":17,"frozen_bytes_equal":True,"expected_sha256":file_digest(expected)}
        elif c.result=="legacy_exact":
            # Historical validators stay byte-exact. Accept only the reviewed
            # terminal success line, not a PASS substring or prose denominator.
            lines=proc.stdout.decode("utf-8").splitlines()
            terminal, guards=LEGACY_SUCCESS[c.name]
            if not lines or lines[-1]!=terminal:
                raise ValueError("unexpected legacy validator terminal result")
            if guards is not None:
                if len(lines)!=guards+1 or not all(line.endswith(" rejected") for line in lines[:-1]):
                    raise ValueError("legacy negative-control results incomplete")
                record["observed"]={"negative_controls": guards, "passed": guards}
        elif c.result=="quickstart_exact":
            expected=["PALPATINE / CARTON-DEMO","18 steps; synthetic inputs, local simulation",
                      "WAIT  | h72:   0 | h96: 960 | unmet: 240",
                      "SPLIT | h72: 480 | h96: 720 | unmet: 0",
                      "Real writes: 0. No closed-system test."]
            if proc.stdout.decode("utf-8").splitlines()!=expected:
                raise ValueError("unexpected quickstart result")
        else:
            raise ValueError(f"unknown result parser {c.result}")
    except (ValueError,TypeError,KeyError,OSError,UnicodeError) as e:
        return {**record,"status":"FAIL","reason":str(e)}
    return {**record,"status":"PASS"}

EXPECTED_PYTHON = "3.12.16"
EXPECTED_PACKAGES = {
    "attrs":"26.1.0", "jsonschema":"4.26.0",
    "jsonschema-specifications":"2025.9.1", "referencing":"0.37.0",
    "rpds-py":"2026.6.3", "typing-extensions":"4.16.0",
}

def specs(extra: list[str], baseline_only: bool=False, release_content_digest=None, release_manifest_sha256=None) -> list[Check]:
    def p(name, path, *args, req=(), after=(), result="json_pass",timeout=180):
        return Check(name,("$PYTHON",path,*args),req,after,result,timeout)
    g="reconstruction/provenance"
    m="methodology/validator_tests"
    b="methodology/benchmark-control"
    a="docs/agent-lifecycle/scenario_tests"
    r="docs/reader-paths"
    baseline = [
        p("investigation","scripts/validate-investigation.py",result="json_pass"),
        p("original-register-guards","scripts/test-investigation-guards.py",result="json_pass"),
        p("ewtar-schema-rules",f"{m}/check_rules_schema.py",req=("jsonschema",),result="json_pass"),
        p("ewtar-sidecar-migration",f"{m}/migrate.py",".","$TEMP/ewtar-sidecar.json",result="typed_migration"),
        p("ewtar-sidecar-validation",f"{m}/validate.py","$TEMP/ewtar-sidecar.json","--baseline",".",req=("jsonschema",),after=("ewtar-sidecar-migration",),result="typed_validation"),
        p("ewtar-negative-guards",f"{m}/test_guards.py",".","$TEMP/ewtar-guards.json",req=("jsonschema",),result="json_pass"),
        p("provenance-graph",f"{g}/validate_graph.py",".",g,result="json_pass"),
        p("provenance-graph-guards",f"{g}/test_graph_guards.py",".",g,result="json_pass"),
        p("provenance-timeline",f"{g}/validate_timeline.py",".",g,result="json_pass"),
        p("provenance-timeline-guards",f"{g}/test_timeline_guards.py",".",g,result="json_pass"),
        p("provenance-overlay",f"{g}/validate_provenance.py",".",g,result="json_pass"),
        p("system-catalog","reconstruction/system/validate_system.py",result="legacy_exact"),
        p("system-guards-15","reconstruction/system/test_system_guards.py",result="legacy_exact"),
        p("falsification","reconstruction/falsification/validate_falsification.py",result="legacy_exact"),
        p("falsification-guards-18","reconstruction/falsification/test_falsification_guards.py",result="legacy_exact"),
        p("formal-audit-and-nine-supplementals","research/formal-audit/validate_formal_audit.py",req=("node",),result="legacy_exact",timeout=900),
        p("formal-guards-12","research/formal-audit/test_formal_guards.py",result="legacy_exact"),
        Check("original-17-model-byte-replay",("$NODE","research/unified-core-run-suite.mjs"),("node",),(),"suite_bytes",900),
        p("benchmark-frozen-recount",f"{b}/validate_benchmark.py",result="legacy_exact"),
        p("benchmark-guards-12",f"{b}/test_benchmark_guards.py",result="legacy_exact"),
        p("ewtar2-finite-replay","methodology/ewtar2/validate.py",result="json_pass",timeout=300),
        p("ewtar2-public-study-replay","reconstruction/ewtar2-application/replay.py","--check",result="json_pass"),
        p("ewtar2-provenance-packet-guard","reconstruction/ewtar2-application/provenance_guard.py","--selftest",result="json_pass"),
        p("reader-map",f"{r}/validate_readers.py",result="json_pass"),
        p("reader-guards",f"{r}/test_reader_guards.py",result="json_pass"),
        p("agent-lifecycle",f"{a}/validate_lifecycle.py",result="json_pass"),
        p("agent-tool-shapes",f"{a}/test_tool_contracts.py",req=("jsonschema",),result="json_pass"),
        p("agent-independent-stock-oracle",f"{a}/palp_10_06_oracle.py",f"{r}/scenario_fixtures.json",result="json_pass"),
        p("agent-independent-acceptance",f"{a}/palp_10_06_acceptance.py",".",result="json_pass"),
        p("agent-mock-v2-regression",f"{a}/test_simulator_v2.py",result="json_pass"),
        p("legacy-atlas","scripts/validate-atlas.py",req=("node",),result="json_pass"),
        p("scientific-atlas","docs/visual-atlas/atlas_sources/validate_visual_atlas.py",result="json_pass"),
    ]
    release_args=["verify"]
    if release_content_digest: release_args+=["--expect-content-digest",release_content_digest]
    if release_manifest_sha256: release_args+=["--expect-manifest-sha256",release_manifest_sha256]
    engineering=[
        p("visual-atlas-markdown","scripts/generate-atlas-markdown.py","--check",result="json_pass"),
        p("visual-atlas-markdown-guards","scripts/test-atlas-markdown.py",result="json_pass"),
        p("registry-lock","scripts/repository_engineering/validate_data_registry.py","--root",".","--lock","docs/repo-engineering/data_registry_lock.json",req=("jsonschema",),result="json_pass"),
        p("registry-negative-guards","scripts/repository_engineering/test_data_registry.py","--root",".","--lock","docs/repo-engineering/data_registry_lock.json",req=("jsonschema",),result="json_pass"),
        p("repository-links","scripts/validate_links.py","--root",".",result="json_pass"),
        p("documentation-cross-link-graph","scripts/repository_engineering/validate_doc_graph.py","--root",".",result="json_pass"),
        p("repository-link-guards","scripts/test_link_guards.py",result="json_pass"),
        p("public-candidate-scan","scripts/repository_engineering/scan_public_candidate.py","."),
        p("public-scanner-negative-guards","scripts/repository_engineering/scan_public_candidate.py","--self-test",result="json_pass"),
        p("runner-negative-guards","scripts/test-validate-all.py",result="json_pass"),
        p("release-manifest-lock","scripts/release_manifest.py",*release_args,result="json_pass"),
        p("release-manifest-negative-guards","scripts/test_release_manifest.py",result="json_pass"),
        p("atlas-v2-recount","scripts/recount_atlas.py",result="json_pass"),
        p("responsive-readme-diagrams","scripts/visual_guide.py",result="json_pass"),
        p("research-guide","scripts/research_guide.py",result="json_pass"),
        p("atlas-v2-projection","scripts/build_architecture_atlas.py",result="json_pass"),
        p("international-readme-projection","scripts/generate-international-readme.py",result="json_pass"),
        p("international-readme-guards","scripts/test-international-readme.py",result="json_pass"),
        p("atlas-native-diagram-source-guards","scripts/readme_atlas_diagrams.py",result="json_pass"),
        p("atlas-seventeen-result-plates","scripts/readme_atlas_results.py","--check",result="json_pass"),
        p("readme-explainer-figures","scripts/generate_readme_explainer.py",result="json_pass"),
        p("readme-architecture-plates","scripts/generate_readme_architecture.py",result="json_pass"),
        p("readme-quickstart","scripts/quickstart.py",result="quickstart_exact"),
        p("quickstart-portability","scripts/test_quickstart_portability.py",result="json_pass"),
        p("git-byte-checkout","scripts/test_git_byte_checkout.py",req=("git",),result="json_pass"),
        Check("atlas-browser-regression",("$NODE","scripts/test_atlas_browser.mjs"),("node",),(),"json_pass"),
        p("monograph-source-citation-lock","scripts/validate-monograph.py",result="json_pass"),
        p("monograph-negative-guards","scripts/validate-monograph.py","--self-test",result="json_pass"),
        p("monograph-independent-numerical-recount","docs/monograph/validate_recount.py",result="json_pass"),
        p("exhibit-deterministic-build","docs/exhibition/build_preview.py","--check",result="json_pass"),
        p("exhibit-offline-projection-and-controls","docs/exhibition/validate_exhibition.py",result="json_pass"),
        p("exhibit-negative-guards","docs/exhibition/validate_exhibition.py","--self-test",result="json_pass"),
    ]
    return baseline+([] if baseline_only else engineering)+[p(f"extra:{x}",x) for x in extra]

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1],help="repository root (default inferred from script placement)")
    ap.add_argument("--log",type=Path,required=True,help="new JSON report path outside repository snapshot")
    ap.add_argument("--release-content-digest",help="independently retained content digest for release verifier")
    ap.add_argument("--release-manifest-sha256",help="independently retained manifest raw SHA-256 for release verifier")
    ap.add_argument("--baseline-only",action="store_true",help="verify the earlier 1.12 snapshot only; explicitly exclude stage12 checks")
    ap.add_argument("--extra-python",action="append",default=[],metavar="REPO_RELATIVE_PY",help="explicit trusted additional local validator (no arguments; repeatable)")
    args=ap.parse_args()
    base=args.root.resolve()
    log=args.log.resolve()
    if log.is_relative_to(base):
        ap.error("--log must be outside repository")
    if log.exists():
        ap.error("--log already exists; choose a fresh report path")
    if not (base/"evidence/manifest.json").is_file() or not (base/"README.md").is_file():
        ap.error("--root is not a PALPATINE snapshot")
    for x in args.extra_python:
        p=Path(x)
        if p.is_absolute() or ".." in p.parts or p.suffix!=".py" or not (base/p).resolve().is_relative_to(base) or not (base/p).is_file():
            ap.error(f"invalid extra validator path: {x}")
    start=time.monotonic()
    # Do not expose ambient secret variables to subprocesses; preserve only
    # conventional OS/executable-resolution settings required on local hosts.
    keys={"PATH","SYSTEMROOT","WINDIR","COMSPEC","PATHEXT","LANG","LC_ALL","LD_LIBRARY_PATH","DYLD_LIBRARY_PATH"}
    env={k:v for k,v in os.environ.items() if k.upper() in keys}
    env.update(PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1",PYTHONOPTIMIZE="0",TZ="UTC")
    node_path=shutil.which("node")
    node_version=None
    if node_path:
        try:
            v=subprocess.check_output([node_path,"--version"],env=env,timeout=10)
            node_version=v.decode().strip()
        except (OSError,subprocess.SubprocessError,UnicodeError):
            pass
    installed={}
    for package in EXPECTED_PACKAGES:
        try: installed[package]=importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError: installed[package]=None
    schema_version=installed["jsonschema"]
    req={"node":node_version is not None,"jsonschema":schema_version is not None,"git":shutil.which("git") is not None}
    before=inventory(base)
    # Node/runtime pin checked independently from actual execution; a different
    # installed version can still execute but is not the pinned environment.
    version_match={"node":node_version=="v24.24.0","python":platform.python_version()==EXPECTED_PYTHON,**{name:installed[name]==version for name,version in EXPECTED_PACKAGES.items()}}
    results=[]
    copy_changes=None
    try:
        with tempfile.TemporaryDirectory(prefix="palpatine-local-suite-") as raw:
            temp=Path(raw)
            copy_root=temp/"repo"
            shutil.copytree(base,copy_root,symlinks=False,
                ignore=lambda p,names: [".git"] if Path(p)==base and ".git" in names else [])
            if inventory(copy_root)!=before:
                raise RuntimeError("disposable copy hash mismatch before execution")
            os_temp=temp/"tmp";os_temp.mkdir()
            home=temp/"home";home.mkdir()
            env.update(TMPDIR=str(os_temp),TEMP=str(os_temp),TMP=str(os_temp),HOME=str(home),
                       XDG_CONFIG_HOME=str(home),XDG_CACHE_HOME=str(home))
            prior={}
            for c in specs(args.extra_python,args.baseline_only,args.release_content_digest,args.release_manifest_sha256):
                q=run_command(c,copy_root,temp,env,req,prior)
                results.append(q);prior[c.name]=q["status"]
            copy_changes=diff(before,inventory(copy_root))
    except (OSError,ValueError,RuntimeError) as e:
        results.append({"name":"orchestration","status":"FAIL","reason":str(e)})
    after=inventory(base)
    original_changes=diff(before,after)
    if any(original_changes.values()):
        results.append({"name":"source-snapshot-integrity","status":"FAIL","reason":"original bytes changed during run"})
    if copy_changes is None or any(copy_changes.values()):
        results.append({"name":"disposable-copy-integrity","status":"FAIL","reason":"local validator altered protected copy bytes or file inventory"})
    counts={s:sum(r["status"]==s for r in results) for s in ("PASS","FAIL","NOT_RUN")}
    status="FAIL" if counts["FAIL"] else "PARTIAL" if counts["NOT_RUN"] or not all(version_match.values()) else "PASS"
    report={"schema_version":1,"status":status,"baseline_only":args.baseline_only,"scope":"Local bounded research integrity and regression only; not external source truth, vendor deployment, new blinded benchmark, real user study, live GitHub CI, browser or network-isolation certification.",
            "versions":{"python":platform.python_version(),"node":node_version,"jsonschema":schema_version,"validator_packages":installed,"pinned_version_match":version_match},
            "source_snapshot":{"files":len(before),"manifest_sha256":manifest_digest(before),"original_changes":original_changes,"disposable_copy_changes":copy_changes,"copy_used":True,"git_metadata_excluded":True},
            "counts":counts,"duration_seconds":round(time.monotonic()-start,6),"checks":results}
    log.parent.mkdir(parents=True,exist_ok=True)
    with log.open("x",encoding="utf-8") as f:
        f.write(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":status,"counts":counts,"source_snapshot":report["source_snapshot"],"versions":report["versions"],"duration_seconds":report["duration_seconds"]},ensure_ascii=False))
    return 0 if status=="PASS" else 1 if status=="FAIL" else 2

if __name__=="__main__":
    raise SystemExit(main())
