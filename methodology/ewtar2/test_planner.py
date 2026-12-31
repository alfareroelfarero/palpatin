import itertools
import unittest

from planner import Problem, plan, greedy_plan


def binary_matrix(sets, worlds):
    return {q: {w: ({"yes"} if w in subset else {"no"}) for w in worlds} for q, subset in sets.items()}


def oracle(problem, indices, queries, budget):
    # Independent exhaustive enumeration of all policy objective pairs.
    # No caching, no dominance or query pruning, and no greedy shortcuts.
    def metric(s):
        if problem.target_labels is None:
            return len(s)
        return sum(problem.target_labels[i] != problem.target_labels[j] for i, j in itertools.combinations(s, 2))

    def pairs(s, qs, b):
        result = {(metric(s), 0)}
        for q in qs:
            if q.cost > b:
                continue
            observed = set().union(*(q.rows[i] for i in s))
            next_qs = [x for x in qs if x != q]
            children = [
                pairs(tuple(i for i in s if o in q.rows[i]), next_qs, b-q.cost)
                for o in observed
            ]
            for branch_pairs in itertools.product(*children):
                result.add((max(x[0] for x in branch_pairs), q.cost + max(x[1] for x in branch_pairs)))
        return result

    return min(pairs(indices, queries, budget))


