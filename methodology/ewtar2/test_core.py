"""Finite-kernel unit and exhaustive small-model tests. No network or vendor data."""
import itertools
from dataclasses import FrozenInstanceError
import json
from pathlib import Path
import subprocess
import sys
import unittest

from core import Context, Event, Kernel, Query, RootWithdrawal, World, FALSE, TRUE, UNKNOWN


K = Context("civilian-example/1", "frozen-v1")
K_OTHER = Context("civilian-example/2", "frozen-v1")
Q = Query("observable", ("low", "high"), 2)
Q2 = Query("second", ("x", "y"), 1)
W = (
    World("A", {"observable": ("low",), "second": ("x", "y")}, {"p": True}),
    World("B", {"observable": ("high",), "second": ("x", "y")}, {"p": False}),
)


def evt(i, value, root="root", query="observable", ctx=K, admitted=True):
    return Event(f"e{i}", f"o{i}", root, query, value, ctx, admitted)


def wd(i, old, admitted=True):
    return Event(f"w{i}", old.observation_id, old.root, old.query, None,
                 old.context, admitted, "WITHDRAW")


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.kernel = Kernel(W, (Q, Q2), K, closed_set=True)

    def test_closed_unique_positive(self):
        a = self.kernel.assess([evt(1, "low")], "p")
        self.assertEqual((a.answer, a.survivors, a.conditional),
                         (TRUE, ("A",), True))

    def test_closed_unique_negative(self):
        a = self.kernel.assess([evt(1, "high")], "p")
        self.assertEqual((a.answer, a.survivors), (FALSE, ("B",)))

    def test_without_discriminator(self):
        self.assertEqual(self.kernel.assess([], "p").answer, UNKNOWN)

    def test_implicit_open_other(self):
        a = Kernel(W, (Q, Q2), K).assess([evt(1, "low")], "p")
        self.assertEqual(a.reason, "OPEN_ALTERNATIVE")
        self.assertIn("__other__", a.survivors)
        self.assertTrue(a.conditional)
        self.assertFalse(a.closed_set)

    def test_explicit_other_and_invalid_other(self):
        a = Kernel(W + (World("else", {}, {}, other=True),), (Q, Q2), K
                   ).assess([evt(1, "low")], "p")
        self.assertIn("else", a.survivors)
        self.assertEqual(a.answer, UNKNOWN)
        with self.assertRaises(ValueError):
            World("else", {}, {"p": True}, other=True)
        with self.assertRaises(ValueError):
            Kernel(W + (World("else", {}, {}, other=True),), (Q, Q2), K, True)

    def test_missing_prediction_and_target(self):
        k = Kernel((W[0], World("C", {}, {"p": None})), (Q, Q2), K, True)
        a = k.assess([evt(1, "low")], "p")
        self.assertEqual(a.answer, UNKNOWN)
        self.assertEqual(a.survivors, ("A", "C"))
        a2 = k.assess([evt(1, "high")], "p")
        self.assertEqual(a2.survivors, ("C",))
        self.assertEqual(a2.answer, UNKNOWN)

    def test_missing_opaque_admission_and_exact_scope_time(self):
        events = [
            evt(1, None),
            evt(2, "low", admitted=False),
            evt(3, "low", ctx=Context(K.scope, "another-time")),
            evt(4, "low", ctx=K_OTHER),
        ]
        a = self.kernel.assess(events, "p")
        self.assertEqual(a.answer, UNKNOWN)
        self.assertEqual(a.survivors, ("A", "B"))
        self.assertEqual(len(a.ignored), 4)

    def test_duplicate_root_query_does_not_add_vote(self):
        first = evt(1, "low")
        dups = [first] + [evt(i, "low") for i in range(2, 101)]
        a = self.kernel.assess(dups, "p")
        b = self.kernel.assess([first], "p")
        self.assertEqual((a.answer, a.survivors), (b.answer, b.survivors))
        self.assertEqual(len(a.groups), 1)
        self.assertEqual(len(a.groups[0].observation_ids), 100)

    def test_same_root_conflict_quarantined(self):
        a = self.kernel.assess([evt(1, "low"), evt(2, "high")], "p")
        self.assertEqual(a.answer, UNKNOWN)
        self.assertEqual(a.conflicts, ("observable",))
        self.assertEqual(a.survivors, ("A", "B"))
        self.assertEqual(a.reason, "CONTESTED")

    def test_cross_root_conflict_quarantined(self):
        a = self.kernel.assess([evt(1, "low"), evt(2, "high", "other")], "p")
        self.assertEqual(a.answer, UNKNOWN)
        self.assertEqual(a.conflicts, ("observable",))

    def test_reconstruct_after_withdrawal(self):
        one, two = evt(1, "low"), evt(2, "high")
        a = self.kernel.assess([one, two, wd(3, two)], "p")
        self.assertEqual(a.answer, TRUE)
        self.assertEqual(a.withdrawals, ("o2",))
        a2 = self.kernel.assess([one, two, wd(3, two), wd(4, one)], "p")
        self.assertEqual((a2.answer, a2.survivors), (UNKNOWN, ("A", "B")))

    def test_unadmitted_withdrawal_is_ignored(self):
        old = evt(1, "low")
        a = self.kernel.assess([old, wd(2, old, False)], "p")
        self.assertEqual(a.answer, TRUE)
        self.assertEqual(a.withdrawals, ())

    def test_placeholders_in_scope_time_rejected(self):
        for value in ("UNKNOWN", " unknown ", "UNSPECIFIED", "?", "unspecified"):
            for args in ((value, K.time), (K.scope, value)):
                with self.subTest(args=args), self.assertRaises(ValueError):
                    Context(*args)

    def test_individual_withdrawal_keeps_alias(self):
        one, two = evt(1, "low"), evt(2, "low")
        a = self.kernel.assess([one, two, wd(3, one)], "p")
        self.assertEqual(a.answer, TRUE)
        self.assertEqual(a.groups[0].observation_ids, ("o2",))

    def test_root_withdrawal_revokes_all_aliases_sticky(self):
        one, two, future = evt(1, "low"), evt(2, "low"), evt(3, "low")
        revoked = RootWithdrawal("rw", "root", K)
        a = self.kernel.assess([one, two, revoked, future], "p")
        self.assertEqual((a.answer, a.survivors), (UNKNOWN, ("A", "B")))
        self.assertEqual(a.root_withdrawals, ("root",))
        self.assertEqual(a.withdrawals, ())
        other = evt(4, "low", root="independent")
        b = self.kernel.assess([one, two, revoked, future, other], "p")
        self.assertEqual(b.answer, TRUE)
        self.assertEqual(b.groups[0].root, "independent")

    def test_root_withdrawal_exact_context_and_admission(self):
        one = evt(1, "low")
        for rev in (RootWithdrawal("rw1", "root", K_OTHER),
                    RootWithdrawal("rw2", "root", K, admitted=False)):
            a = self.kernel.assess([one, rev], "p")
            self.assertEqual(a.answer, TRUE)
            self.assertEqual(a.root_withdrawals, ())

    def test_bad_withdrawal_and_duplicate_ids_rejected(self):
        old = evt(1, "low")
        for events in (
            [wd(2, old)],
            [old, Event("w2", old.observation_id, "wrong", old.query, None, K, True,
                        "WITHDRAW")],
            [old, old],
            [old, Event("different-event", old.observation_id, old.root, old.query,
                        "high", K)],
        ):
            with self.subTest(events=events), self.assertRaises(ValueError):
                self.kernel.assess(events, "p")

    def test_empty_model_is_unknown(self):
        a = Kernel((W[0],), (Q, Q2), K, True).assess([evt(1, "high")], "p")
        self.assertEqual(a.reason, "INCONSISTENT_MODEL")
        self.assertEqual(a.answer, UNKNOWN)
        self.assertEqual(a.survivors, ())

    def test_malformed_models_and_evidence_rejected(self):
        for callback in (
            lambda: Query("x", ("a", "a"), 1),
            lambda: Query("x", ("a",), True),
            lambda: World("w", {"observable": ()}, {}),
            lambda: World("w", {}, {"p": 1}),
            lambda: Kernel((World("x", {"observable": ("no-such",)}, {}),),
                           (Q,), K, True),
            lambda: self.kernel.assess([evt(1, "no-such")], "p"),
            lambda: self.kernel.assess([evt(1, "low", query="missing")], "p"),
        ):
            with self.subTest(callback=callback), self.assertRaises(ValueError):
                callback()

    def test_kernel_is_frozen(self):
        with self.assertRaises(FrozenInstanceError):
            self.kernel.closed_set = False
        with self.assertRaises(FrozenInstanceError):
            self.kernel.context = K_OTHER
        with self.assertRaises(TypeError):
            self.kernel.worlds["C"] = W[0]
        self.assertTrue(self.kernel.assess([], "p").closed_set)

    def test_world_input_copied(self):
        props = {"p": True}
        outcomes = {"observable": ["low"]}
        w = World("copy", outcomes, props)
        props["p"] = False
        outcomes["observable"].append("high")
        self.assertTrue(w.properties["p"])
        self.assertEqual(w.outcomes["observable"], frozenset({"low"}))

    def test_minimax_beats_raw_at_budget_2_in_example(self):
        m = self.kernel.select([], "p", 2)
        r = self.kernel.select([], "p", 2, "raw")
        self.assertEqual((m.query, m.property_gain, m.world_gain), ("observable", 1, 1))
        self.assertEqual((r.query, r.property_gain), ("second", 0))
        self.assertIsNone(self.kernel.select([], "p", 1))
        self.assertIsNone(self.kernel.select([], "p", 2, attempted=("observable",)))
        self.assertIsNone(self.kernel.select([evt(1, "low")], "p", 5))

    def test_overlapping_outcomes_minimax_zero_gain(self):
        ws = (World("A", {"observable": ("low", "high")}, {"p": True}),
              W[1])
        k = Kernel(ws, (Q, Q2), K, True)
        self.assertIsNone(k.select([], "p", 2))
        self.assertEqual(k.select([], "p", 2, "raw", attempted=("second",)).worst_world_count, 2)

    def test_tie_break_lexical(self):
        q1 = Query("a", ("n", "y"), 1)
        q2 = Query("b", ("n", "y"), 1)
        ws = (World("A", {"a": ("y",), "b": ("y",)}, {"p": True}),
              World("B", {"a": ("n",), "b": ("n",)}, {"p": False}))
        k = Kernel(ws, (q2, q1), K, True)
        self.assertEqual(k.select([], "p", 1).query, "a")

    def test_exact_lookahead_counterexample_selects_b(self):
        subsets = {"A": set("1235"), "B": set("1234"),
                   "C": set("14"), "D": set("56")}
        qs = tuple(Query(q, ("yes", "no"), cost)
                   for q, cost in {"A": 10, "B": 12, "C": 8, "D": 8}.items())
        ws = tuple(World(w, {q: ("yes" if w in subset else "no",)
                             for q, subset in subsets.items()}, {"p": None})
                   for w in "12345678")
        k = Kernel(ws, qs, K, True)
        a = k.select([], "p", 20, "exact")
        self.assertTrue(a.optimal)
        self.assertEqual((a.query, a.worst_residual, a.worst_cost), ("B", 2, 20))
        self.assertEqual(a.objective, "surviving_world_count")
        self.assertEqual(a.policy.query_id, "B")
        self.assertEqual(k.select([], "p", 20).query, "A")
        cap = k.select([], "p", 20, "exact", state_cap=1)
        self.assertFalse(cap.optimal)
        self.assertEqual(cap.status, "CAP_EXCEEDED_ONE_STEP_GREEDY")
        self.assertEqual((cap.query, cap.worst_residual, cap.worst_cost), ("A", 4, 10))

    def test_exact_goal_validation_and_survey_does_not_override_conflicts(self):
        with self.assertRaises(ValueError):
            self.kernel.select([], "p", 2, "exact", exact_goal="guess_truth")
        with self.assertRaises(ValueError):
            self.kernel.select([], "p", 2, "minimax", exact_goal="survey_world_count")
        obs = [evt(1, "low"), evt(2, "high")]
        for goal in ("target_gated_world_count", "survey_world_count"):
            out = self.kernel.select(obs, "p", 2, "exact", exact_goal=goal)
            self.assertEqual((out.status, out.query, out.optimal), ("CONTESTED", None, None))
            self.assertEqual(out.bounds_scope, "CURRENT_STATE_NOT_PLANNED")
            self.assertEqual(out.goal, goal)
            self.assertFalse(out.replan_inherits_bounds)

    def test_exact_current_survivors_and_spent_queries(self):
        qs = (Query("q1", ("0", "1"), 1), Query("q2", ("0", "1"), 1))
        ws = tuple(World(w, {"q1": (w[0],), "q2": (w[1],)}, {"p": None})
                   for w in ("00", "01", "10", "11"))
        k = Kernel(ws, qs, K, True)
        obs = evt(1, "0", query="q1")
        exact = k.select([obs], "p", 1, "exact")
        self.assertEqual(exact.query, "q2")
        self.assertEqual(exact.policy.worlds, ("00", "01"))
        self.assertEqual(exact.worst_residual, 1)
        self.assertIsNone(k.select([obs], "p", 1, "exact", attempted=("q2",)).query)

    def test_unavailable_outcome_is_universally_compatible(self):
        q = Query("observable", ("low", "high", "opaque"), 1,
                  unavailable_outcomes=("opaque",))
        k = Kernel(tuple(World(w.name, {"observable": w.outcomes["observable"]},
                               w.properties) for w in W), (q,), K, True)
        a = k.select([], "p", 1, "exact")
        self.assertTrue(a.optimal)
        self.assertTrue(a.all_remaining_queries_allow_nonresponse)
        self.assertEqual((a.query, a.worst_residual), (None, 2))
        self.assertIsNone(k.select([], "p", 1))
        r = k.select([], "p", 1, "raw")
        self.assertEqual(r.worst_world_count, 2)
        obs = evt(1, "opaque")
        assessed = k.assess([obs], "p")
        self.assertEqual((assessed.answer, assessed.survivors, assessed.groups),
                         (UNKNOWN, ("A", "B"), ()))
        self.assertIsNone(k.select([obs], "p", 1, "raw"))
        self.assertIn(("e1", "declared unavailable outcome"), assessed.ignored)

    def test_unexpected_nonresponse_never_eliminates(self):
        k = Kernel(W, (Q, Q2), K, True)
        a = k.select([], "p", 2, "exact")
        self.assertFalse(a.all_remaining_queries_allow_nonresponse)
        # Exact policy is conditional on its declared outcomes, not on readability
        # of a real external acquisition. An actual opaque attempt is still spent.
        obs = evt(1, None)
        assessed = k.assess([obs], "p")
        self.assertEqual((assessed.answer, assessed.survivors), (UNKNOWN, ("A", "B")))
        self.assertIsNone(k.select([obs], "p", 2, "exact").query)

    def test_invalid_unavailable_labels_rejected(self):
        with self.assertRaises(ValueError):
            Query("q", ("yes", "no"), 1, unavailable_outcomes=("opaque",))

    def test_cli_rejects_duplicate_keys_and_nonfinite_constants(self):
        invalid = (
            '{"target":"x","target":"y"}',
            '{"worlds":[{"name":"a","name":"b"}]}',
            '{"x":NaN}', '{"x":Infinity}', '{"x":-Infinity}',
            '{"x":1e309}', '{"x":-1e309}',
        )
        for payload in invalid:
            with self.subTest(payload=payload):
                run = subprocess.run(
                    [sys.executable, "-B", str(Path(__file__).with_name("core.py"))],
                    input=payload, capture_output=True, text=True)
                self.assertEqual(run.returncode, 2)
                self.assertIn("invalid packet:", run.stderr)
                self.assertFalse(run.stdout)

    def test_exhaustive_small_models_oracle(self):
        # 3^3 assignments of possible result sets x 2^3 truth assignments
        # x 3 observation states (none, low, high) = 648 comparisons.
        alph = (("low",), ("high",), ("low", "high"))
        count = 0
        for predictions in itertools.product(alph, repeat=3):
            for truths in itertools.product((False, True), repeat=3):
                ws = tuple(World(str(i), {"observable": predictions[i]}, {"p": truths[i]})
                           for i in range(3))
                k = Kernel(ws, (Q,), K, True)
                for observed in (None, "low", "high"):
                    a = k.assess([] if observed is None else [evt(1, observed)], "p")
                    survivors = tuple(str(i) for i in range(3)
                                      if observed is None or observed in predictions[i])
                    vals = {truths[int(i)] for i in survivors}
                    expected = TRUE if vals == {True} else FALSE if vals == {False} else UNKNOWN
                    self.assertEqual((a.survivors, a.answer), (survivors, expected))
                    count += 1
        self.assertEqual(count, 648)

    def test_cli_packet_explicit_admission_required(self):
        packet = {
            "context": {"scope": K.scope, "time": K.time},
            "closed_set": True,
            "worlds": [{"name": "a", "outcomes": {"q": ["yes"]},
                        "properties": {"p": True}}],
            "queries": [{"name": "q", "outcomes": ["yes", "no"], "cost": 1}],
            "target": "p",
        }
        ctx = packet["context"]
        events = [
            {"event_id": "e", "observation_id": "o", "root": "r", "query": "q",
             "outcome": "yes", "context": ctx},
            {"event_id": "rw", "root": "r", "kind": "WITHDRAW_ROOT", "context": ctx},
        ]
        for event in events:
            for admission in (None, 1, "true"):
                event = dict(event)
                if admission is not None:
                    event["admitted"] = admission
                run = subprocess.run(
                    [sys.executable, "-B", str(Path(__file__).with_name("core.py"))],
                    input=json.dumps({**packet, "events": [event]}),
                    capture_output=True, text=True)
                self.assertEqual(run.returncode, 2)
                self.assertIn("explicit admitted boolean", run.stderr)
            # Valid explicit boolean accepted even for an out-of-scope/withdrawn root.
            valid = {**event, "admitted": True}
            run = subprocess.run(
                [sys.executable, "-B", str(Path(__file__).with_name("core.py"))],
                input=json.dumps({**packet, "events": [valid]}),
                capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)

    def test_cli_exact_counterexample(self):
        subsets = {"A": set("1235"), "B": set("1234"),
                   "C": set("14"), "D": set("56")}
        packet = {
            "context": {"scope": K.scope, "time": K.time},
            "closed_set": True,
            "queries": [
                {"name": q, "outcomes": ["yes", "no"], "cost": cost}
                for q, cost in {"A": 10, "B": 12, "C": 8, "D": 8}.items()
            ],
            "worlds": [
                {"name": w, "outcomes": {q: ["yes" if w in v else "no"]
                                          for q, v in subsets.items()},
                 "properties": {"p": None}} for w in "12345678"
            ],
            "target": "p", "strategy": "exact", "budget": 20,
        }
        run = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).with_name("core.py"))],
            input=json.dumps(packet), capture_output=True, text=True, check=True)
        a = json.loads(run.stdout)["selection"]
        self.assertEqual((a["query"], a["worst_residual"], a["worst_cost"]), ("B", 2, 20))
        self.assertTrue(a["optimal"])
        self.assertFalse(a["all_remaining_queries_allow_nonresponse"])

    def test_cli_json_stdin(self):
        packet = {
            "context": {"scope": K.scope, "time": K.time},
            "closed_set": True,
            "worlds": [{"name": "a", "outcomes": {"q": ["yes"]},
                        "properties": {"p": True}}],
            "queries": [{"name": "q", "outcomes": ["yes", "no"], "cost": 1}],
            "target": "p",
            "budget": 1,
        }
        run = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("core.py"))],
                             input=json.dumps(packet), capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(run.stdout)["assessment"]["answer"], TRUE)

    def test_exact_key_rejects_all_unresolved_aliases(self):
        for v in ("UNKNOWN", "UNSPECIFIED", "?", "CURRENT", "LATEST", "*", " current "):
            with self.subTest(v=v):
                with self.assertRaises(ValueError):
                    Context("civilian", v)
                with self.assertRaises(ValueError):
                    Context(v, "2026-01-01")

    def test_external_schema_rejects_typo_and_future_version(self):
        from core import evaluate_packet
        p = {"schema_version": "EWTAR-PACKET/1", "context": {"scope": "civilian", "time": "demo-1"},
             "closed_set": True, "worlds": [{"name": "a", "outcomes": {}, "properties": {"p": True}}],
             "queries": [], "target": "p"}
        self.assertEqual(evaluate_packet(p)["assessment"]["answer"], TRUE)
        for extra in ({"admisson_required": True}, {"state_limit": 4}, {"schema_version": "EWTAR-PACKET/2"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                evaluate_packet({**p, **extra})

    def test_public_demo_packet(self):
        from core import evaluate_packet, load_packet
        p = load_packet(Path(__file__).with_name("demo_packet.json").read_text(encoding="utf-8"))
        out = evaluate_packet(p)
        self.assertEqual(out["assessment"]["answer"], TRUE)
        self.assertTrue(out["assessment"]["conditional"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
