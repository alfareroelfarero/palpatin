"""Synthetic, finite root sensitivity tests (no external-system claims)."""
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import unittest

from core import Context, Event, Kernel, Query, RootWithdrawal, World
from root_sensitivity import root_sensitivity


class SensitivityTests(unittest.TestCase):
    def setUp(self):
        self.c = Context("civilian-toy", "v1")
        self.q = Query("q", ("yes", "no"), 1)
        self.w = (World("y", {"q": {"yes"}}, {"p": True}),
                  World("n", {"q": {"no"}}, {"p": False}))
        self.k = Kernel(self.w, (self.q,), self.c, closed_set=True)

    def e(self, idx, root, outcome="yes", **kw):
        return Event(f"e{idx}", f"o{idx}", root, "q", outcome, self.c, **kw)

    def test_namespace_package_import(self):
        # Discovery adds this directory to sys.path, hiding absolute-import
        # failures. Use a fresh process in the repository root.
        code = (
            "from methodology.ewtar2.core import Context, Event, Kernel, Query, World; "
            "from methodology.ewtar2.root_sensitivity import root_sensitivity; "
            "c=Context('civilian-package', 'v1'); "
            "q=Query('q', ('yes', 'no'), 1); "
            "ws=(World('y', {'q': ('yes',)}, {'p': True}), "
            "World('n', {'q': ('no',)}, {'p': False})); "
            "k=Kernel(ws, (q,), c, True); "
            "r=root_sensitivity(k, [Event('e','o','r','q','yes',c)], 'p'); "
            "assert r.status == 'EXACT' and r.minimum_cut == 1"
        )
        run = subprocess.run(
            [sys.executable, "-B", "-c", code],
            cwd=Path(__file__).resolve().parents[2], capture_output=True, text=True,
            timeout=20,
        )
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_single_root_clones_invariant(self):
        lone = root_sensitivity(self.k, [self.e(1, "r")], "p")
        clones = root_sensitivity(self.k, [self.e(i, "r") for i in range(100)], "p")
        self.assertEqual(lone, clones)
        self.assertEqual(lone.status, "EXACT")
        self.assertEqual(lone.minimum_cut, 1)
        self.assertEqual(lone.cut_sets, (("r",),))

    def test_redundant_two_roots(self):
        a = root_sensitivity(self.k, [self.e(1, "r1"), self.e(2, "r2")], "p")
        self.assertEqual((a.minimum_cut, a.cut_sets, a.evaluations),
                         (2, (("r1", "r2"),), 3))

    def test_conflict_and_initial_unknown(self):
        a = root_sensitivity(self.k, [self.e(1, "r1"), self.e(2, "r2", "no")], "p")
        self.assertEqual((a.status, a.initial_reason, a.evaluations),
                         ("NOT_APPLICABLE", "CONTESTED", 0))
        b = root_sensitivity(self.k, [], "p")
        self.assertEqual((b.status, b.initial_answer), ("NOT_APPLICABLE", "UNKNOWN"))

    def test_open_alternative_not_applicable(self):
        open_model = Kernel(self.w, (self.q,), self.c, closed_set=False)
        self.assertEqual(root_sensitivity(open_model, [self.e(1, "r")], "p").status,
                         "NOT_APPLICABLE")

    def test_cap_declines_without_evaluation(self):
        events = [self.e(i, f"r{i}") for i in range(4)]
        for kw in ({"root_cap": 3}, {"evaluation_cap": 14}):
            a = root_sensitivity(self.k, events, "p", **kw)
            self.assertEqual((a.status, a.evaluations, a.worst_case_evaluations),
                             ("NOT_EVALUATED_CAP", 0, 15))
        with self.assertRaises(ValueError):
            root_sensitivity(self.k, events, "p", root_cap=True)

    def test_root_revocation_and_ignored_observations(self):
        events = [self.e(1, "ignored", admitted=False),
                  self.e(2, "r1"), self.e(3, "r2"),
                  RootWithdrawal("withdraw", "r2", self.c)]
        a = root_sensitivity(self.k, events, "p")
        self.assertEqual(a.roots, ("r1",))
        self.assertEqual(a.cut_sets, (("r1",),))

    def test_no_cut_if_model_predetermines_answer(self):
        k = Kernel((self.w[0],), (self.q,), self.c, closed_set=True)
        a = root_sensitivity(k, [self.e(1, "r")], "p")
        self.assertEqual((a.status, a.minimum_cut, a.evaluations),
                         ("NO_CUT_IN_DECLARED_ROOTS", None, 1))

    def test_multiple_minimum_cuts_and_oracle(self):
        # Excluding two negative worlds takes two distinct queries; removing
        # either supporting root leaves the associated negative world.
        w = (World("positive", {"q": {"yes"}, "z": {"yes"}}, {"p": True}),
             World("neg-q", {"q": {"no"}, "z": {"yes"}}, {"p": False}),
             World("neg-z", {"q": {"yes"}, "z": {"no"}}, {"p": False}))
        k = Kernel(w, (self.q, Query("z", ("yes", "no"), 1)), self.c, closed_set=True)
        events = (self.e(1, "r1"), Event("e2", "o2", "r2", "z", "yes", self.c))
        out = root_sensitivity(k, events, "p")
        self.assertEqual((out.minimum_cut, out.cut_sets), (1, (("r1",), ("r2",))))
        # Independent oracle: physically filter all observations of each root
        # from a simple ADD-only ledger rather than invoking RootWithdrawal.
        for n in range(1, 6):
            es = [self.e(i, f"r{i % 3}") for i in range(n)]
            roots = sorted({e.root for e in es})
            initial = self.k.assess(es, "p").answer
            expected = []
            for size in range(1, len(roots)+1):
                expected = [r for r in combinations(roots, size)
                            if self.k.assess([e for e in es if e.root not in r], "p").answer
                            != initial]
                if expected:
                    break
            self.assertEqual(root_sensitivity(self.k, es, "p").cut_sets, tuple(expected))


if __name__ == "__main__":
    unittest.main()
