#!/usr/bin/env python3
"""Prospectively fixed finite-world benchmark. No external network or packages."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import sys
# Replay mode must not leave Python bytecode artifacts in a clean checkout.
sys.dont_write_bytecode = True
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
from typing import Dict, Tuple

HERE = Path(__file__).resolve().parent


def binary_query(yes, worlds, cost):
    return {"cost": cost, "supports": {
        w: ["yes"] if w in yes else ["no"] for w in worlds}}


def fixtures():
    ws = list("12345678")
    cat = {"id": "catalogue-eight", "objective":"worlds", "budget":20,
           "targets": {w:w for w in ws},
           "queries": {name: binary_query(set(positive),ws,cost)
                       for name,positive,cost in
                       [("A","1235",10),("B","1234",12),("C","14",8),("D","56",8)]}}
    pairs = list(itertools.product((0,1), repeat=2))
    names = [str(x)+str(y) for x,y in pairs]
    xor = {"id": "document-history-xor", "objective": "target_pairs", "budget":2,
           "targets": {str(x)+str(y): str(x^y) for x,y in pairs},
           "queries": {"retention": binary_query({"10","11"}, names,1),
                       "version": binary_query({"01","11"},names,1)}}
    queue = {"id":"queue-with-incomplete-result","objective":"target_pairs","budget":2,
             "targets":{str(x)+str(y):str(x) for x,y in pairs},
             "queries":{
               "receipt": binary_query({"01","10"},names,1),
               "restore":{"cost":1,"supports":{w:["unavailable", "yes" if w[0]=="1" else "no"] for w in names}},
               "format":binary_query({"01","11"},names,1),
               }}
    opaque = {"id":"workflow-observational-equivalence","objective":"target_pairs","budget":2,
              "targets":{str(x)+str(y):str(x) for x,y in pairs},
              "queries":{
                "visible":binary_query({"01","11"},names,1),
                "unavailable":{"cost":1,"supports":{w:["unavailable"] for w in names}},
              }}
    return [cat,xor,queue,opaque]


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",",":")).encode("utf-8")


class Matrix:
    def __init__(self, case):
        self.case = case
        self.targets = case["targets"]
        self.queries = case["queries"]
        self.worlds = tuple(sorted(self.targets))
        self.query_ids = tuple(sorted(self.queries))
        self.budget = case["budget"]
        assert self.worlds and self.query_ids and self.budget > 0
        for q,p in self.queries.items():
            assert type(p["cost"]) is int and p["cost"] > 0
            assert set(p["supports"]) == set(self.worlds)
            assert all(v and len(v)==len(set(v)) for v in p["supports"].values())
        self.objective = case["objective"]

    def cost(self,q):
        return self.queries[q]["cost"]

    def ambiguity(self, ws):
        if self.objective=="worlds":
            return max(0,len(ws)-1)
        return sum(self.targets[x]!=self.targets[y] for x,y in itertools.combinations(ws,2))

    def outcomes(self, ws, q):
        return tuple(sorted({o for w in ws for o in self.queries[q]["supports"][w]}))

    def intersect(self, ws, q, obs):
        return tuple(w for w in ws if obs in self.queries[q]["supports"][w])

    def issue(self, ws):
        labels={self.targets[w] for w in ws}
        return next(iter(labels)) if len(labels)==1 else None

    def available(self, qs, budget):
        return [q for q in qs if self.cost(q)<=budget]

    def greedy(self,ws,qs,budget):
        current = self.ambiguity(ws)
        choices=[]
        for q in self.available(qs,budget):
            residual=max(self.ambiguity(self.intersect(ws,q,o)) for o in self.outcomes(ws,q))
            gain=current-residual
            choices.append((Fraction(gain,self.cost(q)),q))
        if not choices: return None
        gain,q=min(choices,key=lambda p:(-p[0],p[1]))
        return q if gain>0 else None

    @lru_cache(maxsize=None)
    def fixed_residual(self,ws,qs):
        # Exhaustive nonadaptive subset, independent of adaptive recurrence.
        if not qs: return self.ambiguity(ws)
        return max(self.fixed_residual(self.intersect(ws,qs[0],o),qs[1:])
                   for o in self.outcomes(ws,qs[0]))

    def static_best(self):
        subsets=[]
        for n in range(len(self.query_ids)+1):
            for qs in itertools.combinations(self.query_ids,n):
                cost=sum(map(self.cost,qs))
                if cost<=self.budget:
                    subsets.append((self.fixed_residual(self.worlds,qs),cost,qs))
        return min(subsets)[2]

    @lru_cache(maxsize=None)
    def exact(self,ws,qs,budget):
        # Objective first, stop at equal objective (no guaranteed benefit).
        best=(self.ambiguity(ws), None)
        for q in self.available(qs,budget):
            rest=tuple(x for x in qs if x!=q)
            worst=max(self.exact(self.intersect(ws,q,o),rest,budget-self.cost(q))[0]
                      for o in self.outcomes(ws,q))
            if worst < best[0]:
                best=(worst,q)
        return best

    @lru_cache(maxsize=None)
    def threshold(self,ws,qs,budget,v):
        # Independent exact lexicographic cost oracle for a global residual bound.
        if self.ambiguity(ws)<=v:
            return (0,None)
        best=None
        for q in self.available(qs,budget):
            rest=tuple(x for x in qs if x!=q)
            costs=[]
            for o in self.outcomes(ws,q):
                child=self.threshold(self.intersect(ws,q,o),rest,budget-self.cost(q),v)
                if child is None: break
                costs.append(child[0])
            else:
                candidate=(self.cost(q)+max(costs),q)
                if best is None or candidate<best:
                    best=candidate
        return best

    def evaluate(self,policy,planner_adapter=None):
        rows=[]; comparisons=[]
        start=self.worlds
        initial_qs=self.static_best() if policy=="static_exact_intersection" else self.query_ids
        v=self.exact(start,self.query_ids,self.budget)[0]
        oraclecost=self.threshold(start,self.query_ids,self.budget,v)[0]
        planroot=planner_adapter(self) if policy=="release_planner" else None
        offset=1 if self.objective=="worlds" else 0
        if planroot is not None:
            assert planroot.worst_residual-offset==v and planroot.worst_cost==oraclecost

        def visit(truth, ws, qs, budget, transcript, node=None):
            if policy=="release_planner":
                q=node.query_id
                childmap=dict(node.branches)
                expected=self.threshold(ws,qs,budget,v)
                possible_outcomes=() if q is None else self.outcomes(ws,q)
                reported=node.worst_residual-offset
                expected_residual=self.ambiguity(ws) if q is None else max(c.worst_residual-offset for c in childmap.values())
                expected_node_cost=0 if q is None else self.cost(q)+max(c.worst_cost for c in childmap.values())
                matches=(expected is not None and node.worst_cost==expected[0]
                    and tuple(node.worlds)==ws and tuple(sorted(childmap))==possible_outcomes
                    and reported==expected_residual and node.worst_cost==expected_node_cost
                    and reported<=v and (q is None or q in self.available(qs,budget)))
                assert matches, (ws,qs,budget,q,reported,v,node.worst_cost,expected)
                comparisons.append({"worlds":list(ws),"remaining_queries":list(qs),"budget":budget,
                    "global_residual_bound":v,"oracle_action":expected[1],"release_action":q,
                    "oracle_minimum_cost":expected[0],"release_cost":node.worst_cost,
                    "release_residual":reported,"matches":matches})
            elif self.issue(ws) is not None:
                q=None
            elif policy in ("fixed_order","static_exact_intersection"):
                candidates=self.available(qs,budget)
                q=candidates[0] if candidates else None
            elif policy=="greedy_one_step":
                q=self.greedy(ws,qs,budget)
            elif policy=="exact_adaptive_minimax":
                q=self.threshold(ws,qs,budget,v)[1]
            else:
                raise ValueError(policy)
            if q is None:
                issued=self.issue(ws)
                rows.append({"truth_world":truth,"truth_target":self.targets[truth],
                    "observations":list(transcript),"survivors":list(ws),"issued":issued,
                    "warranted":issued is not None and all(self.targets[w]==issued for w in ws),
                    "correct":None if issued is None else issued==self.targets[truth],
                    "cost":self.budget-budget,"ambiguity":self.ambiguity(ws)})
                return
            rest=tuple(x for x in qs if x!=q)
            for o in sorted(self.queries[q]["supports"][truth]):
                nxt=self.intersect(ws,q,o)
                assert truth in nxt, ("lost truth on a compatible observation",truth,q,o)
                visit(truth,nxt,rest,budget-self.cost(q),transcript+((q,o),),childmap[o] if node is not None else None)

        for w in start:visit(w,start,initial_qs,self.budget,(),planroot)
        n=len(rows)
        issued=sum(r["issued"] is not None for r in rows)
        wrong=sum(r["correct"] is False for r in rows)
        warranted=sum(r["warranted"] for r in rows)
        assert all(r["cost"]<=self.budget for r in rows)
        by_world={w:[r for r in rows if r["truth_world"]==w] for w in start}
        guaranteed=sum(all(r["issued"] is not None for r in rr) for rr in by_world.values())
        worst_wrong_worlds=sum(any(r["correct"] is False for r in rr) for rr in by_world.values())
        return {"summary":{
            "leaves":n,"truth_worlds":len(start),"issued":issued,"warranted":warranted,
            "wrong":wrong,"correct":issued-wrong,"coverage_branch_enumeration":issued/n,
            "conditional_wrong_rate":wrong/issued if issued else None,
            "guaranteed_issue_worlds":guaranteed,"world_level_guaranteed_issue_rate":guaranteed/len(start),
            "worst_wrong_worlds":worst_wrong_worlds,
            "max_cost":max(r["cost"] for r in rows),
            "max_surviving_worlds":max(len(r["survivors"]) for r in rows),
            "max_ambiguity":max(r["ambiguity"] for r in rows),
            "static_subset":list(initial_qs) if policy=="static_exact_intersection" else None,
            "planner_comparison_states":len(comparisons),
            "planner_unique_comparison_states":len({canonical(c) for c in comparisons}),
            "planner_mismatch_states":sum(not r["matches"] for r in comparisons),
        },"rows":rows,"planner_comparisons":comparisons}


def stress_fixture():
    return {"id":"scoped-unavailability","objective":"target_pairs","budget":1,
            "targets":{"durable":"1","volatile":"0"},
            "queries":{"discriminator":{"cost":1,"supports":{
                "durable":["yes","unavailable"],"volatile":["no","unavailable"]}}}}


def run(planner_adapter=None, *, check=False):
    base_cases=fixtures()
    manifest={"fixture_schema":1,"cases":base_cases,
              "protocol_sha256":hashlib.sha256((HERE/"preregistration.md").read_bytes()).hexdigest()}
    sha=hashlib.sha256(canonical(manifest)).hexdigest()
    frozen={"manifest":manifest,"sha256":sha}
    if json.loads((HERE/"benchmark_freeze.json").read_text(encoding="utf-8"))!=frozen:
        raise RuntimeError("Original frozen experiment changed.")
    stress=stress_fixture()
    rev={"fixture_schema":2,"original_freeze_sha256":sha,"post_pilot_case":stress,
        "revision_protocol_sha256":hashlib.sha256((HERE/"benchmark_revision.md").read_bytes()).hexdigest()}
    revsha=hashlib.sha256(canonical(rev)).hexdigest()
    revfrozen={"manifest":rev,"sha256":revsha}
    revpath=HERE/"benchmark_v2_freeze.json"
    if not revpath.exists():
        if check: raise RuntimeError("Missing revision freeze in check mode")
        revpath.write_text(json.dumps(revfrozen,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    elif json.loads(revpath.read_text(encoding="utf-8"))!=revfrozen:
        raise RuntimeError("Revision frozen experiment changed.")
    result={"scope":"FINITE_SYNTHETIC_ENUMERATION_NOT_BLIND_OSS",
            "benchmark_revision":2,
            "freeze_sha256":sha,"revision_freeze_sha256":revsha,
            "planner_execution":"EXECUTED_FULL_POLICY" if planner_adapter else "NOT_RUN",
            "cases":[]}
    policies=["fixed_order","greedy_one_step","static_exact_intersection","exact_adaptive_minimax"]
    if planner_adapter: policies.append("release_planner")
    for case in base_cases+[stress]:
        m=Matrix(case)
        row={"id":case["id"],"budget":case["budget"],"objective":case["objective"],
             "stratum":"POST_PILOT_TARGETED_STRESS" if case is stress else "ORIGINAL_FROZEN_PILOT",
             "policies":{policy:m.evaluate(policy,planner_adapter) for policy in policies}}
        v=m.exact(m.worlds,m.query_ids,m.budget)[0]
        oc=m.threshold(m.worlds,m.query_ids,m.budget,v)[0]
        oracle=row["policies"]["exact_adaptive_minimax"]["summary"]
        assert oracle["max_ambiguity"]==v and oracle["max_cost"]==oc
        if planner_adapter:
            rp=row["policies"]["release_planner"]["summary"]
            assert rp["planner_mismatch_states"]==0 and rp["max_ambiguity"]==v and rp["max_cost"]==oc
        result["cases"].append(row)
    byid={r["id"]:r["policies"] for r in result["cases"]}
    # Pre-registered counterexamples and epistemic guard.
    assert byid["catalogue-eight"]["greedy_one_step"]["summary"]["max_surviving_worlds"]==3
    assert byid["catalogue-eight"]["exact_adaptive_minimax"]["summary"]["max_surviving_worlds"]==2
    assert byid["workflow-observational-equivalence"]["exact_adaptive_minimax"]["summary"]["issued"]==0
    unavailable=[r for r in byid["scoped-unavailability"]["fixed_order"]["rows"]
                 if ["discriminator","unavailable"] in [list(x) for x in r["observations"]]]
    assert len(unavailable)==2 and all(r["issued"] is None for r in unavailable)
    return result


def release_adapter(m):
    from planner import Problem, plan
    matrix={q:{w:m.queries[q]["supports"][w] for w in m.worlds} for q in m.query_ids}
    costs={q:m.cost(q) for q in m.query_ids}
    targets=None if m.objective=="worlds" else m.targets
    problem=Problem.from_matrix(matrix,costs,targets)
    p=plan(problem,m.budget)
    assert p.optimal, "Unexpected fallback on a finite small benchmark"
    return p.root


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=HERE/"benchmark_results.json")
    parser.add_argument("--oracle-only",action="store_true",help="Run independent oracle without importing release planner")
    parser.add_argument("--check",action="store_true",help="Replay in memory and verify stored results without writes")
    args=parser.parse_args()
    result=run(None if args.oracle_only else release_adapter,check=args.check)
    if args.check:
        # JSON normalizes tuple observation pairs into arrays.
        if json.loads(args.output.read_text(encoding="utf-8"))!=json.loads(canonical(result)):
            raise SystemExit("Stored benchmark results differ from exact replay")
        print("PASS: frozen benchmark replay matches stored results (no writes)")
    else:
        args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        print(json.dumps({row["id"]:{k:v["summary"] for k,v in row["policies"].items()} for row in result["cases"]},indent=2))


if __name__=="__main__":
    main()
