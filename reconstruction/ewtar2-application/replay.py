#!/usr/bin/env python3
"""Offline replay of a reviewed public-document overlay; no source fetching."""
from __future__ import annotations
import argparse, collections, hashlib, itertools, json, sys
from pathlib import Path
from dataclasses import asdict
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/"methodology/ewtar2"))
sys.path.insert(0,str(HERE))
from core import Context, World, Query, Event, RootWithdrawal, Kernel
from root_sensitivity import root_sensitivity
import temporal
import planner
from grounded import Scope, Ground, Literal, Rule, derive
from provenance_guard import verify as verify_provenance

def read(p): return json.loads(p.read_text(encoding="utf-8"))
def count(seq):return dict(sorted(collections.Counter(seq).items()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit(root,packet):
    # This entry point replays the exact historical overlay, not arbitrary packets.
    verify_provenance(root, supplied_packet=packet)
    s=read(root/"evidence/source-index.json")["sources"]
    o=read(root/"evidence/observations.json")["observations"]
    c=read(root/"reconstruction/CLAIMS.json")["claims"]
    w=read(root/"reconstruction/falsification/unknowns_workbook.json")
    interfaces=read(root/"reconstruction/system/interface_matrix.json")["interfaces"]
    bys={x["id"]:x for x in s}
    assert len(bys)==129 and len(o)==112 and len(c)==24 and len(interfaces)==36
    hc=[x for x in s if x.get("historical_relation")=="PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION"]
    # Assess candidate immutable locators without inventing timestamps, review or validity.
    day_start,day_end=temporal.utc_day("2026-08-23")
    _,audit_end=temporal.utc_day("2026-12-27")
    time_rows=[]
    for src in hc:
        scope=temporal.Scope("public-document",src["id"],"declared-public-civilian","historical-applicability","document-contract")
        e=temporal.Evidence(src["url"],"registry-locator:"+src["id"],src.get("locator") or src["url"],scope)
        q=temporal.Query(scope,public_cutoff=day_end,knowledge_at=audit_end,interval_start=day_start,interval_end=day_end,mode=temporal.Mode.RETROSPECTIVE)
        x=temporal.assess(e,q)
        time_rows.append(dict(id=src["id"],eligible=x.eligible,reason=x.reason))
    assert len(hc)==35 and not any(x["eligible"] for x in time_rows)
    cases=[]
    for case in w["claim_cases"]+w["unknown_cases"]:
        cid=case["id"]
        # Explicit open catalogue. A/B are explanatory possibilities, not assertions about one deployment.
        # Hybrid is a possibly differing profile/time combination, not a simultaneous compatibility claim.
        ctx=Context("civilian public study:"+cid,"historical cutoff 2026-08-23")
        worlds=[World("A",{},{"A_uniquely_established":True}),World("B",{},{"A_uniquely_established":False}),World("A-and-B-or-different-profiles",{},{"A_uniquely_established":False})]
        k=Kernel(worlds,[],ctx,closed_set=False)
        a=k.assess([],"A_uniquely_established")
        assert a.answer=="UNKNOWN" and "__other__" in a.survivors
        cases.append(dict(id=cid,canonical_status=case["canonical_status"],statement=case["original_statement"],registered_alternatives=[x["id"] for x in case["alternatives"]],live_alternative_classes=list(a.survivors),historical_scope_unique_model=a.answer,eligible_historical_mechanism_events=0,next_public_discriminator=case["discriminator"] if cid not in ("U-12","X13") else "No active search for private organizational map or audit completeness; out of scope",canonical_status_effect="NONE_AUTOMATIC"))
    assert len(cases)==37
    obs_source={x["id"]:x for x in packet["source_reads"]}
    observed=[]
    for row in packet["documentary_observations"]:
        sr=obs_source[row["source"]]
        assert sr["status"]==200 and sr["root"]=="ROOT-PALANTIR" and row["marker_present_at_read"]
        # Finite binary proposition is about the content read at this exact timestamp,
        # not actual software truth. Signed closure supplies an independent replay path.
        ctx=Context("current document observation:"+row["id"],sr["retrieved_at"])
        qry=Query("read",("yes","no","unavailable"),1,("unavailable",))
        k=Kernel([World("YES",{"read":["yes"]},{"doc_statement":True}),World("NO",{"read":["no"]},{"doc_statement":False})],[qry],ctx,closed_set=True)
        ev=Event("read-"+row["id"],row["id"],sr["root"],"read","yes" if row["doc_answer"] else "no",ctx,True)
        a=k.assess([ev],"doc_statement")
        expected="TRUE" if row["doc_answer"] else "FALSE"
        assert a.answer==expected and a.conditional
        sensitivity=root_sensitivity(k,[ev],"doc_statement")
        assert sensitivity.minimum_cut==1
        duplicate=Event("mirror-"+row["id"],"mirror-"+row["id"],sr["root"],"read",ev.outcome,ctx,True)
        assert k.assess([ev,duplicate],"doc_statement").answer==expected
        assert k.assess([ev,duplicate,RootWithdrawal("revoke-"+row["id"],sr["root"],ctx,True)],"doc_statement").answer=="UNKNOWN"
        # Current-document language cannot prove actual behavior: no transfer rule.
        open_kernel=Kernel([World("EXISTS",{"read":["yes","no"]},{"actual_claim":True}),World("NOT_ESTABLISHED",{"read":["yes","no"]},{"actual_claim":False})],[qry],ctx)
        assert open_kernel.assess([ev],"actual_claim").answer=="UNKNOWN"
        sc=Scope(ctx.scope,ctx.time)
        g=Ground("g-"+row["id"],row["id"],sr["root"],Literal("doc_statement",row["doc_answer"]),sc,True)
        closure=derive(sc,[g],[])
        assert closure.status("doc_statement")==expected
        assert closure.status("actual_claim")=="UNKNOWN"
        observed.append(dict(id=row["id"],source=row["source"],doc_statement=a.answer,actual_mechanism="UNKNOWN",historical_deployment="UNKNOWN",root_cut=sensitivity.minimum_cut,root_clone_invariant=True,root_revocation_restores_unknown=True,canonical_status_effect="NONE_AUTOMATIC"))
    # Retrospective acquisition-planning exercise: 6 binary DOCUMENT CONTENT axes
    # (not physical features); one primary page may answer two questions at same read cost.
    ids=[x["id"] for x in packet["documentary_observations"][:6]]
    rows={x["id"]:x for x in packet["documentary_observations"]}
    groups={}
    for id in ids:groups.setdefault(rows[id]["source"],[]).append(id)
    bits=list(itertools.product((0,1),repeat=len(ids)))
    worlds=["".join(map(str,b)) for b in bits]
    def matrix(allow_unavailable):
        return {source:{v:{''.join(v[ids.index(id)] for id in parts)} | ({"unavailable"} if allow_unavailable else set()) for v in worlds} for source,parts in groups.items()}
    cost={s:1 for s in groups}
    p=planner.Problem.from_matrix(matrix(False),cost)
    p2=planner.Problem.from_matrix(matrix(True),cost)
    a=planner.plan(p,3); b=planner.plan(p2,3)
    realized="".join("1" if rows[id]["doc_answer"] else "0" for id in ids)
    node=a.root; path=[]
    while node.query_id is not None:
        q=node.query_id
        y="".join(realized[ids.index(id)] for id in groups[q])
        path.append({"source":q,"decoded_axes":groups[q]})
        node=dict(node.branches)[y]
    assert realized in node.worlds
    result=dict(scope="PUBLIC_DOCUMENTS_EXPLORATORY_NOT_BLIND; no vendor runtime or hidden topology",
     baseline_input_sha256={f:sha(root/f) for f in ["evidence/source-index.json","evidence/observations.json","reconstruction/CLAIMS.json","reconstruction/falsification/unknowns_workbook.json","reconstruction/system/interface_matrix.json"]},
     source_inventory=dict(total=len(s),roots=count(x["independence_root_id"] for x in s),source_status=count(x["status"] for x in s),access_depth=count(x["access_depth"] for x in s),date_publication_present=sum(x.get("date_publication") is not None for x in s),historical_pins=len(hc),unpinned=len(s)-len(hc),valid_bounds_both=sum(bool(x.get("valid_from") and x.get("valid_to")) for x in s),historical_admission=time_rows,observations_total=len(o),observation_root_counts=count(bys[x["source_id"]]["independence_root_id"] for x in o),observation_review_counts=count(x["status"] for x in o)),
     interface_inventory=dict(total=len(interfaces),kinds=count(x["type"] for x in interfaces),documented_only_reviewed_evidence=sum(x["type"]=="DOCUMENTED_CONTRACT" and bool(x["evidence"]) and all(e.get("review_state")=="PUBLISHED_CONTRACT_OBSERVED" for e in x["evidence"]) for x in interfaces),documented_only_proposed_evidence=sum(x["type"]=="DOCUMENTED_CONTRACT" and bool(x["evidence"]) and all(e.get("review_state")=="PROPOSED_SOURCE_OBSERVATION" for e in x["evidence"]) for x in interfaces),documented_mixed_evidence=sum(x["type"]=="DOCUMENTED_CONTRACT" and len({e.get("review_state") for e in x["evidence"]})>1 for x in interfaces),canonical_status_changes=0),
     case_replay=cases,public_document_replay=observed,
     acquisition_replay=dict(label="retrospective modeled document search, not measured source search efficiency",questions=ids,pages=groups,worlds=len(worlds),budget=3,conditional_readable=dict(first=a.root.query_id,worst_residual=a.root.worst_residual,worst_cost=a.root.worst_cost,actual_read_labels_path=path,actual_survivors=len(node.worlds),optimal=a.optimal),unavailable_possible=dict(first=b.root.query_id,worst_residual=b.root.worst_residual,worst_cost=b.root.worst_cost,optimal=b.optimal)))
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    packet=read(HERE/"packet.json")
    r=audit(ROOT,packet)
    v=json.dumps(r,ensure_ascii=False,indent=2,sort_keys=True)+"\n"
    # Never overwrite the frozen historical results; both invocations check them.
    if (HERE/"results.json").read_text(encoding="utf-8")!=v:raise SystemExit("replay drift")
    print(json.dumps({"status":"PASS","sources":r["source_inventory"]["total"],"cases":len(r["case_replay"]),"documentary_observations":len(r["public_document_replay"]),"claim_promotions":0,"provenance_binding":verify_provenance(ROOT, supplied_packet=packet),"acquisition":r["acquisition_replay"]},ensure_ascii=False))
if __name__=="__main__":main()
