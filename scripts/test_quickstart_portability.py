#!/usr/bin/env python3
"""Exercise the public entry point under restrictive inherited locale settings."""
from pathlib import Path
import json
import os
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
env={**os.environ,"LC_ALL":"C","PYTHONUTF8":"0","PYTHONCOERCECLOCALE":"0","PYTHONIOENCODING":"ascii"}
def run(*args):
    return subprocess.check_output([sys.executable,"-B",str(ROOT/"scripts/quickstart.py"),*args],cwd=ROOT,env=env).decode("utf-8")
en=run("--lang","en")
ru=run("--lang","ru")
assert "unmet: 240" in en and "unmet: 0" in en
assert "дефицит: 240" in ru and "дефицит: 0" in ru
data=json.loads(run("--json"))
assert data["production_writes"]==data["canonical_registry_writes"]==0 and data["state"]=="COMPLETED"
direct=subprocess.check_output([sys.executable,"-X","utf8","-B",str(ROOT/"docs/agent-lifecycle/scenario_simulator/simulate.py"),"--fault","lost_receipt"],cwd=ROOT,env={**env,"PYTHONIOENCODING":"utf-8"})
assert json.loads(direct)["state"]=="COMPLETED"
print(json.dumps({"status":"PASS","cases":4,"scope":"restrictive inherited locale; direct simulator via UTF-8 interpreter, historical source unchanged; no physical Windows test"}))
