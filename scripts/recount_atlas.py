"""Alternative finite derivations for three examples, without running the JS models."""
from itertools import permutations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def supports():
    # For F(X) = seeds union successors(X), enumerate ALL fixed sets.
    # Their intersection is the least fixed point. After removing a seed,
    # the old closure is pre-fixed. The union of fixed points below that
    # closure is the greatest fixed point reachable by descending iteration.
    arcs = list(permutations(range(4), 2))
    total = false = 0
    for graph in range(1 << len(arcs)):
        fixed = [[] for _ in range(16)]
        for subset in range(16):
            image = 0
            for k, (a, b) in enumerate(arcs):
                if graph >> k & 1 and subset >> a & 1:
                    image |= 1 << b
            if image & ~subset:
                continue
            # S | image == subset iff subset - image <= S <= subset.
            for seed in range(16):
                if seed | image == subset:
                    fixed[seed].append(subset)
        least = []
        for candidates in fixed:
            bottom = 15
            for x in candidates:
                bottom &= x
            assert bottom in candidates
            least.append(bottom)
        for seed, old in enumerate(least):
            for bit in (1, 2, 4, 8):
                if not bit & seed:
                    continue
                remaining = seed ^ bit
                greatest = 0
                for x in fixed[remaining]:
                    if not x & ~old:
                        greatest |= x
                assert greatest in fixed[remaining]
                false += greatest != least[remaining]
                total += 1
    return [total, false]


def schedules():
    # Both proposals are computed before the first commit. A unit can be
    # disabled only if both were active. Under atomic snapshot validation
    # the second proposal can proceed only if the entire read is unchanged.
    errors = [0, 0]
    count = 0
    for initial in ({0}, {1}, {0, 1}):
        for order in permutations((0, 1)):
            count += 1
            proposals = order if len(initial) == 2 else ()
            for i, check_both in enumerate((False, True)):
                active = initial.copy()
                for actor in proposals:
                    read = {0, 1} if check_both else {actor}
                    if (active & read) == (initial & read):
                        active.remove(actor)
                errors[i] += not active
    return [count, *errors]


def timestamps():
    # Count cutoffs in [received, committed) by interval length.
    pairs = [(r, c) for r, c in product(range(4), repeat=2) if r <= c]
    return [4 * len(pairs), sum(c - r for r, c in pairs)]


if __name__ == '__main__':
    actual = dict(epistemic=supports(), readset=schedules(), normalization=timestamps())
    replay = json.loads((ROOT / 'evidence/model-replay-local.json').read_text())
    results = {r['name']: r['output'] for r in replay['results']}
    e, r, t = results['epistemic'], results['readset'], results['normalization']['time']
    recorded = dict(epistemic=[e['retractions'], e['cyclicFalseSupport']],
                    readset=[r[0]['schedules'], r[0]['violations'], r[1]['violations']],
                    normalization=[t['cases'], t['unsafeRetrievedOnly']])
    if actual != recorded:
        raise ValueError((actual, recorded))
    print(json.dumps({'status': 'PASS', 'counts': actual, 'scope': 'local cross-check only'}))
