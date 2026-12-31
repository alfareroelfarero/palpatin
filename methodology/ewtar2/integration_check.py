#!/usr/bin/env python3
"""Exercise EWTAR 2.0's packet CLI with finite civilian synthetic cases.

Architecture / integration contract:

* A human/curator verifies artifact access, provenance, scope, revision and
  temporal validity. Admission in the input ledger is an assertion by that
  caller, not an automatic determination by this module.
* A predeclared candidate-world catalogue models possible observable
  outcomes and target predicates. Open catalogues keep an unconstrained
  OTHER. Closed catalogues are an explicit finite-model assumption.
* The core assesses the append-only ledger, delegates exact survey planning
  to the planner, and returns a conditional assessment plus a proposed
  acquisition policy. The caller collects declared results, charges costs,
  records observations, and re-evaluates; the kernel acquires nothing.
  To realize a returned global plan's bounds, use its stored outcome branches
  for subsequent queries, check the fresh assessment against that node, and
  respect STOP. A new requested selection is a fresh optimization, not a
  continuation; the initial bounds no longer apply.
* Grounded signed closure is an independent rule engine over admitted
  literals, not a way to promote the core's derived claims to evidence.
* The benchmark measures registered policies on frozen synthetic matrices.
  This smoke test is a separate end-to-end entry-point check, not an
  independent blind OSS benchmark, calibration, or vendor implementation.

Run: python -B integration_check.py (stdlib only; no network).
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = {"scope": "synthetic/catalogue-eight/v1", "time": "frozen-v1"}
NAMES = tuple("12345678")
# Independently specified truth and observable matrix, not planner outputs.
POSITIVE = {"A": frozenset("1235"), "B": frozenset("1234"),
            "C": frozenset("14"), "D": frozenset("56")}
COST = {"A": 10, "B": 12, "C": 8, "D": 8}
TRUE_TARGET = frozenset("1456")
TARGET = "synthetic_property"


def outcome(world, query):
    return "yes" if world in POSITIVE[query] else "no"


def packet(*, closed=True, unknown_target=False):
    return {
        "context": dict(SCOPE),
        "closed_set": closed,
        "worlds": [
            {
                "name": w,
                "outcomes": {q: [outcome(w, q)] for q in POSITIVE},
                "properties": {TARGET: None if unknown_target else w in TRUE_TARGET},
            }
            for w in NAMES
        ],
        "queries": [
            {"name": q, "outcomes": ["yes", "no"], "cost": COST[q]}
            for q in POSITIVE
        ],
        "events": [],
        "target": TARGET,
        "budget": 20,
        "strategy": "exact",
    }


def observe(p, query, result, *, root=None):
    """Caller ledger event; the source/root strings are synthetic declarations."""
    i = len(p["events"])
    p["events"].append({
        "event_id": f"e{i}", "observation_id": f"o{i}",
        "root": root or f"synthetic-root-{i}", "query": query,
        "outcome": result, "context": dict(p["context"]),
        "admitted": True,
    })


def cli(p):
    run = subprocess.run(
        [sys.executable, "-B", str(HERE / "core.py"), "-"],
        input=json.dumps(p), text=True, capture_output=True, check=True,
        timeout=20,
    )
    return json.loads(run.stdout)


def direct_survivors(events):
    # Independent reference, defined only for the compatible readable
    # positive/negative outcomes in the eight-world catalogue.
    return tuple(
        w for w in NAMES
        if all(outcome(w, e["query"]) == e["outcome"] for e in events)
    )


def conditional_oracle(survivors, unknown_target):
    if unknown_target:
        return "UNKNOWN"
    values = {w in TRUE_TARGET for w in survivors}
    return ("TRUE" if values == {True} else "FALSE" if values == {False}
            else "UNKNOWN")


def walk_all_worlds(*, unknown_target, strategy):
    """Replay the executable policy for all possible truth worlds."""
    reports = []
    calls = 0
    for truth in NAMES:
        p = packet(unknown_target=unknown_target)
        p["strategy"] = strategy
        transcript = []
        while True:
            out = cli(p)
            calls += 1
            r = out["assessment"]
            expected = direct_survivors(p["events"])
            assert tuple(r["survivors"]) == expected, (truth, r, expected)
            assert truth in r["survivors"]
            assert r["answer"] == conditional_oracle(expected, unknown_target)
            assert r["conditional"] and r["closed_set"]
            s = out["selection"]
            if not s or s["query"] is None:
                break
            q = s["query"]
            assert q not in [x["query"] for x in transcript]
            assert s["cost"] == COST[q] <= p["budget"]
            if strategy == "exact":
                assert s["objective"] == "surviving_world_count"
                assert s["optimal"] is True and s["status"] == "EXACT_MINIMAX"
                if not transcript:
                    assert q == "B" and s["worst_residual"] == 2
                    assert s["worst_cost"] == 20
            result = outcome(truth, q)
            observe(p, q, result)
            p["budget"] -= COST[q]
            transcript.append({"query": q, "outcome": result})
        reports.append({
            "truth_world": truth, "trace": transcript,
            "survivors": r["survivors"], "answer": r["answer"],
            "cost": 20 - p["budget"],
        })
    return {
        "strategy": strategy,
        "predicate": "opaque" if unknown_target else "declared_boolean",
        "world_branches": len(reports),
        "packet_assessments": calls,
        "worst_remaining_worlds": max(len(r["survivors"]) for r in reports),
        "worst_cost": max(r["cost"] for r in reports),
        "issued": sum(r["answer"] != "UNKNOWN" for r in reports),
        "rows": reports,
    }


def safety_checks():
    # The same two observations from a declared closed truth world resolve
    # the Boolean predicate, but an open catalogue must retain OTHER.
    p = packet(closed=False)
    observe(p, "B", "yes")
    observe(p, "C", "yes")
    r = cli(p)["assessment"]
    assert r["answer"] == "UNKNOWN" and r["reason"] == "OPEN_ALTERNATIVE"
    assert "__other__" in r["survivors"]
    assert set(r["survivors"]) == {"1", "4", "__other__"}

    # Conflicting same-query reports are quarantined. Never confirm or plan
    # as if one report had won; the source count isn't a confidence vote.
    p = packet()
    observe(p, "B", "yes")
    observe(p, "B", "no")
    out = cli(p)
    r = out["assessment"]
    assert r["answer"] == "UNKNOWN" and r["reason"] == "CONTESTED"
    assert r["conflicts"] == ["B"] and out["selection"]["query"] is None

    # An out-of-scope or unadmitted event cannot eliminate a world.
    p = packet()
    observe(p, "B", "yes")
    p["events"][-1]["context"]["time"] = "different-revision"
    observe(p, "C", "yes")
    p["events"][-1]["admitted"] = False
    r = cli(p)["assessment"]
    assert r["answer"] == "UNKNOWN" and tuple(r["survivors"]) == NAMES
    assert len(r["ignored"]) == 2

    # If nonresponse is an explicit possibility for a query, it does not
    # count as information; the minimax guarantee must include that branch.
    p = packet()
    p["worlds"] = p["worlds"][:2]
    p["worlds"][0]["properties"][TARGET] = True
    p["worlds"][1]["properties"][TARGET] = False
    p["queries"] = [
        {"name": "restore", "outcomes": ["yes", "no", "unavailable"],
         "unavailable_outcomes": ["unavailable"], "cost": 1}
    ]
    p["worlds"][0]["outcomes"] = {"restore": ["yes"]}
    p["worlds"][1]["outcomes"] = {"restore": ["no"]}
    p["budget"] = 1
    out = cli(p)
    assert out["selection"]["query"] is None
    assert out["selection"]["all_remaining_queries_allow_nonresponse"]
    assert out["selection"]["worst_residual"] == 2
    for value in ("unavailable", None):
        trial = copy.deepcopy(p)
        observe(trial, "restore", value)
        trial["budget"] = 0
        out = cli(trial)
        assert tuple(out["assessment"]["survivors"]) == ("1", "2")
        assert out["assessment"]["answer"] == "UNKNOWN"
        assert out["assessment"]["ignored"] and not out["assessment"]["groups"]
        assert out["selection"]["query"] is None

    return [
        "open OTHER retained",
        "conflict quarantined",
        "scope and admission gate",
        "declared unavailable and opaque nonresponse do not prune",
    ]


def policy_contract_checks():
    """Regression counterexamples for the replan versus fixed-policy contract.

    These synthetic fixtures and call counts are separate from the frozen
    benchmark and historic 24 branch runs.
    """
    def case(rows):
        return {
            "schema_version": "EWTAR-PACKET/1",
            "context": {"scope": "synthetic/policy-contract", "time": "v1"},
            "closed_set": True,
            "worlds": [{"name": w, "outcomes": {"a": [x], "b": [y]},
                        "properties": {"p": prop}} for w, x, y, prop in rows],
            "queries": [{"name": q, "outcomes": ["0", "1"], "cost": 1}
                        for q in ("a", "b")],
            "target": "p", "strategy": "exact", "budget": 2, "events": [],
        }

    # Property resolved midway through a plan. The default target gate may STOP
    # at a fresh invocation, but the original fixed world-count tree continues.
    p = case([(x+y, x, y, x == "1") for x in "01" for y in "01"])
    first = cli(p)["selection"]
    assert (first["query"], first["worst_residual"], first["worst_cost"]) == ("a", 1, 2)
    assert first["optimal"] is True and first["goal"] == "target_gated_world_count"
    assert first["bounds_scope"] == "RETURNED_POLICY_ONLY"
    assert first["replan_inherits_bounds"] is False
    next_node = dict(first["policy"]["branches"])["0"]
    assert next_node["query_id"] == "b"

    observe(p, "a", "0")
    p["budget"] -= 1
    gated = cli(p)
    assert gated["assessment"]["answer"] == "FALSE"
    assert gated["assessment"]["survivors"] == next_node["worlds"] == ["00", "01"]
    assert gated["selection"]["query"] is None
    assert gated["selection"]["bounds_scope"] == "CURRENT_STATE_NOT_PLANNED"
    assert gated["selection"]["optimal"] is None
    assert gated["selection"]["worst_residual"] == 2

    # An explicit survey may select a new world-count policy despite a known
    # property. Its result remains a separately conditional assessment.
    survey_packet = {**p, "exact_goal": "survey_world_count"}
    survey = cli(survey_packet)
    assert survey["assessment"] == gated["assessment"]
    assert survey["selection"]["goal"] == "survey_world_count"
    assert survey["selection"]["bounds_scope"] == "RETURNED_POLICY_ONLY"
    assert survey["selection"]["query"] == "b"
    assert survey["selection"]["optimal"] is True
    assert survey["selection"]["replan_inherits_bounds"] is False

    # Follow the original fixed tree (not the freshly gated selection).
    leaf = dict(next_node["branches"])["1"]
    observe(p, next_node["query_id"], "1")
    p["budget"] -= 1
    result = cli(p)
    assert leaf["query_id"] is None
    assert result["assessment"]["survivors"] == leaf["worlds"] == ["01"]
    assert len(leaf["worlds"]) <= first["worst_residual"]
    assert 2 - p["budget"] <= first["worst_cost"]

    # A branch already below the original global threshold must STOP in that
    # fixed plan. Replanning can reduce its residual further but raises cost.
    p = case([(w, x, y, None) for w, x, y in (
        ("A", "0", "0"), ("B", "0", "0"), ("C", "0", "0"),
        ("D", "1", "0"), ("E", "1", "1"))])
    first = cli(p)["selection"]
    assert (first["query"], first["worst_residual"], first["worst_cost"]) == ("a", 3, 1)
    assert first["optimal"] is True
    assert first["bounds_scope"] == "RETURNED_POLICY_ONLY"
    assert first["replan_inherits_bounds"] is False
    leaf = dict(first["policy"]["branches"])["1"]
    assert leaf["query_id"] is None and leaf["worlds"] == ["D", "E"]

    observe(p, "a", "1")
    p["budget"] -= 1
    current = cli(p)
    assert current["assessment"]["answer"] == "UNKNOWN"
    assert current["assessment"]["survivors"] == leaf["worlds"]
    assert len(leaf["worlds"]) <= first["worst_residual"]
    assert 2 - p["budget"] <= first["worst_cost"]
    replanned = current["selection"]
    assert replanned["query"] == "b"
    assert replanned["bounds_scope"] == "RETURNED_POLICY_ONLY"
    assert replanned["replan_inherits_bounds"] is False
    assert (replanned["worst_residual"], replanned["worst_cost"]) == (1, 1)
    # A deliberate new acquisition is allowed under the original budget but
    # not covered by the old returned policy's tighter maximum cost.
    observe(p, replanned["query"], "1")
    p["budget"] -= 1
    final = cli(p)
    assert final["assessment"]["survivors"] == ["E"]
    assert first["worst_cost"] < 2 - p["budget"] <= 2

    return {
        "fixtures": 2, "packet_assessments": 7,
        "cases": [
            "determinate target gate vs fixed tree and opt-in world-count survey",
            "global threshold STOP vs new plan with higher cumulative cost",
        ],
        "status": "PASS",
    }


def main():
    exact = walk_all_worlds(unknown_target=True, strategy="exact")
    greedy = walk_all_worlds(unknown_target=True, strategy="minimax")
    resolved = walk_all_worlds(unknown_target=False, strategy="exact")
    assert exact["worst_remaining_worlds"] == 2
    assert greedy["worst_remaining_worlds"] == 3
    assert exact["worst_cost"] == resolved["worst_cost"] == 20
    assert exact["issued"] == 0
    assert resolved["issued"] == 8
    for row in resolved["rows"]:
        assert row["answer"] == ("TRUE" if row["truth_world"] in TRUE_TARGET else "FALSE")
    controls = safety_checks()
    contracts = policy_contract_checks()
    print(json.dumps({
        "status": "PASS",
        "scope": "FINITE_SYNTHETIC_PACKET_CLI_SMOKE_NOT_BLIND_OSS",
        "checks": controls,
        "policy_contract_regressions": contracts,
        "runs": [exact, greedy, resolved],
        "total_truth_branch_runs": 24,
        "total_branch_packet_assessments": sum(
            r["packet_assessments"] for r in (exact, greedy, resolved)
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