class PlannerTests(unittest.TestCase):
    def setUp(self):
        worlds = list("12345678")
        self.example = Problem.from_matrix(
            binary_matrix({"A": set("1235"), "B": set("1234"), "C":set("14"), "D":set("56")}, worlds),
            {"A": 10, "B": 12, "C": 8, "D": 8},
        )

    def test_strict_greedy_counterexample(self):
        exact = plan(self.example, 20)
        greedy = greedy_plan(self.example, 20)
        self.assertTrue(exact.optimal)
        self.assertEqual((exact.root.query_id, exact.root.worst_residual, exact.root.worst_cost), ("B", 2, 20))
        self.assertEqual((greedy.root.query_id, greedy.root.worst_residual, greedy.root.worst_cost), ("A", 3, 18))
        self.assertEqual((exact.root.worst_residual,exact.root.worst_cost), oracle(self.example, tuple(range(8)), list(self.example.queries), 20))

    def test_global_secondary_cost_counterexamples(self):
        p = Problem.from_matrix({"a":{"0":{"x"},"1":{"y"},"2":{"x"}},
                                 "d":{"0":{"x","y"},"1":{"x"},"2":{"y"}}},
                                {"a":3,"d":2})
        r = plan(p, 5)
        self.assertTrue(r.optimal)
        self.assertEqual((r.root.query_id,r.root.worst_residual,r.root.worst_cost), ("d",2,2))
        worlds = tuple("012345")
        bitstrings = {"q0":"010100", "q1":"001100", "q2":"011010", "q3":"110011", "q4":"000110"}
        p = Problem.from_matrix({q:{w:{bit} for w,bit in zip(worlds,s)} for q,s in bitstrings.items()},
                                {"q0":1,"q1":3,"q2":1,"q3":1,"q4":4})
        r = plan(p, 6)
        self.assertTrue(r.optimal)
        self.assertEqual((r.root.worst_residual,r.root.worst_cost),(2,2))
        self.assertEqual((r.root.worst_residual,r.root.worst_cost),oracle(p,tuple(range(6)),list(p.queries),6))

    def test_shared_cap_covers_second_phase(self):
        # First phase needs one state and is terminal. A single-state cap
        # must not silently skip charging the second phase.
        p = Problem(("W1",), ())
        r = plan(p, 0, state_cap=1)
        self.assertFalse(r.optimal)
        self.assertEqual(r.explored_states,1)
        r2 = plan(p,0,state_cap=2)
        self.assertTrue(r2.optimal)
        self.assertEqual(r2.explored_states,2)

    def test_opaque_failure(self):
        p = Problem.from_matrix({"q":{"a":{"1", "opaque"}, "b":{"2", "opaque"}}}, {"q":1})
        r = plan(p, 1)
        self.assertTrue(r.optimal)
        self.assertEqual((r.root.query_id, r.root.worst_residual), (None, 2))

    def test_target_metric(self):
        p = Problem.from_matrix({"q":{"a":{"1"}, "b":{"1"}, "c":{"2"}}}, {"q":1}, {"a":"x","b":"x","c":"y"})
        self.assertEqual(plan(p, 0).root.worst_residual, 2)
        r = plan(p, 1)
        self.assertEqual(r.root.worst_residual, 0)
        self.assertEqual(r.root.query_id, "q")

    def test_cap_fallback_truthful(self):
        r = plan(self.example, 20, state_cap=1)
        self.assertFalse(r.optimal)
        self.assertEqual(r.status, "CAP_EXCEEDED_ONE_STEP_GREEDY")
        self.assertEqual((r.root.query_id, r.root.worst_residual, r.root.worst_cost), ("A",4,10))

    def test_depth_cap_stops_before_query(self):
        matrix = binary_matrix({"q1":{"a","b"},"q2":{"a","c"}}, ("a","b","c","d"))
        p = Problem.from_matrix(matrix, {"q1":1,"q2":1})
        def depth(node):
            return 0 if node.query_id is None else 1 + max(depth(child) for _,child in node.branches)
        exact = plan(p, 2, depth_cap=1)
        self.assertFalse(exact.optimal)
        self.assertEqual(exact.status, "CAP_EXCEEDED_ONE_STEP_GREEDY")
        self.assertEqual((depth(exact.root), exact.root.worst_residual), (1, 2))
        greedy = greedy_plan(p, 2, depth_cap=1)
        self.assertEqual(greedy.status, "GREEDY_TRUNCATED")
        self.assertEqual((depth(greedy.root), greedy.root.worst_residual), (1, 2))
        # Cap does not cause a false truncation when no further query is needed.
        exact_terminal = plan(p, 1, depth_cap=1)
        self.assertTrue(exact_terminal.optimal)
        self.assertEqual(depth(exact_terminal.root), 1)
        self.assertEqual(greedy_plan(p, 1, depth_cap=1).status, "GREEDY_BASELINE")

    def test_frozen_inputs(self):
        matrix = {"q":{"a":{"1"}, "b":{"2"}}}
        p = Problem.from_matrix(matrix, {"q":1})
        matrix["q"]["a"].add("2")
        self.assertEqual(plan(p, 1).root.worst_residual, 1)

    def test_input_guards_and_empty_query_set(self):
        with self.assertRaises(ValueError):
            plan(self.example, True)
        with self.assertRaises(ValueError):
            Problem.from_matrix({"q":{"a":set()}},{"q":1})
        with self.assertRaises(ValueError):
            Problem.from_matrix({"q":{"a":{"yes"}}},{"q":0})
        with self.assertRaises(ValueError):
            plan(self.example, 3, worlds=[])
        with self.assertRaises(ValueError):
            Problem.from_matrix({"q":{"a":{"yes"}}},{"q":True})
        self.assertEqual(plan(Problem(("W1","W2"), ()), 99).root.worst_residual, 2)

    def test_lexical_tie(self):
        p=Problem.from_matrix({"z":{"a":{"1"},"b":{"2"}},"a":{"a":{"1"},"b":{"2"}}},{"z":1,"a":1})
        self.assertEqual(plan(p,1).root.query_id,"a")

    def test_budget_not_exceeded_and_policy_valid(self):
        def walk(node, available, remaining):
            if node.query_id is None:
                self.assertEqual(node.worst_cost, 0)
                return
            query = next(q for q in self.example.queries if q.query_id == node.query_id)
            self.assertIn(query.query_id, available)
            self.assertLessEqual(query.cost, remaining)
            expected = {}
            for w in node.worlds:
                for o in query.rows[self.example.worlds.index(w)]:
                    expected.setdefault(o,set()).add(w)
            self.assertEqual(set(expected), {o for o,_ in node.branches})
            for o, child in node.branches:
                self.assertEqual(set(child.worlds), expected[o])
                walk(child, available-{query.query_id}, remaining-query.cost)
        for budget in range(25):
            result=plan(self.example,budget)
            self.assertLessEqual(result.root.worst_cost,budget)
            walk(result.root, {q.query_id for q in self.example.queries},budget)

    def test_exhaustive_set_valued_oracle(self):
        # 3 worlds, 2 queries, 3 nonempty outcome sets per row, 729 matrices,
        # four budgets, both objectives. Strong independent check incl overlap.
        choices=({"0"},{"1"},{"0","1"})
        worlds=("a","b","c")
        for rows in itertools.product(choices,repeat=6):
            matrix = {qid: dict(zip(worlds,rows[i*3:(i+1)*3])) for i,qid in enumerate(("x","y"))}
            for labels in (None, {"a":"p","b":"p","c":"q"}):
                p=Problem.from_matrix(matrix, {"x":1,"y":2},labels)
                for budget in range(4):
                    root = plan(p,budget).root
                    self.assertEqual((root.worst_residual,root.worst_cost),oracle(p,tuple(range(3)),list(p.queries),budget))


if __name__ == "__main__":
    unittest.main()
