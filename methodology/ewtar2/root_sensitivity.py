"""Finite conditional root-withdrawal sensitivity for the EWTAR kernel.

This is an exact robustness measure for *declared provenance-root labels*
under a supplied finite model, not an independence test, probability,
confidence, or evidence that the actual architecture has been recovered.

For a determinate answer q(E), enumerate subsets R of active, admitted
root labels. Reassess E with an explicit sticky RootWithdrawal for every r
in R. Return all minimum-cardinality subsets whose answer differs from
q(E); UNKNOWN counts as a change. For an initially indeterminate,
contested, inconsistent, or open model no such claim robustness is measured.
Distinct labels need not be statistically independent: root grouping must
be independently established upstream. No inputs or ledger are modified.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Iterable

if __package__:
    from .core import Event, RootWithdrawal, Kernel, TRUE, FALSE
else:
    from core import Event, RootWithdrawal, Kernel, TRUE, FALSE


@dataclass(frozen=True)
class RootSensitivity:
    status: str
    initial_answer: str
    initial_reason: str
    roots: tuple[str, ...]
    minimum_cut: int | None
    cut_sets: tuple[tuple[str, ...], ...]
    evaluations: int
    worst_case_evaluations: int
    conditional: bool = True


def root_sensitivity(
    kernel: Kernel,
    events: Iterable[Event | RootWithdrawal],
    target: str,
    *,
    root_cap: int = 12,
    evaluation_cap: int = 4095,
) -> RootSensitivity:
    """Return exact minimum root cut or explicitly decline above finite caps.

    The initial assessment is not counted in perturbation evaluations.
    Preflight uses the worst-case number of nonempty subsets, not the
    possible early-exit count, so cap behavior is deterministic.
    """
    if type(root_cap) is not int or root_cap < 0:
        raise ValueError("root_cap must be a nonnegative integer")
    if type(evaluation_cap) is not int or evaluation_cap < 0:
        raise ValueError("evaluation_cap must be a nonnegative integer")
    ledger = tuple(events)
    initial = kernel.assess(ledger, target)
    roots = tuple(sorted({g.root for g in initial.groups}))
    worst = (1 << len(roots)) - 1
    base = dict(initial_answer=initial.answer, initial_reason=initial.reason,
                roots=roots, worst_case_evaluations=worst)
    if initial.answer not in (TRUE, FALSE):
        return RootSensitivity("NOT_APPLICABLE", minimum_cut=None,
                               cut_sets=(), evaluations=0, **base)
    if len(roots) > root_cap or worst > evaluation_cap:
        return RootSensitivity("NOT_EVALUATED_CAP", minimum_cut=None,
                               cut_sets=(), evaluations=0, **base)

    reserved = {e.event_id for e in ledger}
    additions = {}
    for i, root in enumerate(roots):
        event_id = f"__root_sensitivity_{i}"
        while event_id in reserved:
            event_id += "_"
        reserved.add(event_id)
        additions[root] = RootWithdrawal(event_id, root, kernel.context)
    evaluations = 0
    for size in range(1, len(roots) + 1):
        changing = []
        for cut in combinations(roots, size):
            result = kernel.assess(ledger + tuple(additions[r] for r in cut), target)
            evaluations += 1
            if result.answer != initial.answer:
                changing.append(cut)
        if changing:
            return RootSensitivity("EXACT", minimum_cut=size,
                                   cut_sets=tuple(changing),
                                   evaluations=evaluations, **base)
    return RootSensitivity("NO_CUT_IN_DECLARED_ROOTS", minimum_cut=None,
                           cut_sets=(), evaluations=evaluations, **base)
