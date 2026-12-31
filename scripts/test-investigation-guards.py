#!/usr/bin/env python3
"""Exercise local provenance and epistemic admission guards with isolated mutations."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def check_mutation(name, path, mutate, expected):
    with tempfile.TemporaryDirectory() as d:
        dst=Path(d)/"candidate"
        shutil.copytree(ROOT,dst,ignore=shutil.ignore_patterns(".git","__pycache__"))
        p=dst/path
        data=json.loads(p.read_text(encoding="utf-8"))
        mutate(data)
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        # Update the byte digest deliberately: test semantic guard, not merely a checksum.
        mp=dst/"evidence/manifest.json"
        m=json.loads(mp.read_text(encoding="utf-8"))
        for record in m["evidence_records"]:
            if record["path"]==path:
                record["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
        mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        run=subprocess.run([sys.executable,str(dst/"scripts/validate-investigation.py")],capture_output=True,text=True,timeout=60)
        if run.returncode==0 or expected not in run.stderr:
            raise AssertionError(f"{name}: expected {expected!r}, got {run.returncode}: {run.stderr}")
        return {"case":name,"status":"PASS","rejected_with":expected}

def check_document_mutation(name,path,mutate,expected):
    with tempfile.TemporaryDirectory() as d:
        dst=Path(d)/"candidate"
        shutil.copytree(ROOT,dst,ignore=shutil.ignore_patterns(".git","__pycache__"))
        p=dst/path
        p.write_bytes(mutate(p.read_bytes()))
        run=subprocess.run([sys.executable,str(dst/"scripts/validate-investigation.py")],capture_output=True,text=True,timeout=60)
        if run.returncode==0 or expected not in run.stderr:
            raise AssertionError(f"{name}: expected {expected!r}, got {run.returncode}: {run.stderr}")
        return {"case":name,"status":"PASS","rejected_with":expected}

def replace_status_row(raw,replacement):
    lines=raw.splitlines(keepends=True)
    lines[8]=replacement
    return b"".join(lines)

def main():
    cases=[
        ("original source URL replaced","evidence/source-index.json",lambda d:d["sources"][0].update(url="https://example.invalid/changed"),"baseline source ID/URL drift"),
        ("excerpt falsely marked retrieved","evidence/source-index.json",lambda d:next(x for x in d["sources"] if x["access_depth"]=="INDEXED_EXCERPT").update(verification="RETRIEVED_2026-12-27"),"excerpt/limited source incorrectly promoted"),
        ("restricted source used for proposed observation","evidence/observations.json",lambda d:next(x for x in d["observations"] if x["status"]=="PROPOSED_SOURCE_OBSERVATION").update(source_id="S-001"),"unretrieved observation"),
        ("claim context linkage removed","reconstruction/CLAIMS.json",lambda d:next(x for x in d["claims"] if x["id"]=="C-012").update(contextual_source_ids=[]),"typed context relationship mismatch"),
        ("unsupported claim elevation","reconstruction/CLAIMS.json",lambda d:d["claims"][0].update(status="CONFIRMED"),"unsupported claim promotion"),
        ("source root alias changed","evidence/source-index.json",lambda d:next(x for x in d["sources"] if x["id"]=="S-036").update(root_id="ROOT-SYNTHETIC"),"source root alias mismatch"),
        ("observation root detached","evidence/observations.json",lambda d:next(x for x in d["observations"] if x["id"]=="O-026").update(root_id="ROOT-SYNTHETIC"),"observation source metadata mismatch: root_id"),
        ("live observation falsely backdated","evidence/observations.json",lambda d:next(x for x in d["observations"] if x["id"]=="O-112").update(historical_relation="PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION"),"observation source metadata mismatch: historical_relation"),
        ("wrong public obligation line","research/unified-core-obligations-009.json",lambda d:next(x for x in d["obligations"] if x["id"]=="UO-012")["source"].update(line=0),"obligation line/text"),
        ("wrong projected obligation line","research/unified-core-obligations-009.json",lambda d:next(x for x in d["obligations"] if x["id"]=="UO-008")["source"].update(line=57),"obligation projection scope"),
        ("wrong projected obligation text","research/unified-core-obligations-009.json",lambda d:next(x for x in d["obligations"] if x["id"]=="UO-008")["source"].update(text="changed"),"obligation line/text")
    ]
    baseline=subprocess.run([sys.executable,str(ROOT/"scripts/validate-investigation.py")],capture_output=True,text=True,timeout=60,check=True)
    results=[check_mutation(*case) for case in cases]
    current="| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |\n".encode("utf-8")
    historical="| Статус | ARCHITECTURE IMPLEMENTATION-READY — implementation not yet complete |\n".encode("utf-8")
    document_cases=[
        ("extra projected source edit","architecture/control/adaptive-compute-governor.md",lambda raw:raw+b"\nAdditional content.\n","obligation projection historical blob mismatch"),
        ("status row drift","architecture/control/adaptive-compute-governor.md",lambda raw:replace_status_row(raw,current+b" "), "obligation projection historical blob mismatch"),
        ("status row changed","architecture/control/adaptive-compute-governor.md",lambda raw:replace_status_row(raw,b"| unrelated status |\n"),"obligation projection passport row"),
        ("projected line shifted","architecture/control/adaptive-compute-governor.md",lambda raw:raw.replace(current,b"\n"+current,1),"obligation projection passport row"),
        ("unlisted source cannot project status","specs/contract-standard.md",lambda raw:replace_status_row(raw,current),"obligation blob mismatch"),
        ("old readiness row reintroduced","architecture/control/adaptive-compute-governor.md",lambda raw:replace_status_row(raw,historical),"obligation projection coverage"),
    ]
    results.extend(check_document_mutation(*case) for case in document_cases)
    print(json.dumps({"status":"PASS","baseline":json.loads(baseline.stdout),"negative_cases":results},ensure_ascii=False))
if __name__=="__main__":
    main()
