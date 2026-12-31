"""Finite, robust evidence-acquisition planning (civilian/synthetic models).

No probabilities, inference about hidden implementations, or source fetching.
World IDs and query outcomes are symbolic; every world must supply a nonempty
set of possible outcomes for each query. Include an explicit common opaque or
failure outcome where appropriate; it provides no guaranteed information.
Each query is consumed at most once in a branch and costs positive integer units.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Iterable, Mapping


@dataclass(frozen=True)
class Query:
    query_id: str
    cost: int
    # Canonical row order is the order of Problem.worlds.
    rows: tuple[frozenset[str], ...]


@dataclass(frozen=True)
class Problem:
    worlds: tuple[str, ...]
    queries: tuple[Query, ...]
    # None selects number of surviving worlds as the ambiguity metric.
    # Otherwise use number of unordered pairs with different target labels.
    target_labels: tuple[str, ...] | None = None

    @classmethod
    def from_matrix(
        cls,
        matrix: Mapping[str, Mapping[str, Iterable[str]]],
        costs: Mapping[str, int],
        target_labels: Mapping[str, str] | None = None,
    ) -> "Problem":
        """matrix[query_id][world_id] = set of possible outcome labels.

        An explicit unknown row must contain all applicable outcome labels,
        not an empty set. All queries must cover the same declared world set.
        """
        if not matrix or not costs or set(matrix) != set(costs):
            raise ValueError("matrix and costs must have the same nonempty query IDs")
        if any(not isinstance(q, str) or not q for q in matrix):
            raise ValueError("query IDs must be nonempty strings")
        world_ids = tuple(next(iter(matrix.values())))
        if not world_ids or any(not isinstance(w, str) or not w for w in world_ids):
            raise ValueError("world IDs must be nonempty strings")
        worlds = tuple(sorted(world_ids))
        queries = []
        for qid, rows in sorted(matrix.items()):
            if set(rows) != set(worlds):
                raise ValueError("every query must cover exactly the declared worlds")
            cost = costs[qid]
            if type(cost) is not int or cost <= 0:
                raise ValueError("query cost must be a positive integer")
            frozen = []
            for wid in worlds:
                outcomes = rows[wid]
                if isinstance(outcomes, str):
                    raise ValueError("outcome row must be an iterable of labels, not a string")
                opts = frozenset(outcomes)
                if not opts or any(not isinstance(o, str) or not o for o in opts):
                    raise ValueError("each row needs nonempty string outcome labels")
                frozen.append(opts)
            queries.append(Query(qid, cost, tuple(frozen)))
        labels = None
        if target_labels is not None:
            if set(target_labels) != set(worlds):
                raise ValueError("target labels must cover all declared worlds")
            labels = tuple(target_labels[w] for w in worlds)
            if any(not isinstance(label, str) or not label for label in labels):
                raise ValueError("target labels must be nonempty strings")
        return cls(worlds, tuple(queries), labels)


@dataclass(frozen=True)
class PlanNode:
    worlds: tuple[str, ...]
    # Terminal leaf if query_id is None.
    query_id: str | None
    branches: tuple[tuple[str, "PlanNode"], ...]
    worst_residual: int
    worst_cost: int


@dataclass(frozen=True)
class Plan:
    root: PlanNode
    optimal: bool
    status: str
    explored_states: int


class _StateCap(Exception):
    pass


def _validate(problem: Problem, budget: int, state_cap: int) -> None:
    if type(budget) is not int or budget < 0:
        raise ValueError("budget must be a nonnegative integer")
    if type(state_cap) is not int or state_cap < 1:
        raise ValueError("state_cap must be a positive integer")
    if (
        not isinstance(problem.worlds, tuple)
        or not problem.worlds
        or len(set(problem.worlds)) != len(problem.worlds)
        or any(not isinstance(w, str) or not w for w in problem.worlds)
    ):
        raise ValueError("world IDs must be an immutable tuple of distinct nonempty strings")
    if not isinstance(problem.queries, tuple):
        raise ValueError("queries must be an immutable tuple")
    ids = set()
    for q in problem.queries:
        if not isinstance(q, Query) or not isinstance(q.query_id, str) or not q.query_id or q.query_id in ids:
            raise ValueError("queries need distinct nonempty IDs")
        ids.add(q.query_id)
        if type(q.cost) is not int or q.cost <= 0:
            raise ValueError("query cost must be a positive integer")
        if not isinstance(q.rows, tuple) or len(q.rows) != len(problem.worlds):
            raise ValueError("query rows must cover all worlds")
        if any(not isinstance(r, frozenset) or not r or any(not isinstance(o, str) or not o for o in r) for r in q.rows):
            raise ValueError("query outcome rows must be nonempty frozensets of strings")
    if problem.target_labels is not None and (
        not isinstance(problem.target_labels, tuple)
        or len(problem.target_labels) != len(problem.worlds)
        or any(not isinstance(x, str) or not x for x in problem.target_labels)
    ):
        raise ValueError("target labels must be an immutable tuple covering all worlds")


def _indices(problem: Problem, worlds: Iterable[str] | None) -> tuple[int, ...]:
    if worlds is None:
        return tuple(range(len(problem.worlds)))
    selected = tuple(worlds)
    if not selected or len(selected) != len(set(selected)) or not set(selected) <= set(problem.worlds):
        raise ValueError("selected worlds must be a nonempty distinct subset")
    wanted = set(selected)
    return tuple(i for i, w in enumerate(problem.worlds) if w in wanted)


def _residual(problem: Problem, state: tuple[int, ...]) -> int:
    if problem.target_labels is None:
        return len(state)
    labels = problem.target_labels
    return sum(labels[i] != labels[j] for n, i in enumerate(state) for j in state[n+1:])


def _parts(query: Query, state: tuple[int, ...]) -> tuple[tuple[str, tuple[int, ...]], ...]:
    labels = sorted(set().union(*(query.rows[i] for i in state)))
    return tuple((o, tuple(i for i in state if o in query.rows[i])) for o in labels)


def _leaf(problem: Problem, state: tuple[int, ...]) -> PlanNode:
    return PlanNode(tuple(problem.worlds[i] for i in state), None, (), _residual(problem, state), 0)


def _node(
    problem: Problem, state: tuple[int, ...], query: Query,
    branches: tuple[tuple[str, PlanNode], ...],
) -> PlanNode:
    return PlanNode(
        tuple(problem.worlds[i] for i in state), query.query_id, branches,
        max(child.worst_residual for _, child in branches),
        query.cost + max(child.worst_cost for _, child in branches),
    )


def _greedy_choice(
    problem: Problem, state: tuple[int, ...], remaining: tuple[int, ...], budget: int,
) -> tuple[int, tuple[tuple[str, tuple[int, ...]], ...]] | None:
    candidates = []
    current = _residual(problem, state)
    for qi in remaining:
        q = problem.queries[qi]
        if q.cost > budget:
            continue
        parts = _parts(q, state)
        gain = current - max(_residual(problem, subset) for _, subset in parts)
        if gain > 0:
            candidates.append((-Fraction(gain, q.cost), q.cost, q.query_id, qi, parts))
    if not candidates:
        return None
    _, _, _, qi, parts = min(candidates)
    return qi, parts


def _one_step(
    problem: Problem, state: tuple[int, ...], remaining: tuple[int, ...], budget: int,
) -> PlanNode:
    selected = _greedy_choice(problem, state, remaining, budget)
    if selected is None:
        return _leaf(problem, state)
    qi, parts = selected
    q = problem.queries[qi]
    return _node(problem, state, q, tuple((o, _leaf(problem, sub)) for o, sub in parts))


def plan(
    problem: Problem, budget: int, *, worlds: Iterable[str] | None = None,
    state_cap: int = 100_000, depth_cap: int = 100,
) -> Plan:
    """Lexicographic minimax: globally minimize worst residual, then cost.

    First compute V(S,Q,b)=min(D(S), min affordable q max_y V(S∩O_q^-1(y),
    Q minus {q}, b-c_q)). Let v=V(initial state, Q, budget). Then compute
    minimal worst-case cost C_v(S,Q,b) to meet residual <= v on every
    terminal branch, with the *same* threshold v at every subtree.
    In particular, if D(S)<=v, STOP costs zero, even if a query could
    improve that branch's residual beneath v. Ties in C_v select the
    lexical query ID. This is a global two-phase objective, not locally
    optimizing each child's residual before minimizing its cost.

    Exact only for the finite declared matrix. A single state cap covers
    both phases. If state/depth cap interrupts search, return a valid
    one-step policy explicitly labelled nonoptimal; its realized worst
    residual and cost remain exact for that fallback policy.
    """
    _validate(problem, budget, state_cap)
    if type(depth_cap) is not int or not 1 <= depth_cap <= 100:
        raise ValueError("depth_cap must be in [1,100]")
    state = _indices(problem, worlds)
    remaining = tuple(sorted(range(len(problem.queries)), key=lambda i: problem.queries[i].query_id))
    explored = 0

    def enter() -> None:
        nonlocal explored
        if explored >= state_cap:
            raise _StateCap
        explored += 1

    def affordable_splits(s: tuple[int, ...], r: tuple[int, ...], b: int):
        for qi in r:
            q = problem.queries[qi]
            if q.cost > b:
                continue
            parts = _parts(q, s)
            # If one possible outcome preserves the complete set of worlds,
            # an adversary can always select it. Skipping this query is safe
            # for worst-case residual and cost under the declared model.
            if any(sub == s for _, sub in parts):
                continue
            if len(remaining) - len(r) >= depth_cap:
                raise _StateCap
            yield q, parts, tuple(j for j in r if j != qi)

    @lru_cache(maxsize=None)
    def residual_value(s: tuple[int, ...], r: tuple[int, ...], b: int) -> int:
        enter()
        best = _residual(problem, s)
        lower_bound = 1 if problem.target_labels is None else 0
        if best <= lower_bound:
            return best
        for q, parts, next_r in affordable_splits(s, r, b):
            candidate = max(residual_value(sub, next_r, b-q.cost) for _, sub in parts)
            best = min(best, candidate)
            if best == lower_bound:
                break
        return best

    @lru_cache(maxsize=None)
    def threshold_policy(s: tuple[int, ...], r: tuple[int, ...], b: int, v: int) -> PlanNode | None:
        enter()
        if _residual(problem, s) <= v:
            return _leaf(problem, s)
        best = None
        for q, parts, next_r in affordable_splits(s, r, b):
            # Cost of q alone exceeds or ties a feasible best policy. Since
            # candidates are examined in lexical ID order and all costs
            # are positive, it cannot improve cost or the root ID tie-break.
            if best is not None and q.cost >= best.worst_cost:
                continue
            children = []
            for outcome, sub in parts:
                child = threshold_policy(sub, next_r, b-q.cost, v)
                if child is None:
                    break
                children.append((outcome, child))
            if len(children) != len(parts):
                continue
            candidate = _node(problem, s, q, tuple(children))
            if best is None or (candidate.worst_cost, candidate.query_id or "") < (best.worst_cost, best.query_id or ""):
                best = candidate
        return best

    try:
        optimum = residual_value(state, remaining, budget)
        root = threshold_policy(state, remaining, budget, optimum)
        if root is None or root.worst_residual != optimum:
            raise RuntimeError("internal inconsistency in exact threshold reconstruction")
        return Plan(root, True, "EXACT_MINIMAX", explored)
    except _StateCap:
        return Plan(_one_step(problem, state, remaining, budget), False, "CAP_EXCEEDED_ONE_STEP_GREEDY", explored)
    finally:
        residual_value.cache_clear()
        threshold_policy.cache_clear()


def greedy_plan(
    problem: Problem, budget: int, *, worlds: Iterable[str] | None = None,
    state_cap: int = 100_000, depth_cap: int = 100,
) -> Plan:
    """Strong simple baseline: recursively maximize worst-case immediate
    reduction per unit cost. Identical matrix, budget and residual objective.
    Stops if no immediately positive gain; explicitly truncates at cap.
    """
    _validate(problem, budget, state_cap)
    if type(depth_cap) is not int or not 1 <= depth_cap <= 100:
        raise ValueError("depth_cap must be in [1,100]")
    state = _indices(problem, worlds)
    remaining = tuple(sorted(range(len(problem.queries)), key=lambda i: problem.queries[i].query_id))
    explored = 0
    truncated = False
    @lru_cache(maxsize=None)
    def visit(s: tuple[int, ...], r: tuple[int, ...], b: int) -> PlanNode:
        nonlocal explored, truncated
        if explored >= state_cap:
            truncated = True
            return _leaf(problem, s)
        explored += 1
        selection = _greedy_choice(problem, s, r, b)
        if selection is None:
            return _leaf(problem, s)
        if len(remaining) - len(r) >= depth_cap:
            truncated = True
            return _leaf(problem, s)
        qi, parts = selection
        q = problem.queries[qi]
        next_r = tuple(j for j in r if j != qi)
        return _node(problem, s, q, tuple((o, visit(sub, next_r, b-q.cost)) for o, sub in parts))
    try:
        root = visit(state, remaining, budget)
        return Plan(root, False, "GREEDY_TRUNCATED" if truncated else "GREEDY_BASELINE", explored)
    finally:
        visit.cache_clear()
