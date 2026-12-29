# Reproduction on 29 December 2026

Frozen 1.7 commit c731ce012bbe3bcaf55b54811ecd8d944d0eeae8; historical cutoff does not date these new model runs. Node v24.24.0 matches prior runtime. Python 3.12.16, Linux x86_64. Run driver captured sequentially 17 model outputs, stderr, status, source SHA256, duration and independent suite output. All 17 passed, all 19 declared hash checks matched, byte-identical suite stdout SHA256 09f83000ef33049dc194010c41b7ef45cdf8a3c8ee4f13ba7e5b22559f0a6904. Suite observed wall time 3.0814395 s, standalone invocations 0.0636–0.4671 s in shared environment; not a benchmark. Exhaustive seed masks are not random seeds; no PRNG observed.

Additional checks:
- Three genuinely separate approaches at n=4: original least-fixed-point/traversal, independent closure/DFS and reverse peeling, lead enumeration of all fixed subsets and cycle characterization. Aggregate results agree. The original does not expose per-case result array; do not claim independent comparison to all historical individual raw cases.
- Representative independence eight full finite graphs count 47,456 states and 215,708 edges *summed across variants*, not unique or real incidents. Stopped mutants are explored until the first detected violation.
- Independent Python tuple-explorer repeats four bounded outputs exactly and adds eight bounded sensitivity configurations.
- Exact rational allocation comparison separates idealized sharing vs exact subset choice.
- Conditional proof corrections and negative witnesses apply to finite models only. See [theorem assumptions](theorem_assumptions.md) and [counterexamples](counterexamples.md).

All seven specialist roles completed their assignments. Actual run logs are in [runs](runs/), supplemental code/results in [supplemental](supplemental/), and original model sources and recorded replay remain unchanged. No verified difference from prior numerical outputs, no vendor implementation inference.
