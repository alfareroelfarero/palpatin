#!/usr/bin/env python3
"""Synthetic orchestration checks; no PALPATINE data or external calls."""
from pathlib import Path
import tempfile
import json
import os
import sys
import subprocess
sys.dont_write_bytecode=True
import validate_all as r

def main():
    checks=[]
    def expect(name, condition):
        if not condition: raise AssertionError(name)
        checks.append(name)
    with tempfile.TemporaryDirectory(prefix="palp-runner-guards-") as raw:
        temp=Path(raw); root=temp/"repo"; root.mkdir()
        (root/"evidence").mkdir()
        (root/"README.md").write_text("synthetic orchestration test only\n")
        (root/"evidence/manifest.json").write_text("{}")
        (root/"pass.py").write_text('print(' +repr('{"status":"PASS"}')+')\n')
        (root/"fail.py").write_text("raise SystemExit(4)\n")
        (root/"nonpass.py").write_text("print('{\"status\":\"FAIL\"}')\n")
        (root/"scan.py").write_text('print('+repr('{"status":"PASS","note":"SYNTHETIC scanner output"}')+')\n')
        (root/"timeout.py").write_text("import time; time.sleep(2)\n")
        env={"PATH":os.environ.get("PATH",""),"PYTHONDONTWRITEBYTECODE":"1","PYTHONUTF8":"1","PYTHONOPTIMIZE":"0"}
        for k in ("SYSTEMROOT","WINDIR","COMSPEC","PATHEXT"):
            if k in os.environ: env[k]=os.environ[k]
        env.update(TMPDIR=str(temp),TEMP=str(temp),TMP=str(temp),HOME=str(temp))
        def evaluate(name,script,**kw):
            return r.run_command(r.Check(name,("$PYTHON",script),**kw),root,temp,env,{"node":False},{})
        expect("ordinary success",evaluate("pass","pass.py",result="json_pass")["status"]=="PASS")
        expect("nonzero child exit",evaluate("fail","fail.py")["status"]=="FAIL")
        expect("explicit structured failure cannot become PASS",evaluate("nonpass","nonpass.py")["status"]=="FAIL")
        expect("missing required script fails",evaluate("missing","missing.py")["status"]=="FAIL")
        expect("unavailable prerequisite NOT_RUN",evaluate("missing-node","pass.py",requires=("node",))["status"]=="NOT_RUN")
        expect("non-PASS dependency NOT_RUN",evaluate("upstream","pass.py",after=("unknown-test",))["status"]=="NOT_RUN")
        expect("timeout fails",evaluate("timeout","timeout.py",timeout=0.1)["status"]=="FAIL")
        scan=evaluate("public-candidate-scan","scan.py")
        expect("scanner output suppressed",scan["status"]=="PASS" and scan.get("output_redacted") and "stdout_tail" not in scan)
        def emit(output):
            (root/"result.py").write_text("print("+repr(output)+")\n",encoding="utf-8")
        for value in ("Tests NOT PASS","FAILED",'{"status":"FAILED","note":"not PASS"}',
                      '{"status":"FAIL","status":"PASS"}','{"status":"PASS","metric":NaN}'):
            emit(value)
            expect("structured invalid/contradictory output rejected: "+value,
                   evaluate("typed","result.py",result="json_pass")["status"]=="FAIL")
        terminal,guards=r.LEGACY_SUCCESS["system-guards-15"]
        emit(terminal)
        expect("legacy denominator alone rejected",evaluate("system-guards-15","result.py",result="legacy_exact")["status"]=="FAIL")
        emit("\n".join(["0/15 negative controls passed",terminal]))
        expect("contradictory legacy numerator rejected",evaluate("system-guards-15","result.py",result="legacy_exact")["status"]=="FAIL")
        emit("\n".join([f"synthetic control {i} rejected" for i in range(guards)]+[terminal]))
        expect("complete exact legacy result accepted",evaluate("system-guards-15","result.py",result="legacy_exact")["status"]=="PASS")
        emit("Tests NOT PASS")
        expect("legacy PASS substring rejected",evaluate("system-catalog","result.py",result="legacy_exact")["status"]=="FAIL")
        before=r.inventory(root)
        (root/"pass.py").write_text("print('changed')\n")
        (root/"fail.py").unlink()
        (root/"new.py").write_text("print('new')\n")
        expect("inventory detects content/add/delete",r.diff(before,r.inventory(root))=={"added":["new.py"],"deleted":["fail.py"],"changed":["pass.py"]})
        # Test pinned suite byte equality logic on a complete synthetic JSON packet.
        expected=json.dumps({"scope":"synthetic runner test","passed":17,"total":17,"results":[{"pass":True} for _ in range(17)]},indent=2)+"\n"
        (root/"evidence/model-replay-local.json").write_bytes(expected.encode("utf-8"))
        (root/"suite.py").write_text("import sys; sys.stdout.buffer.write("+repr(expected.encode("utf-8"))+")\n")
        expect("byte-identical 17-item fixture passes",evaluate("suite","suite.py",result="suite_bytes")["status"]=="PASS")
        (root/"suite.py").write_text("import sys; sys.stdout.buffer.write("+repr((expected.rstrip("\n")+" \n").encode("utf-8"))+")\n")
        expect("changed bytes despite equivalent JSON fail",evaluate("suite","suite.py",result="suite_bytes")["status"]=="FAIL")
        # CLI rejection must occur before creating a report inside the source.
        result=subprocess.run([sys.executable,str(Path(r.__file__).resolve()),"--root",str(root),"--log",str(root/"bad-log.json"),"--baseline-only"],capture_output=True,check=False)
        expect("inside-root report refused",result.returncode!=0 and not (root/"bad-log.json").exists())
        result=subprocess.run([sys.executable,str(Path(r.__file__).resolve()),"--root",str(root),"--log",str(temp/"bad-extra.json"),"--extra-python","../escape.py","--baseline-only"],capture_output=True,check=False)
        expect("parent traversal extra script refused",result.returncode!=0 and not (temp/"bad-extra.json").exists())
    print(json.dumps({"status":"PASS","controls":len(checks),"names":checks,"scope":"synthetic orchestration controls only"}))

if __name__=="__main__":
    main()
