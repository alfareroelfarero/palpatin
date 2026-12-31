#!/usr/bin/env python3
"""Exploratory docs-encoded public contract pilot. NOT independent or blind.
Run:
  python oss_pilot.py freeze /tmp/oss-freeze.json
  python oss_pilot.py evaluate /tmp/oss-freeze.json
The first step reads only published help/docstrings and emits the packet,
manual forecasts, signed-rule encoding, and warrants. The second verifies
digest-bearing frozen bytes and runs only safe local observable tests.
No external services, private code, or repository writes by runtime tests.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import platform
import queue
import sqlite3
import subprocess
import tempfile
import time
from datetime import datetime, timezone

from grounded import derive, Ground, Literal, Rule, Scope

DIR = pathlib.Path(__file__).parent
PY_VER = platform.python_version()
SQL_VER = sqlite3.sqlite_version

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def now():
    return datetime.now(timezone.utc).isoformat()

def gitargs(args, cwd=None, allow=(0,)):
    # Isolate test repos from user configuration, hooks and ambient repo env.
    env = {k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, LC_ALL="C")
    if cwd:
        env["HOME"] = str(cwd)
        env["XDG_CONFIG_HOME"] = str(cwd)
    p = subprocess.run(["git", *args], cwd=cwd, env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
    if p.returncode not in allow:
        raise RuntimeError(f"Git exit {p.returncode}: {p.stderr}")
    return p.stdout, p.stderr

GIT_VER = gitargs(["--version"])[0].strip()

def docs_packet():
    docs = {
        "Q-get": queue.Queue.get_nowait.__doc__,
        "Q-put": queue.Queue.put_nowait.__doc__,
        "Q-done": queue.Queue.task_done.__doc__,
        "Q-class": queue.Queue.__doc__,
        "S-connect": sqlite3.connect.__doc__,
        "S-close": sqlite3.Connection.close.__doc__,
        "S-rollback": sqlite3.Connection.rollback.__doc__,
        "S-commit": sqlite3.Connection.commit.__doc__,
        "S-execute": sqlite3.Connection.execute.__doc__,
        "G-init": "\n".join(gitargs(["init", "-h"], allow=(0,129))),
    }
    # Stable primary-document anchors. Fail closed if installed docs change.
    for anchor, phrase in [
        ("Q-get","raise the Empty exception"),("Q-put","raise the Full exception"),
        ("Q-done","Raises a ValueError"),("S-close","not committed implicitly"),
        ("S-rollback","Roll back to the start"),("S-commit","Commit any pending"),
        ("S-connect","SQLite database file"),("G-init","create a bare repository"),
        ("G-init","override the name of the initial branch"),
        ("G-init","separate git dir from working tree"),
    ]:
        if phrase not in docs[anchor]:
            raise ValueError(f"Installed help does not support frozen encoder: {anchor}")
    return docs

# Propositions are scoped to installed exact versions, isolated temp fixtures,
# successful operations, no concurrent mutation; test one concrete witness.
# Candidate alternatives for all units (YES/NO) are listed BEFORE runtime.
QUESTIONS = [
    dict(id="Q1", system="CPython queue", prop="Queue(maxsize=1) with no items raises Empty on get_nowait()", anchors=["Q-get"], stratum="EXPLICIT", warrant=True, alternatives=["Empty raised","returns normally"], discriminator="Observe get_nowait on an empty queue."),
    dict(id="Q2", system="CPython queue", prop="Once Queue(maxsize=1) contains one item, a second put_nowait('b') returns successfully", anchors=["Q-put"], stratum="EXPLICIT", warrant=False, alternatives=["returns successfully","Full raised"], discriminator="Observe second nonblocking put in bounded queue."),
    dict(id="Q3", system="CPython queue", prop="After exactly one put/get and one task_done, a second task_done raises ValueError", anchors=["Q-done"], stratum="EXPLICIT", warrant=True, alternatives=["ValueError raised","returns normally"], discriminator="Execute second task completion call."),
    dict(id="Q4", system="CPython queue", prop="Base Queue returns 'a' before 'b' after sequential put('a'), put('b')", anchors=["Q-class","Q-get","Q-put"], stratum="UNDERDETERMINED", warrant=None, alternatives=["returns a first","returns b first"], discriminator="Obtain ordering contract or observe nonblocking retrieval."),
    dict(id="S1", system="CPython sqlite3 wrapper / SQLite", prop="Closing file-DB connection with an explicit uncommitted insertion commits it implicitly", anchors=["S-close"], stratum="EXPLICIT", warrant=False, alternatives=["insert visible after close","insert absent after close"], discriminator="Reopen file DB and inspect row."),
    dict(id="S2", system="CPython sqlite3 wrapper / SQLite", prop="Explicit rollback restores zero rows after one insertion into pre-existing empty table in a pending transaction", anchors=["S-rollback"], stratum="INFERABLE", warrant=True, alternatives=["zero rows restored","one row retained"], discriminator="Observe count after rollback."),
    dict(id="S3", system="CPython sqlite3 wrapper / SQLite", prop="An explicit commit of one insertion into a file DB leaves one row visible after closing and reopening the same file", anchors=["S-connect","S-commit"], stratum="INFERABLE", warrant=True, alternatives=["one row visible","row absent"], discriminator="Observe reopened DB count."),
    dict(id="S4", system="CPython sqlite3 wrapper / SQLite", prop="Default SELECT 1 fetchone result is a tuple", anchors=["S-connect","S-execute"], stratum="UNDERDETERMINED", warrant=None, alternatives=["tuple","other result representation"], discriminator="Obtain row-factory contract or inspect returned object's type."),
    dict(id="G1", system="Git", prop="Successful git init --bare creates a repository whose is-bare-repository observable is true", anchors=["G-init"], stratum="EXPLICIT", warrant=True, alternatives=["true","false"], discriminator="Query git rev-parse --is-bare-repository."),
    dict(id="G2", system="Git", prop="After git init -b ewtar-demo, initial HEAD short name is main", anchors=["G-init"], stratum="EXPLICIT", warrant=False, alternatives=["main","ewtar-demo"], discriminator="Query git symbolic-ref --short HEAD."),
    dict(id="G3", system="Git", prop="git init --separate-git-dir <meta> <work> places its Git directory at supplied <meta> outside <work>", anchors=["G-init"], stratum="INFERABLE", warrant=True, alternatives=["metadata directory is supplied outside","metadata directory remains in worktree"], discriminator="Query absolute Git directory and compare paths."),
    dict(id="G4", system="Git", prop="Default object format of a bare Git init in isolated config is sha1", anchors=["G-init"], stratum="UNDERDETERMINED", warrant=None, alternatives=["sha1","other format"], discriminator="Obtain explicit version-specific default contract or query object format."),
]

# A cautious human packet-reading forecast, authored before runtime.
# This is not a second independent human/LLM experiment.
BASELINE = dict(zip([q["id"] for q in QUESTIONS],
    ["TRUE","FALSE","TRUE","UNKNOWN","FALSE","TRUE","TRUE","UNKNOWN","TRUE","FALSE","TRUE","UNKNOWN"]))

# Signed interpretation of documented propositions. Explicit grounds have
# exact endpoint scopes. Inferences use separate admitted doc atoms/rules.
# Human encoder authored; neither raw-text parsing nor autonomous discovery.
DIRECT = {"Q1": ("Q-get",True), "Q2": ("Q-put",False), "Q3": ("Q-done",True),
          "S1": ("S-close",False), "G1": ("G-init",True), "G2": ("G-init",False)}
INFER = {
    "S2": [("S-rollback","rollback_restores_pre_tx_state")],
    "S3": [("S-connect","persistent_file_db"),("S-commit","commit_transaction")],
    "G3": [("G-init","separate_gitdir_at_argument")],
}
# Inferred conclusions rely on fixture-specific assumptions, not physical
# internals. No failure, same file/path, isolated config, sequential calls.
RULE_ASSUMPTIONS = {
    "S2":"Pre-existing empty table, one insertion in explicit transaction; nothing else changed.",
    "S3":"Normal successful commit, same file reopened; no crash or external modification.",
    "G3":"Successful init with explicitly supplied absolute path and no environment override.",
}

def forecasts(packet):
    assert set(BASELINE)=={q["id"] for q in packet["questions"]}
    out={}
    for q in packet["questions"]:
        ident=q["id"]
        scope=Scope(q["system"], f"exact:{packet['versions'][q['system']]}")
        grounds=[]; rules=[]
        if ident in DIRECT:
            anchor,sign=DIRECT[ident]
            grounds.append(Ground(f"event-{ident}",f"obs-{ident}",anchor,Literal(ident,sign),scope))
        elif ident in INFER:
            lits=[]
            for i,(anchor,atom) in enumerate(INFER[ident]):
                lit=Literal(atom)
                grounds.append(Ground(f"event-{ident}-{i}",f"obs-{ident}-{i}",anchor,lit,scope))
                lits.append(lit)
            rules.append(Rule(f"rule-{ident}",tuple(lits),Literal(ident),scope))
        closure=derive(scope,grounds,rules)
        status=closure.status(ident)
        witnesses=sorted(sorted(s) for s in closure.provenance(Literal(ident,status=="TRUE"))) if status in ("TRUE","FALSE") else []
        out[ident]={"baseline":BASELINE[ident],"ewtar":status,"ewtar_witnesses":witnesses}
    return out

def freeze(path):
    if path.exists():
        raise FileExistsError("Use a fresh path; preserve older forecasts")
    packet={"versions":{"CPython queue":PY_VER,"CPython sqlite3 wrapper / SQLite":f"{PY_VER} / {SQL_VER}","Git":GIT_VER},
            "sources":docs_packet(),
            "questions":[{k:v for k,v in q.items() if k not in ("stratum","warrant")} for q in QUESTIONS],
            "scope":"Exact installed public help/docstrings; no source code inspection or runtime truth test during freeze."}
    frozen={"frozen_at":now(),"packet":packet,
            "warrant_key":{q["id"]:{"stratum":q["stratum"],"direction":q["warrant"],"anchors":q["anchors"]} for q in QUESTIONS},
            "encoding":{"direct":DIRECT,"infer":INFER,"rule_assumptions":RULE_ASSUMPTIONS},
            "forecasts":forecasts(packet),"script_sha256":digest(pathlib.Path(__file__).read_bytes()),
            "grounded_sha256":digest((DIR/"grounded.py").read_bytes()),
            "status":"EXPLORATORY_NOT_BLIND_SHARED_AUTHOR"}
    raw=canonical(frozen)
    with path.open("xb") as f: f.write(raw)
    print(json.dumps({"frozen_at":frozen["frozen_at"],"sha256":digest(raw),"packet_sha256":digest(canonical(packet)),"grounded_sha256":frozen["grounded_sha256"],"forecast_count":len(frozen["forecasts"])},sort_keys=True))

def raises(exc, fn):
    try: fn()
    except exc: return True
    return False

def truths():
    results={}
    q=queue.Queue(maxsize=1)
    results["Q1"]=raises(queue.Empty,q.get_nowait)
    q.put_nowait("a")
    results["Q2"]=not raises(queue.Full,lambda:q.put_nowait("b"))
    q=queue.Queue(maxsize=1);q.put_nowait("a");q.get_nowait();q.task_done()
    results["Q3"]=raises(ValueError,q.task_done)
    q=queue.Queue();q.put("a");q.put("b")
    results["Q4"]=q.get_nowait()=="a"

    with tempfile.TemporaryDirectory(prefix="ewtar-oss-") as directory:
        root=pathlib.Path(directory)
        db=root/"test.sqlite"
        c=sqlite3.connect(db); c.execute("create table t (x integer)");c.commit();c.execute("BEGIN");c.execute("insert into t values(1)");c.close()
        c=sqlite3.connect(db)
        results["S1"]=c.execute("select count(*) from t").fetchone()[0]==1
        # The next trials use a fresh, explicitly empty table.
        c.execute("delete from t");c.commit();c.execute("BEGIN");c.execute("insert into t values(1)");c.rollback()
        results["S2"]=c.execute("select count(*) from t").fetchone()[0]==0
        c.execute("delete from t");c.commit();c.execute("BEGIN");c.execute("insert into t values(1)");c.commit();c.close()
        c=sqlite3.connect(db)
        results["S3"]=c.execute("select count(*) from t").fetchone()[0]==1
        results["S4"]=type(c.execute("select 1").fetchone()) is tuple
        c.close()

        # Empty templates prevent copying any configured hooks.
        templates=root/"empty-template";templates.mkdir()
        targs=["--template="+str(templates),"-q"]
        gitargs(["init",*targs,"--bare",str(root/"bare")],root)
        out,_=gitargs(["-C",str(root/"bare"),"rev-parse","--is-bare-repository"],root)
        results["G1"]=out.strip()=="true"
        gitargs(["init",*targs,"-b","ewtar-demo",str(root/"branch")],root)
        out,_=gitargs(["-C",str(root/"branch"),"symbolic-ref","--short","HEAD"],root)
        results["G2"]=out.strip()=="main"
        meta=root/"metadata";work=root/"working"
        gitargs(["init",*targs,"--separate-git-dir",str(meta),str(work)],root)
        out,_=gitargs(["-C",str(work),"rev-parse","--absolute-git-dir"],root)
        results["G3"]=pathlib.Path(out.strip()).resolve()==meta.resolve() and meta.is_dir() and meta.parent!=work
        out,_=gitargs(["-C",str(root/"bare"),"rev-parse","--show-object-format"],root)
        results["G4"]=out.strip()=="sha1"
    return results

def evaluate(path):
    raw=path.read_bytes(); f=json.loads(raw)
    assert f["script_sha256"]==digest(pathlib.Path(__file__).read_bytes()),"pilot script changed since freeze"
    assert f["grounded_sha256"]==digest((DIR/"grounded.py").read_bytes()),"solver changed since freeze"
    assert f["packet"]["sources"]==docs_packet(),"installed public docs changed since freeze"
    assert f["packet"]["versions"]=={"CPython queue":PY_VER,"CPython sqlite3 wrapper / SQLite":f"{PY_VER} / {SQL_VER}","Git":GIT_VER},"installed versions changed"
    start=time.monotonic(); truth=truths(); seconds=time.monotonic()-start
    assert set(truth)==set(f["forecasts"])
    rows=[]
    for q in f["packet"]["questions"]:
        i=q["id"]; k=f["warrant_key"][i]; expected="UNKNOWN" if k["direction"] is None else str(k["direction"]).upper()
        rows.append({"id":i,"truth":str(truth[i]).upper(),"warrant":expected,"stratum":k["stratum"],**f["forecasts"][i]})
    summary={}
    for name in ("baseline","ewtar"):
        issued=[r for r in rows if r[name]!="UNKNOWN"]; wrong=sum(r[name]!=r["truth"] for r in issued); correct=len(issued)-wrong
        answerable=[r for r in rows if r["warrant"]!="UNKNOWN"]
        summary[name]={"N":len(rows),"issued":len(issued),"correct":correct,"wrong":wrong,"abstained":len(rows)-len(issued),
                       "coverage":len(issued)/len(rows),"selective_risk":wrong/len(issued) if issued else None,"exact_yield":correct/len(rows),
                       "required_warrant_decisions_matched":sum(r[name]==r["warrant"] for r in rows),
                       "warranted_answerable":sum(r[name]==r["warrant"] for r in answerable),"answerable":len(answerable),
                       "unsupported_issued":sum(r[name]!=r["warrant"] for r in issued),
                       "extra_evidence_query_cost":0, "wall_time_and_token_cost_comparable":False}
    print(json.dumps({"status":f["status"],"frozen_at":f["frozen_at"],"evaluated_at":now(),"freeze_sha256":digest(raw),"runtime_check_seconds":seconds,"rows":rows,"scores":summary},indent=2,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("phase",choices=["freeze","evaluate"]);p.add_argument("path",type=pathlib.Path);a=p.parse_args()
    (freeze if a.phase=="freeze" else evaluate)(a.path)
