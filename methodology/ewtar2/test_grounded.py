"""Regression and finite-reference checks for grounded signed Horn closure."""
from __future__ import annotations

import itertools
import unittest

from grounded import ClosureLimitExceeded, Closure, Ground, Literal, Rule, Scope, Withdrawal, derive


C = Scope("civilian-example/declared-contract/v1", "2026-01-01")
OTHER = Scope("civilian-example/declared-contract/v2", "2026-01-01")
LATER = Scope(C.scope, "2026-02-01")
A, B, D, E = map(Literal, ("a", "b", "d", "e"))
NOT_A, NOT_B, NOT_D = A.opposite(), B.opposite(), D.opposite()


def ground(i, literal, root=None, ctx=C, admitted=True):
    return Ground(f"add{i}", f"o{i}", root or f"r{i}", literal, ctx, admitted)


def rule(i, premises, conclusion, ctx=C, admitted=True):
    return Rule(f"rule{i}", tuple(premises), conclusion, ctx, admitted)


class TestGrounded(unittest.TestCase):
    def test_contradiction_not_explosion_or_closed_world(self):
        cl = derive(C, [ground(1, A), ground(2, NOT_A)], [rule(1, [A], B)])
        self.assertEqual(cl.status("a"), "BOTH")
        self.assertEqual(cl.status("b"), "TRUE")
        self.assertEqual(cl.status("d"), "UNKNOWN")
        self.assertEqual(cl.provenance(NOT_A), (frozenset({"r2"}),))
        self.assertEqual(cl.provenance(B), (frozenset({"r1"}),))

    def test_seedless_cycles_and_withdrawal(self):
        rules = [rule(1, [A], B), rule(2, [B], D), rule(3, [D], A)]
        self.assertEqual(dict(derive(C, [], rules).supports), {})
        first = derive(C, [ground(1, A)], rules)
        for literal in (A, B, D):
            self.assertEqual(first.provenance(literal), (frozenset({"r1"}),))
        withdrawn = derive(C, [ground(1, A), Withdrawal("withdraw1", "o1", C)], rules)
        self.assertEqual(dict(withdrawn.supports), {})

    def test_conjunction_requires_every_signed_premise(self):
        rules = [rule(1, [A, NOT_B], D)]
        self.assertEqual(derive(C, [ground(1, A)], rules).status("d"), "UNKNOWN")
        self.assertEqual(derive(C, [ground(1, A), ground(2, B)], rules).status("d"), "UNKNOWN")
        cl = derive(C, [ground(1, A), ground(2, NOT_B)], rules)
        self.assertEqual(cl.provenance(D), (frozenset({"r1", "r2"}),))

    def test_exact_scope_and_time_and_review(self):
        rules = [rule(1, [A], D, OTHER), rule(2, [A], E, C, admitted=False)]
        events = [ground(1, A), ground(2, B, ctx=OTHER),
                  ground(3, NOT_A, ctx=LATER), ground(4, D, admitted=False)]
        cl = derive(C, events, rules)
        self.assertEqual(cl.status("a"), "TRUE")
        self.assertEqual(cl.status("b"), "UNKNOWN")
        self.assertEqual(cl.status("d"), "UNKNOWN")
        self.assertEqual(cl.status("e"), "UNKNOWN")
        self.assertEqual(cl.ignored_event_ids, ("add2", "add3", "add4"))
        self.assertEqual(cl.ignored_rule_ids, ("rule1", "rule2"))

    def test_duplicates_do_not_inflate_root_support_or_withdraw_copies(self):
        events = [ground(i, A, root="same-root") for i in range(1, 101)]
        rules = [rule(1, [A], B)]
        cl = derive(C, events, rules)
        self.assertEqual(cl.provenance(B), (frozenset({"same-root"}),))
        one_withdrawn = derive(C, events + [Withdrawal("w1", "o1", C)], rules)
        self.assertEqual(one_withdrawn.provenance(B), cl.provenance(B))
        all_withdrawn = derive(C, events + [
            Withdrawal(f"w{i}", f"o{i}", C) for i in range(1, 101)
        ], rules)
        self.assertEqual(all_withdrawn.status("b"), "UNKNOWN")

    def test_antichain_minimization_and_alternate_derivations(self):
        events = [ground(1, A), ground(2, B), ground(3, A, root="r3")]
        rules = [rule(1, [A, B], D), rule(2, [A], D), rule(3, [D], D)]
        cl = derive(C, events, rules)
        self.assertEqual(cl.provenance(D), (frozenset({"r1"}), frozenset({"r3"})))
        self.assertEqual(cl.provenance(D), derive(C, reversed(events), reversed(rules)).provenance(D))
        self.assertEqual(
            derive(C, events + [Withdrawal("w1", "o1", C)], rules).provenance(D),
            (frozenset({"r3"}),)
        )

    def test_withdrawal_only_admitted_and_same_scope(self):
        events = [ground(1, A)]
        cl = derive(C, events + [Withdrawal("w1", "o1", C, admitted=False)], [])
        self.assertEqual(cl.status("a"), "TRUE")
        self.assertEqual(cl.ignored_event_ids, ("w1",))
        with self.assertRaises(ValueError):
            derive(C, events + [Withdrawal("w1", "o1", LATER)], [])
        with self.assertRaises(ValueError):
            derive(C, [Withdrawal("w1", "o1", C)] + events, [])

    def test_malformed_and_empty_rules_rejected(self):
        with self.assertRaises(ValueError):
            rule(1, [], A)
        with self.assertRaises(ValueError):
            Literal("x", 1)
        with self.assertRaises(ValueError):
            Scope("scope", "UNKNOWN")
        with self.assertRaises(ValueError):
            derive(C, [ground(1, A), ground(1, A)], [])
        with self.assertRaises(ValueError):
            derive(C, [], [rule(1, [A], B), rule(1, [B], A)])
        with self.assertRaises(TypeError):
            derive(C, [ground(1, A)], []).supports[A] = ()

    def test_exhaustive_boolean_oracle_signed_with_two_roots(self):
        """For each root subset, independent Boolean Horn closure yields entailment
        iff a reported subset-minimal witness is contained in that subset."""
        literals = (A, NOT_A, B, D)
        small_rules = (
            rule(1, [A, NOT_A], B),
            rule(2, [B], D),
            rule(3, [D], A),
            rule(4, [A], B),
        )
        events = [ground(1, A), ground(2, NOT_A)]
        roots = ("r1", "r2")
        checked = 0
        for mask in range(1 << len(small_rules)):
            rules = [r for i, r in enumerate(small_rules) if mask & (1 << i)]
            cl = derive(C, events, rules)
            for k in range(len(roots) + 1):
                for allowed in itertools.combinations(roots, k):
                    allowed = frozenset(allowed)
                    facts = {e.literal for e in events if e.root in allowed}
                    while True:
                        next_facts = facts | {r.conclusion for r in rules if set(r.premises) <= facts}
                        if next_facts == facts:
                            break
                        facts = next_facts
                    for literal in literals:
                        witnessed = any(w <= allowed for w in cl.provenance(literal))
                        self.assertEqual(witnessed, literal in facts)
                        checked += 1
        self.assertEqual(checked, 256)

    def test_scope_guard_shared_with_temporal(self):
        for v in ("UNKNOWN", "UNSPECIFIED", "?", "CURRENT", "LATEST", "*", " current "):
            with self.subTest(v=v):
                with self.assertRaises(ValueError):
                    Scope("civilian", v)
                with self.assertRaises(ValueError):
                    Scope(v, "2026-01-01")

    def test_grounded_budget_nonresult(self):
        premises = tuple(Literal(f"x{i}") for i in range(6))
        events = [ground(2*i+j+1, atom) for i, atom in enumerate(premises) for j in range(2)]
        rules = [rule(1, premises, D)]
        full = derive(C, events, rules)
        self.assertEqual(len(full.provenance(D)), 64)
        with self.assertRaises(ClosureLimitExceeded) as cm:
            derive(C, events, rules, max_supports=25)
        self.assertEqual(cm.exception.status, "NOT_EVALUATED_CAP")
        self.assertEqual(cm.exception.limit, "max_supports")
        self.assertLessEqual(cm.exception.supports, 25)
        with self.assertRaises(ClosureLimitExceeded) as cm:
            derive(C, events, rules, max_work=10)
        self.assertEqual(cm.exception.limit, "max_work")
        self.assertLessEqual(cm.exception.work, 10)
        with self.assertRaises(ValueError):
            derive(C, events, rules, max_work=0)
        # no partial closure returned and replay with a sufficient budget still exact
        self.assertEqual(derive(C, events, rules, max_work=100_000, max_supports=100).provenance(D),
                         full.provenance(D))


if __name__ == "__main__":
    unittest.main()
