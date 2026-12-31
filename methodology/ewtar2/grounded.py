"""Finite grounded signed Horn closure for EWTAR 2.0.

This is conditional logic over declared, bounded rules and admitted inputs, not
an oracle for hidden architecture. Positive and negative atoms are separate
signed literals. A contradiction is reported as BOTH; there is no explosion,
closed-world negation, negation-as-failure or implicit contraposition.

Scope and time are opaque *exact* keys. The caller must establish their real
applicability, the admission status, the provenance-root equivalence relation,
and each rule's scientific validity. Context-only evidence, uncertain temporal
bounds and unverified assumptions must not be encoded as admitted grounds.
The solver never interprets dates/intervals, probabilistic independence, or
semantic entailment of a source. No claim is automatically promoted.

Every derivation has a nonempty grounded root set. For each literal only the
subset-minimal supporting root sets are retained; they are witnesses, not
independent votes. Root provenance does not assert truth or independence.
Recompute from the complete immutable event history after any withdrawal;
old derived conclusions are never accepted as seeds. Complexity is finite
but exponential in the number of roots (antichain size), with no performance
claim for large rule bases or distributed/online use.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from types import MappingProxyType
from typing import Iterable, Mapping


def _identifier(value: object, label: str) -> None:
    if type(value) is not str or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")


@dataclass(frozen=True, order=True)
class Scope:
    scope: str
    time: str

    def __post_init__(self) -> None:
        _identifier(self.scope, "scope")
        _identifier(self.time, "time")
        if self.scope.strip().upper() in {"UNKNOWN", "UNSPECIFIED", "?"}:
            raise ValueError("use a concrete scope key")
        if self.time.strip().upper() in {"UNKNOWN", "UNSPECIFIED", "?"}:
            raise ValueError("use a concrete time key")


@dataclass(frozen=True, order=True)
class Literal:
    atom: str
    positive: bool = True

    def __post_init__(self) -> None:
        _identifier(self.atom, "atom")
        if type(self.positive) is not bool:
            raise ValueError("literal polarity must be bool")

    def opposite(self) -> Literal:
        return Literal(self.atom, not self.positive)


@dataclass(frozen=True)
class Ground:
    event_id: str
    observation_id: str
    root: str
    literal: Literal
    context: Scope
    admitted: bool = True

    def __post_init__(self) -> None:
        for name in ("event_id", "observation_id", "root"):
            _identifier(getattr(self, name), name)
        if not isinstance(self.literal, Literal) or not isinstance(self.context, Scope):
            raise ValueError("ground requires a Literal and Scope")
        if type(self.admitted) is not bool:
            raise ValueError("admitted must be bool")


@dataclass(frozen=True)
class Withdrawal:
    event_id: str
    observation_id: str
    context: Scope
    admitted: bool = True

    def __post_init__(self) -> None:
        for name in ("event_id", "observation_id"):
            _identifier(getattr(self, name), name)
        if not isinstance(self.context, Scope):
            raise ValueError("withdrawal requires a Scope")
        if type(self.admitted) is not bool:
            raise ValueError("admitted must be bool")


@dataclass(frozen=True)
class Rule:
    rule_id: str
    premises: tuple[Literal, ...]
    conclusion: Literal
    context: Scope
    admitted: bool = True

    def __post_init__(self) -> None:
        _identifier(self.rule_id, "rule_id")
        premises = tuple(self.premises)
        if not premises or any(not isinstance(item, Literal) for item in premises):
            raise ValueError("rules need at least one signed premise and cannot seed closure")
        if not isinstance(self.conclusion, Literal) or not isinstance(self.context, Scope):
            raise ValueError("rule requires a Literal conclusion and Scope")
        if type(self.admitted) is not bool:
            raise ValueError("admitted must be bool")
        # A repeated premise is the same conjunction, not more evidence.
        object.__setattr__(self, "premises", tuple(sorted(set(premises))))


RootSet = frozenset[str]


@dataclass(frozen=True)
class Closure:
    context: Scope
    supports: Mapping[Literal, tuple[RootSet, ...]]
    active_observation_ids: tuple[str, ...]
    ignored_event_ids: tuple[str, ...]
    ignored_rule_ids: tuple[str, ...]

    def provenance(self, literal: Literal) -> tuple[RootSet, ...]:
        """Subset-minimal provenance root witnesses for this signed literal."""
        return self.supports.get(literal, ())

    def status(self, atom: str) -> str:
        """Four-valued status of a positive atom in this declared closure."""
        yes, no = bool(self.provenance(Literal(atom))), bool(self.provenance(Literal(atom, False)))
        if yes and no:
            return "BOTH"
        if yes:
            return "TRUE"
        if no:
            return "FALSE"
        return "UNKNOWN"


def _add_support(target: set[RootSet], witness: RootSet) -> bool:
    """Insert only a new subset-minimal support."""
    if not witness:
        raise AssertionError("ungrounded witness")
    if any(old <= witness for old in target):
        return False
    target.difference_update({old for old in target if witness < old})
    target.add(witness)
    return True


def derive(
    context: Scope,
    events: Iterable[Ground | Withdrawal],
    rules: Iterable[Rule],
) -> Closure:
    """Least signed Horn fixed point recomputed from active admitted grounds.

    ADDs are immutable, with globally unique event IDs and observation IDs.
    A WITHDRAW must name an earlier observation in the exact original scope.
    A valid admitted withdrawal remains effective (no implicit revival).
    Its target may be a nonadmitted ground, which never contributed anyway.
    Unadmitted withdrawals are recorded but do not modify active grounds.
    Reassert a revised observation with a new observation ID. Malformed
    event histories and duplicate rule IDs are rejected, not silently merged.
    """
    if not isinstance(context, Scope):
        raise ValueError("derive requires a Scope")
    event_ids: set[str] = set()
    observations: dict[str, Ground] = {}
    withdrawn: set[str] = set()
    ignored_events: list[str] = []
    for event in events:
        if not isinstance(event, (Ground, Withdrawal)):
            raise ValueError("invalid event")
        if event.event_id in event_ids:
            raise ValueError(f"duplicate event ID: {event.event_id}")
        event_ids.add(event.event_id)
        if isinstance(event, Ground):
            if event.observation_id in observations:
                raise ValueError(f"duplicate observation ID: {event.observation_id}")
            observations[event.observation_id] = event
        else:
            ground = observations.get(event.observation_id)
            if ground is None:
                raise ValueError(f"withdrawal must refer to an earlier observation: {event.observation_id}")
            if event.context != ground.context:
                raise ValueError("withdrawal scope does not match the ground")
            if event.admitted:
                withdrawn.add(event.observation_id)
        if not event.admitted or event.context != context:
            ignored_events.append(event.event_id)

    active = tuple(
        ground for oid, ground in observations.items()
        if ground.admitted and ground.context == context and oid not in withdrawn
    )
    support: dict[Literal, set[RootSet]] = {}
    for ground in active:
        _add_support(support.setdefault(ground.literal, set()), frozenset({ground.root}))

    rule_ids: set[str] = set()
    applicable: list[Rule] = []
    ignored_rules: list[str] = []
    for rule in rules:
        if not isinstance(rule, Rule):
            raise ValueError("invalid rule")
        if rule.rule_id in rule_ids:
            raise ValueError(f"duplicate rule ID: {rule.rule_id}")
        rule_ids.add(rule.rule_id)
        if rule.admitted and rule.context == context:
            applicable.append(rule)
        else:
            ignored_rules.append(rule.rule_id)

    # A finite monotone iteration over upward-closed support families. We
    # maintain minimal supports; adding a smaller witness can remove supersets
    # from that representation without removing logical support.
    changed = True
    while changed:
        changed = False
        for rule in applicable:
            # Snapshot premise antichains to avoid modifying sets mid-iteration
            # when a rule's conclusion is also one of its premises.
            choices = tuple(tuple(support.get(premise, ())) for premise in rule.premises)
            if any(not choice for choice in choices):
                continue
            target = support.setdefault(rule.conclusion, set())
            for roots in product(*choices):
                witness = frozenset().union(*roots)
                changed |= _add_support(target, witness)

    canonical = {
        literal: tuple(sorted(witnesses, key=lambda group: (len(group), tuple(sorted(group)))))
        for literal, witnesses in sorted(support.items())
        if witnesses
    }
    return Closure(
        context,
        MappingProxyType(canonical),
        tuple(sorted(ground.observation_id for ground in active)),
        tuple(sorted(ignored_events)),
        tuple(sorted(ignored_rules)),
    )
