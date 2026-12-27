# Mathematical justification and verification

This directory contains the evidence layer for Palpatine. It does not create normative owners or confer implementation approval.

- [Mathematical justification](FOUNDATIONS.md) — consolidated assumptions, derivations, invariant families, counterexamples and scope limits.
- [Obligations](unified-core-obligations-009.json) — 98 selected source-anchored records with 45 proposed refinements.
- [Recorded replay](unified-core-replay-016.json) — original outputs from 17 finite models, bound to their source revision.
- [Research results](../docs/RESEARCH_RESULTS.md) — measured finite-model scope and limitations.
- [Experimental V0 profile](../architecture/implementation/v0-profile.md) — proposed implementation boundary and acceptance gates.

## Run the finite models

```bash
node research/unified-core-run-suite.mjs
```

All 17 original model sources are retained unchanged. The saved-source replay was executed in a research JavaScript isolate; the Node launcher and CI remain to be qualified in a target environment. A passing run is not product certification.

The source anchors and replay hashes refer to the recorded Git revisions. The complete historical evidence is available at those revisions; it is not part of the active architectural specification. Normative promotion requires the existing semantic owner's versioned decision, compatibility analysis and executable evidence.
