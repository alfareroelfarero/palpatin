# Mathematical justification and verification

[Public atlas](../docs/ATLAS.md#12--bounded-models) · [Reference design](../ARCHITECTURE.md) · [Reproduction notes](REPRODUCTION.md)

This directory contains independent mathematical experiments and reference-design obligations. It is not primary evidence of Palantir's actual architecture; normative status applies only within our own model.

- [Mathematical justification](FOUNDATIONS.md) — consolidated assumptions, derivations, invariant families, counterexamples and scope limits.
- [Obligations](unified-core-obligations-009.json) — 98 selected records with 45 proposed refinements; some historical source anchors relate to prior internal revisions and are not independently accessible in this public repository.
- [Recorded replay](unified-core-replay-016.json) — earlier recorded output of 17 finite models.
- [Public replay](../evidence/model-replay-local.json) — reproduced output.
- [Research results](../docs/RESEARCH_RESULTS.md) — measured finite-model scope and limitations.
- [Experimental V0 profile](../architecture/implementation/v0-profile.md) — historical proposed boundary for our independent reference design, not a Palantir implementation plan.

## Run the finite models

```bash
node research/unified-core-run-suite.mjs
python3 scripts/validate-investigation.py
```

All 17 model sources are retained unchanged; local replay passed using Node 24.24.0. Passing checks establish only the specified finite properties and chosen oracles. They are not production benchmarks, proof of hidden implementation, or unbounded correctness. Normative promotion within the reference design requires a versioned decision, compatibility analysis and executable evidence.
