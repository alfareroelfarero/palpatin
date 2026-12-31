"""EWTAR 2.0 finite reconstruction kernel (experimental, standard library only).

API:
  Context(scope, time)                 # exact, caller-witnessed identifiers
  World(name, outcomes, properties, other=False)
  Query(name, outcomes, cost, unavailable_outcomes=())
                                     # unavailable labels are universally compatible
  Event(event_id, observation_id, root, query, outcome, context,
        admitted=True, kind="ADD")     # outcome=None means opaque;
                                     # WITHDRAW refers to previous ADD, outcome=None
  RootWithdrawal(event_id, root, context, admitted=True)
                                     # revokes all observations from exact root/context,
                                     # including aliases; sticky for this ledger
  Kernel(worlds, queries, context, closed_set=False)
  Kernel.assess(events, target) -> Assessment
  Kernel.select(events, target, budget, strategy="minimax",
                attempted=(), *, exact_goal="target_gated_world_count")
                -> Selection | ExactSelection | None

World.outcomes maps query IDs to nonempty sets of possible readable values;
absent/None means no constraint. World.properties maps target IDs to bool/None;
absent/None means unresolved. World.other is an entirely unconstrained open
alternative, automatically inserted unless the caller explicitly declares a
closed finite model. Every Assessment is conditional on the supplied model;
Assessment.closed_set distinguishes the declared completeness assumption. No
conclusion in a closed model is a real-world guarantee. A unanimous closed
catalogue before any observation is model entailment, not new evidence.

Admissions, scope/time equality, and provenance roots are supplied by the
caller; this kernel cannot verify their real-world semantics. It never uses
frequency as likelihood. Opaque/unread evidence is not a negative observation.
If admitted value reports for a query disagree, quarantine that entire query
and mark the assessment UNKNOWN, even when nondeterministic models could
explain the disagreement. Individual WITHDRAW events remove only the named
observation, not its aliases. RootWithdrawal is a distinct, sticky revocation
of the exact root in the exact context; adding a new alias cannot bypass it.
Both forms recompute from active events. Root re-admission requires a separately
reviewed revised ledger/model and is not implemented.

The one-step query policy maximizes worst-case target ambiguity reduction per
unit cost, then worst-case survivor-count reduction per unit cost. It is
conditional on acquiring a declared readable outcome and the given model;
it is not a globally optimal sequential policy nor a probabilistic forecast.
A no-result acquisition costs budget externally but creates no evidence.
Declared unavailable labels are always compatible with every world and are
never admitted constraints. A scoped admitted ADD consumes its query for
subsequent planning even when the outcome is unavailable, opaque or withdrawn.
The exact strategy delegates to the finite lookahead planner with survivor
count as its explicitly declared objective and reports exact/capped status
and the contingent policy. Its guarantees are conditional on that finite
model, declared outcome alphabet (including any declared nonresponse), budget,
and execution of the returned policy tree without a fresh optimization.
The default exact_goal ("target_gated_world_count") preserves the original
Boolean-answer gate at each API invocation: an already determinate target
returns no new policy. "survey_world_count" explicitly removes that gate,
but still abstains/stops for contested or inconsistent evidence. Both modes
optimize world count when planning; neither is a target-pair optimizer.
Follow the selected policy's outcome branches to preserve its global residual
and cost bounds. Calling select again is a new plan with its own bounds; it
does not inherit the previous global threshold, or promise the previous cost.
The raw comparator uses the same reasoner and chooses the cheapest unattempted
query (then lexical name) without computing information value.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from fractions import Fraction
import json
import math
from pathlib import Path
import sys
from types import MappingProxyType
from typing import Iterable, Mapping, Sequence

if __package__:
    from .temporal import validate_concrete_key
else:
    from temporal import validate_concrete_key


UNKNOWN = "UNKNOWN"
TRUE = "TRUE"
FALSE = "FALSE"
_OTHER = "__other__"


def _id(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")
    return value


def _alphabet(values: Iterable[str], label: str) -> tuple[str, ...]:
    if isinstance(values, (str, bytes)):
        raise ValueError(f"{label} must be a collection of outcomes")
    try:
        vs = tuple(_id(x, label) for x in values)
    except TypeError as exc:
        raise ValueError(f"{label} must be iterable") from exc
    if not vs or len(set(vs)) != len(vs):
        raise ValueError(f"{label} must be nonempty and contain unique strings")
    return tuple(sorted(vs))


@dataclass(frozen=True)
class Context:
    scope: str
    time: str

    def __post_init__(self):
        validate_concrete_key(self.scope, "scope")
        validate_concrete_key(self.time, "time")


@dataclass(frozen=True)
class Query:
    name: str
    outcomes: tuple[str, ...]
    cost: int
    unavailable_outcomes: tuple[str, ...] = ()

    def __post_init__(self):
        _id(self.name, "query name")
        object.__setattr__(self, "outcomes", _alphabet(self.outcomes, "query alphabet"))
        if type(self.cost) is not int or self.cost <= 0:
            raise ValueError("query cost must be a positive integer")
        if isinstance(self.unavailable_outcomes, (str, bytes)):
            raise ValueError("unavailable_outcomes must be a collection")
        unavailable = tuple(self.unavailable_outcomes)
        if unavailable:
            unavailable = _alphabet(unavailable, "unavailable outcomes")
        if not set(unavailable) <= set(self.outcomes):
            raise ValueError("unavailable outcomes must be in the declared query alphabet")
        object.__setattr__(self, "unavailable_outcomes", unavailable)


@dataclass(frozen=True)
class World:
    name: str
    outcomes: Mapping[str, frozenset[str] | None]
    properties: Mapping[str, bool | None]
    other: bool = False

    def __post_init__(self):
        _id(self.name, "world name")
        if type(self.other) is not bool:
            raise ValueError("world.other must be boolean")
        if not isinstance(self.outcomes, Mapping) or not isinstance(self.properties, Mapping):
            raise ValueError("world outcomes/properties must be mappings")
        observations = {
            _id(k, "world query id"): (
                None if v is None else frozenset(_alphabet(v, f"outcomes for {k}"))
            )
            for k, v in self.outcomes.items()
        }
        props = {}
        for k, v in self.properties.items():
            _id(k, "target id")
            if v is not None and type(v) is not bool:
                raise ValueError("property value must be boolean or None")
            props[k] = v
        if self.other and (
            any(v is not None for v in observations.values())
            or any(v is not None for v in props.values())
        ):
            raise ValueError("other world must be completely unconstrained")
        object.__setattr__(self, "outcomes", MappingProxyType(observations))
        object.__setattr__(self, "properties", MappingProxyType(props))


@dataclass(frozen=True)
class Event:
    event_id: str
    observation_id: str
    root: str
    query: str
    outcome: str | None
    context: Context
    admitted: bool = True
    kind: str = "ADD"

    def __post_init__(self):
        for attr in ("event_id", "observation_id", "root", "query"):
            _id(getattr(self, attr), attr)
        if not isinstance(self.context, Context):
            raise ValueError("event.context must be Context")
        if type(self.admitted) is not bool:
            raise ValueError("event.admitted must be boolean")
        if self.kind not in ("ADD", "WITHDRAW"):
            raise ValueError("event.kind must be ADD or WITHDRAW")
        if self.outcome is not None:
            _id(self.outcome, "event outcome")
        if self.kind == "WITHDRAW" and self.outcome is not None:
            raise ValueError("WITHDRAW must not carry a replacement outcome")


@dataclass(frozen=True)
class RootWithdrawal:
    event_id: str
    root: str
    context: Context
    admitted: bool = True

    def __post_init__(self):
        _id(self.event_id, "event_id")
        _id(self.root, "root")
        if not isinstance(self.context, Context) or type(self.admitted) is not bool:
            raise ValueError("root withdrawal context/admission has invalid type")


@dataclass(frozen=True)
class EvidenceGroup:
    root: str
    query: str
    values: tuple[str, ...]
    observation_ids: tuple[str, ...]


@dataclass(frozen=True)
class Assessment:
    target: str
    answer: str
    reason: str
    conditional: bool
    closed_set: bool
    survivors: tuple[str, ...]
    conflicts: tuple[str, ...]
    groups: tuple[EvidenceGroup, ...]
    ignored: tuple[tuple[str, str], ...]
    withdrawals: tuple[str, ...]
    root_withdrawals: tuple[str, ...]


@dataclass(frozen=True)
class Selection:
    query: str
    cost: int
    strategy: str
    worst_property_ambiguity: int
    worst_world_count: int
    property_gain: int
    world_gain: int
    outcomes: tuple[tuple[str, int, int], ...]
    # tuple rows: outcome, possible target values (1 or 2), survivors


@dataclass(frozen=True)
class ExactSelection:
    query: str | None
    cost: int
    strategy: str
    status: str
    optimal: bool | None
    explored_states: int
    objective: str
    worst_residual: int | None
    worst_cost: int | None
    policy: object | None
    # True means the model explicitly allowed a universal nonresponse for every
    # remaining query. Otherwise guarantee is conditional on declared outcomes.
    all_remaining_queries_allow_nonresponse: bool
    # Gate applies only when this call is made; the returned contingent policy
    # is optimized for the declared world-count objective.
    goal: str
    # CURRENT_STATE_NOT_PLANNED reports current residual and zero new cost,
    # not an optimized future promise. RETURNED_POLICY_ONLY binds bounds to
    # following the returned tree exactly, including its STOP nodes.
    bounds_scope: str
    replan_inherits_bounds: bool = False


@dataclass(frozen=True, init=False)
class Kernel:
    """Immutable model configuration. Evaluation is cold and deterministic."""

    worlds: Mapping[str, World]
    queries: Mapping[str, Query]
    context: Context
    closed_set: bool

    def __init__(
        self,
        worlds: Sequence[World],
        queries: Sequence[Query],
        context: Context,
        closed_set: bool = False,
    ):
        if not isinstance(context, Context) or type(closed_set) is not bool:
            raise ValueError("context/closed_set have invalid types")
        if not worlds:
            raise ValueError("at least one declared world required")
        if any(not isinstance(w, World) for w in worlds):
            raise ValueError("worlds must contain World")
        if any(not isinstance(q, Query) for q in queries):
            raise ValueError("queries must contain Query")
        qmap = {q.name: q for q in queries}
        if len(qmap) != len(queries):
            raise ValueError("duplicate query name")
        wmap = {w.name: w for w in worlds}
        if len(wmap) != len(worlds):
            raise ValueError("duplicate world name")
        others = [w for w in worlds if w.other]
        if len(others) > 1 or (closed_set and others):
            raise ValueError("declare either a closed model or one open other world")
        if not closed_set and not others:
            if _OTHER in wmap:
                raise ValueError("reserved implicit other world name collision")
            wmap[_OTHER] = World(_OTHER, {}, {}, other=True)
        for w in wmap.values():
            for query, vals in w.outcomes.items():
                if query not in qmap:
                    raise ValueError(f"unknown predicted query: {query}")
                if vals is not None and not vals <= frozenset(qmap[query].outcomes):
                    raise ValueError(f"world {w.name} predicts out-of-alphabet outcome")
        object.__setattr__(self, "worlds", MappingProxyType(dict(sorted(wmap.items()))))
        object.__setattr__(self, "queries", MappingProxyType(dict(sorted(qmap.items()))))
        object.__setattr__(self, "context", context)
        object.__setattr__(self, "closed_set", closed_set)

    def _active(self, events: Iterable[Event | RootWithdrawal]):
        event_ids = set()
        added = {}
        withdrawn = set()
        ignored = []
        withdrawals = []
        root_withdrawals = set()
        for e in events:
            if not isinstance(e, (Event, RootWithdrawal)):
                raise ValueError("ledger must contain Event or RootWithdrawal")
            if e.event_id in event_ids:
                raise ValueError("duplicate event ID")
            event_ids.add(e.event_id)
            if isinstance(e, RootWithdrawal):
                if e.context != self.context or not e.admitted:
                    ignored.append((e.event_id, "unadmitted or out-of-scope root withdrawal"))
                else:
                    root_withdrawals.add(e.root)
                continue
            if e.kind == "ADD":
                if e.observation_id in added:
                    raise ValueError("duplicate observation ID")
                added[e.observation_id] = e
                if e.context != self.context:
                    ignored.append((e.event_id, "scope/time mismatch"))
                elif not e.admitted:
                    ignored.append((e.event_id, "unadmitted"))
                elif e.outcome is None:
                    ignored.append((e.event_id, "opaque or no observation"))
                else:
                    if e.query not in self.queries:
                        raise ValueError(f"admitted unknown query {e.query}")
                    if e.outcome not in self.queries[e.query].outcomes:
                        raise ValueError("admitted out-of-alphabet outcome")
                    if e.outcome in self.queries[e.query].unavailable_outcomes:
                        ignored.append((e.event_id, "declared unavailable outcome"))
            else:
                original = added.get(e.observation_id)
                if original is None:
                    raise ValueError("withdrawal must refer to an earlier ADD")
                if (e.root, e.query, e.context) != (
                    original.root, original.query, original.context
                ):
                    raise ValueError("withdrawal metadata must match its ADD")
                if e.context != self.context or not e.admitted:
                    ignored.append((e.event_id, "unadmitted or out-of-scope withdrawal"))
                elif e.observation_id in withdrawn:
                    ignored.append((e.event_id, "already withdrawn"))
                else:
                    withdrawn.add(e.observation_id)
                    withdrawals.append(e.observation_id)
        active = [
            e for obs_id, e in added.items()
            if obs_id not in withdrawn and e.admitted
            and e.context == self.context and e.outcome is not None
            and e.root not in root_withdrawals
            and e.outcome not in self.queries[e.query].unavailable_outcomes
        ]
        for e in added.values():
            if e.context == self.context and e.root in root_withdrawals:
                ignored.append((e.event_id, "root withdrawn"))
        return active, tuple(ignored), tuple(sorted(withdrawals)), tuple(sorted(root_withdrawals))

    def _allows(self, w: World, q: str, outcome: str) -> bool:
        declared = w.outcomes.get(q)
        return (outcome in self.queries[q].unavailable_outcomes
                or declared is None or outcome in declared)

    @staticmethod
    def _possible_values(worlds: Sequence[World], target: str) -> frozenset[bool]:
        values: set[bool] = set()
        for w in worlds:
            value = w.properties.get(target)
            if w.other or value is None:
                values.update((False, True))
            else:
                values.add(value)
        return frozenset(values)

    def assess(self, events: Iterable[Event | RootWithdrawal], target: str) -> Assessment:
        _id(target, "target")
        active, ignored, withdrawals, root_withdrawals = self._active(events)
        grouped = {}
        for e in active:
            grouped.setdefault((e.root, e.query), []).append(e)
        groups = tuple(
            EvidenceGroup(root, q,
                tuple(sorted({e.outcome for e in entries})),
                tuple(sorted(e.observation_id for e in entries)))
            for (root, q), entries in sorted(grouped.items())
        )
        per_query: dict[str, set[str]] = {}
        for g in groups:
            per_query.setdefault(g.query, set()).update(g.values)
        conflicts = tuple(sorted(q for q, values in per_query.items() if len(values) > 1))
        # Conflicts are explicit and quarantined; no arbitrary selection.
        unambiguous = {q: next(iter(values)) for q, values in per_query.items()
                       if len(values) == 1}
        survivors = tuple(
            w for w in self.worlds.values()
            if all(self._allows(w, q, outcome) for q, outcome in unambiguous.items())
        )
        answer = UNKNOWN
        if conflicts:
            reason = "CONTESTED"
        elif not survivors:
            reason = "INCONSISTENT_MODEL"
        elif any(w.other for w in survivors):
            reason = "OPEN_ALTERNATIVE"
        else:
            values = self._possible_values(survivors, target)
            if len(values) == 1:
                reason = "UNANIMOUS_CLOSED_MODEL"
                answer = TRUE if True in values else FALSE
            else:
                reason = "UNDERDETERMINED"
        return Assessment(target, answer, reason, True, self.closed_set,
                          tuple(w.name for w in survivors), conflicts,
                          groups, ignored, withdrawals, root_withdrawals)

    def select(
        self,
        events: Iterable[Event | RootWithdrawal],
        target: str,
        budget: int,
        strategy: str = "minimax",
        attempted: Iterable[str] = (),
        *,
        state_cap: int = 100_000,
        depth_cap: int = 100,
        exact_goal: str = "target_gated_world_count",
    ) -> Selection | ExactSelection | None:
        if type(budget) is not int or budget < 0:
            raise ValueError("budget must be a nonnegative integer")
        if strategy not in ("minimax", "raw", "exact"):
            raise ValueError("strategy must be minimax, raw, or exact")
        if exact_goal not in ("target_gated_world_count", "survey_world_count"):
            raise ValueError("exact_goal must be target_gated_world_count or survey_world_count")
        if strategy != "exact" and exact_goal != "target_gated_world_count":
            raise ValueError("survey_world_count requires strategy exact")
        if isinstance(attempted, (str, bytes)):
            raise ValueError("attempted must be a collection of query names")
        excluded = set(attempted)
        if not excluded <= set(self.queries):
            raise ValueError("attempted contains unknown query")
        ledger = tuple(events)
        assessment = self.assess(ledger, target)
        excluded.update(
            e.query for e in ledger if isinstance(e, Event) and e.kind == "ADD"
            and e.admitted and e.context == self.context and e.query in self.queries
        )
        worlds = tuple(self.worlds[name] for name in assessment.survivors)
        current_ambiguity = len(self._possible_values(worlds, target))
        available = [q for q in self.queries.values()
                     if q.name not in excluded and q.cost <= budget]
        if strategy == "exact":
            return self._exact_selection(
                assessment, worlds, available, budget, state_cap, depth_cap, exact_goal
            )
        if assessment.conflicts or not assessment.survivors or assessment.answer != UNKNOWN:
            return None
        if strategy == "raw" and available:
            # Raw ordering does not compute the scores of rejected alternatives.
            available = [min(available, key=lambda q: (q.cost, q.name))]
        candidates = []
        for q in available:
            branches = []
            for outcome in q.outcomes:
                survivors = tuple(w for w in worlds if self._allows(w, q.name, outcome))
                # Impossible under every declared world -> no branch. The caller
                # must still report such an observation if it occurs; assess will
                # mark inconsistent/open, not fabricate a prediction.
                if survivors:
                    branches.append((outcome,
                                     len(self._possible_values(survivors, target)),
                                     len(survivors)))
            worst_prop = max(row[1] for row in branches)
            worst_count = max(row[2] for row in branches)
            candidates.append(Selection(q.name, q.cost, strategy, worst_prop, worst_count,
                                        current_ambiguity - worst_prop,
                                        len(worlds) - worst_count, tuple(branches)))
        if not candidates:
            return None
        if strategy == "raw":
            return min(candidates, key=lambda x: (x.cost, x.query))
        # A zero-guarantee step is not selected by this conservative policy.
        informative = [c for c in candidates if c.property_gain > 0 or c.world_gain > 0]
        if not informative:
            return None
        return min(informative, key=lambda c: (
            -Fraction(c.property_gain, c.cost),
            -Fraction(c.world_gain, c.cost),
            c.worst_property_ambiguity,
            c.worst_world_count,
            c.cost,
            c.query,
        ))


    def _exact_selection(
        self, assessment: Assessment, worlds: Sequence[World],
        available: Sequence[Query], budget: int, state_cap: int, depth_cap: int,
        goal: str,
    ) -> ExactSelection:
        """Plan with objective survivor-world count; no probabilities or target coercion.

        The Boolean gate concerns only whether to initiate planning in this call.
        To retain the returned policy's global bounds, follow its tree until STOP.
        A replan optimizes the new state and does not inherit the old threshold.
        """
        # Relative import supports a namespace-package import; direct entry point
        # uses the sibling module in the script directory.
        if __package__:
            from .planner import Problem, plan
        else:
            from planner import Problem, plan
        if type(state_cap) is not int or state_cap < 1:
            raise ValueError("state_cap must be a positive integer")
        if type(depth_cap) is not int or not 1 <= depth_cap <= 100:
            raise ValueError("depth_cap must be an integer in [1,100]")
        unavailable = bool(available) and all(q.unavailable_outcomes for q in available)
        target_gate = goal == "target_gated_world_count" and assessment.answer != UNKNOWN
        if assessment.conflicts or not worlds or target_gate:
            return ExactSelection(None, 0, "exact", assessment.reason, None, 0,
                                  "surviving_world_count", len(worlds), 0,
                                  None, unavailable, goal, "CURRENT_STATE_NOT_PLANNED")
        matrix = {
            q.name: {w.name: frozenset(o for o in q.outcomes if self._allows(w, q.name, o))
                     for w in worlds}
            for q in available
        }
        costs = {q.name: q.cost for q in available}
        problem = (Problem.from_matrix(matrix, costs) if matrix
                   else Problem(tuple(w.name for w in worlds), ()))
        result = plan(problem, budget, state_cap=state_cap, depth_cap=depth_cap)
        choice = result.root.query_id
        return ExactSelection(
            choice, costs[choice] if choice is not None else 0,
            "exact", result.status, result.optimal, result.explored_states,
            "surviving_world_count", result.root.worst_residual,
            result.root.worst_cost, result.root, unavailable, goal, "RETURNED_POLICY_ONLY",
        )


def _strict_pairs(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key {key!r}")
        out[key] = value
    return out


def _reject_constant(token):
    raise ValueError(f"nonfinite JSON constant {token!r}")


def _finite_float(token):
    value = float(token)
    if not math.isfinite(value):
        raise ValueError(f"nonfinite JSON number {token!r}")
    return value


def load_packet(text: str):
    """Strict JSON decoder: duplicate object keys and nonfinite numbers rejected."""
    return json.loads(text, object_pairs_hook=_strict_pairs,
                      parse_constant=_reject_constant, parse_float=_finite_float)


def evaluate_packet(packet: Mapping) -> dict:
    """Decode a self-contained JSON packet, evaluate and plan.

    The external packet must explicitly declare admitted (boolean) on each
    event or root withdrawal; no unreviewed admission by omitted default.
    """
    if not isinstance(packet, Mapping):
        raise ValueError("packet must be an object")
    allowed = {"schema_version", "context", "worlds", "queries", "target",
               "closed_set", "events", "budget", "strategy", "attempted",
               "state_cap", "depth_cap", "exact_goal"}
    unexpected = set(packet) - allowed
    if unexpected:
        raise ValueError("unknown packet fields: " + ", ".join(sorted(unexpected)))
    if "schema_version" in packet and packet["schema_version"] != "EWTAR-PACKET/1":
        raise ValueError("unsupported schema_version")
    ctx = Context(**packet["context"])
    kernel = Kernel(
        [World(**w) for w in packet["worlds"]],
        [Query(**q) for q in packet["queries"]],
        ctx,
        closed_set=packet.get("closed_set", False),
    )
    events = []
    for e in packet.get("events", []):
        if not isinstance(e, Mapping) or type(e.get("admitted")) is not bool:
            raise ValueError("packet event requires an explicit admitted boolean")
        fields = {**e, "context": Context(**e["context"])}
        if fields.get("kind") == "WITHDRAW_ROOT":
            del fields["kind"]
            events.append(RootWithdrawal(**fields))
        else:
            events.append(Event(**fields))
    assessment = kernel.assess(events, packet["target"])
    selection = kernel.select(
        events, packet["target"], packet.get("budget", 0),
        packet.get("strategy", "minimax"), packet.get("attempted", ()),
        state_cap=packet.get("state_cap", 100_000), depth_cap=packet.get("depth_cap", 100),
        exact_goal=packet.get("exact_goal", "target_gated_world_count")
    )
    return {"assessment": asdict(assessment),
            "selection": asdict(selection) if selection is not None else None}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("packet", nargs="?", default="-", help="JSON file or - for stdin")
    args = parser.parse_args(argv)
    try:
        packet = load_packet(sys.stdin.read() if args.packet == "-" else
                             Path(args.packet).read_text(encoding="utf-8"))
        print(json.dumps(evaluate_packet(packet), indent=2, sort_keys=True, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"invalid packet: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
