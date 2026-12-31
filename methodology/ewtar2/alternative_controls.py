"""Finite generative alternative controls; synthetic civilian software only.

A familiar reconstruction error is treating two mechanisms as mutually
exclusive when they can coexist. Each declared family composes two Boolean
design axes into four possible worlds and generates observational-equivalence
witnesses. The two-axis truth catalogue is exhaustive ONLY by construction.
No claim is made about a real software implementation.
"""
from __future__ import annotations

import itertools
import json
from dataclasses import dataclass

from core import Context, Event, Kernel, Query, World, FALSE, TRUE, UNKNOWN


@dataclass(frozen=True)
class Family:
    name: str
    axis_a: str
    axis_b: str
    public_query: str
    public_result: str


FAMILIES = (
    Family("document_storage", "journal", "snapshot", "public_read", "record"),
    Family("job_scheduler", "retry", "deduplication", "completion_receipt", "ack"),
    Family("data_catalog", "search_index", "materialized_view", "lookup", "result"),
)


def make_family(f: Family):
    ctx = Context("synthetic/" + f.name + "/v1", "frozen-v1")
    qa, qb = "inspect_" + f.axis_a, "inspect_" + f.axis_b
    queries = (
        Query(f.public_query, (f.public_result,), 1),
        Query(qa, ("absent", "present"), 1),
        Query(qb, ("absent", "present"), 1),
        Query("unavailable_or_report", ("opaque", "report"), 1),
    )
    worlds = tuple(
        World(
            f"{int(a)}{int(b)}",
            {
                f.public_query: (f.public_result,),
                qa: ("present" if a else "absent",),
                qb: ("present" if b else "absent",),
                "unavailable_or_report": ("opaque", "report"),
            },
            {f.axis_a: a, f.axis_b: b},
        )
        for a, b in itertools.product((False, True), repeat=2)
    )
    # A and B may coexist. Neither mechanism is also admitted.
    return ctx, queries, worlds, qa, qb


def event(ctx, q, result, i):
    return Event(f"e{i}", f"o{i}", f"synthetic-root-{i}", q, result, ctx)


def trial(f: Family):
    ctx, queries, worlds, qa, qb = make_family(f)
    # Full cross-product, vs an incorrectly exclusive A/B catalogue.
    full = Kernel(worlds, queries, ctx, closed_set=True)
    incomplete = Kernel(tuple(w for w in worlds if w.name in ("10", "01")),
                        queries, ctx, closed_set=True)
    opened = Kernel(worlds, queries, ctx, closed_set=False)
    initial = [event(ctx, f.public_query, f.public_result, 0)]
    a_present = initial + [event(ctx, qa, "present", 1)]
    b_present = a_present + [event(ctx, qb, "present", 2)]
    wrong = incomplete.assess(a_present, f.axis_b)
    cautious = full.assess(a_present, f.axis_b)
    resolved = full.assess(b_present, f.axis_b)
    open_result = opened.assess(b_present, f.axis_b)
    # Same visible packet, opposite target: concrete hybrid countermodel.
    assert wrong.answer == FALSE and wrong.survivors == ("10",)
    assert cautious.answer == UNKNOWN and cautious.survivors == ("10", "11")
    assert resolved.answer == TRUE and resolved.survivors == ("11",)
    assert open_result.answer == UNKNOWN and "__other__" in open_result.survivors
    assert opened.assess(initial, f.axis_b).reason == "OPEN_ALTERNATIVE"
    next_query = full.select(a_present, f.axis_b, budget=1)
    assert next_query is not None and next_query.query == qb
    # Exhaustive check of all 4 actual worlds and these 4 packet prefixes:
    # common public interface, A observed, B observed, both observed.
    checked = 0
    for truth in worlds:
        val_a = next(iter(truth.outcomes[qa]))
        val_b = next(iter(truth.outcomes[qb]))
        expected = TRUE if truth.properties[f.axis_b] else FALSE
        e_a = event(ctx, qa, val_a, 1)
        e_b = event(ctx, qb, val_b, 2)
        for observations, issued in (
            (initial, UNKNOWN),
            (initial + [e_a], UNKNOWN),
            (initial + [e_b], expected),
            (initial + [e_a, e_b], expected),
        ):
            r = full.assess(observations, f.axis_b)
            assert truth.name in r.survivors
            assert r.answer == issued
            assert opened.assess(observations, f.axis_b).answer == UNKNOWN
            checked += 1
    return {
        "family": f.name,
        "hybrid_countermodel": "11",
        "aliased_packets_worlds": ["10", "11"],
        "false_exclusive_catalogue_answer": wrong.answer,
        "complete_catalogue_answer": cautious.answer,
        "closed_after_discriminator": resolved.answer,
        "open_after_discriminator": open_result.answer,
        "selected_target_check": next_query.query,
        "truth_packet_prefix_comparisons": checked,
    }


def main():
    rows = [trial(f) for f in FAMILIES]
    print(json.dumps({
        "status": "PASS",
        "scope": "FINITE_SYNTHETIC_GENERATIVE_ALTERNATIVES",
        "families": rows,
        "truth_packet_prefix_comparisons": sum(
            row["truth_packet_prefix_comparisons"] for row in rows),
        "interpretation": "Conditional finite-model counterexamples; no external implementation inference.",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
