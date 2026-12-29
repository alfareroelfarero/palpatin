# Palpatine — research results

> **Public-reader boundary:** [Bounded model figure](ATLAS.md#12--bounded-models) and [current reproduction notes](../research/REPRODUCTION.md). The results below are independent finite experiments and are not observations, benchmarks or verification of Palantir's production implementation. Any historical anchors of the private investigation are not independently accessible in this public release.

This is a finite-model research record. Every count below is taken from [Replay 016](../research/unified-core-replay-016.json), with a historical revision unavailable for independent public verification. The result payload is preserved; the current public replay and exact model hashes are the reproducible anchors. The 17 model sources and their original hashes remain unchanged.

## Grounded knowledge

| Quantity | Value |
|---|---:|
| Directed non-self graphs on four signed literals | 4,096 |
| Initial seed-mask cases | 65,536 |
| Single-seed retractions | 131,072 |
| Total oracle comparisons | 196,608 |
| Least-fixed-point / reachability mismatches | 0 |
| Warm-start retraction counterexamples | 17,668 |
| Warm-start counterexample fraction | 13.48% (17,668 / 131,072) |

The finite rule profile permits unary positive rules on signed literals. The candidate uses least-fixed-point iteration; the oracle independently computes reachability. Retraction from a previous fixed point can preserve a larger, unsupported fixed point. The negative control is not a production implementation. No arbitrary nonmonotone inference, probabilistic rules or database behavior is tested.

[Executable model](../research/unified-core-epistemic-model.mjs)

## Other selected experiments

| Model | Scope | Result |
|---|---|---|
| [Typed dependency updates](../research/unified-core-geometry-model.mjs) | 131,072 revoke/restore updates on finite typed DAGs | 0 mismatches against full recomputation; shared local rule semantics |
| [Scoped command replay](../research/unified-core-contract-model.mjs) | 4,096 length-three request sequences per variant | 0 reference mismatches in strict variant |
| [Joint safety invariants](../research/unified-core-joint-model.mjs) | 3,408 reachable states; 14,168 transitions in guarded variant | No monitored violation; weakened guards produce counterexamples |
| [Dependency-aware allocation](../research/unified-core-optimization-model.mjs) | 296,352 finite configurations | 0 oracle mismatches; 38,961 better, 257,391 equal for shared exact allocation versus isolated local greedy (combined comparison) |
| [Adaptive acquisition](../research/unified-core-intelligence-model.mjs) | 32,928 finite configurations | 0 oracle mismatches; greedy worse in 432 configurations |
| [Observational privacy](../research/unified-core-privacy-model.mjs) | 14,043 secret-world/trace pairs per variant | 0 monitored violations in strict model, defined low-observable boundary only |
| [Resource liabilities](../research/unified-core-resource-model.mjs) | 45 states, 114 transitions in strict two-job model | 0 monitored violations; assumes enforceable maximum charge |
| [Compact physical profile](../research/unified-core-physical-model.mjs) | 56 states, 193 transitions in strict model | 0 monitored violations; not real DB, process isolation or per-request audit |

Counts describe distinct finite constructions; do not aggregate them as independent samples. Oracle agreement establishes equivalence only for the specified model and tested domain. Some comparisons share local semantics and verify update scheduling rather than rule correctness. Allocation and acquisition use synthetic units and explicitly defined baselines, not real latency or cost measurements.

## Reproduction and integrity

```bash
node research/unified-core-run-suite.mjs
node scripts/generate-readme-figures.mjs
```

The historical Replay 016 was recorded in a JavaScript research isolate. The Stage 07 local Node v24.24.0 suite and all 17 individually invoked model scripts were executed, with byte-identical suite output and matching parsed standalone outputs. [Fresh recorded runs and independent checks](../research/formal-audit/README.md). Target CI and deployment qualification remain unverified. A fresh run is a research regression, not product certification.

[Model index](../research/README.md) · [Source-anchored obligations](../research/unified-core-obligations-009.json) · [Mathematical justification](../research/FOUNDATIONS.md)

## Limits and open gates

No running product, actual database fault injection, real IAM/OS isolation, external effect verification, production throughput/latency, independent statistical qualification, or commercial validation is claimed. All V0 milestones remain planned. Finite tests do not establish mathematical completeness, universal safety, or competitive superiority.

The 98 obligations are a selected source-anchored subset, not a complete semantic inventory. The 45 refinements remain proposals pending review; 28 are relevant to the selected V0 scope (sometimes only partially) and 17 are deferred until applicable capabilities are enabled. All applicable base requirements still bind implementation.

[Experimental V0 admission](../architecture/implementation/v0-profile.md) · [Release gates](../RELEASE.md)
