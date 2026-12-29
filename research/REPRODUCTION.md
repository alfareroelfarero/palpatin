# Bounded model reproduction

The models in this branch are inherited, independently specified mathematical experiments; they do not execute Palantir. Node v24.24.0 was used for local reproduction. All 17 passed and their parsed model outputs matched the pinned prior replay, independently of JSON formatting. The actual rerun is [model-replay-local.json](../evidence/model-replay-local.json).

```sh
node research/unified-core-run-suite.mjs
python3 scripts/validate-investigation.py
```

Selected bounded results reported by the suite:
- Epistemic model: 4,096 graphs; 65,536 base cases and 131,072 retractions (196,608 comparisons), zero mismatch with the model's oracle; 17,668 counterexamples for a deliberately weakened warm-start algorithm.
- Joint model: 3,408 states and 14,168 transitions without monitored violations.
- Allocation model: 296,352 configurations; no oracle mismatches; 38,961 configurations improved over the specified greedy baseline.
- Adaptive comparison: 32,928 configurations, zero mismatches.

These results depend on the encoded domains and oracle; they are neither proof of unbounded correctness nor performance benchmarks, evidence of deployed algorithms, or proof of the actual target architecture. The inherited selected obligations and proposed refinements support independent reference design; completeness and minimality remain unestablished. Review model code, assumptions and counterexamples before generalizing.

The public manifest records SHA-256 fingerprints of all 17 model scripts plus the runner and local replay. The integrity script does not check the withheld private corpus.


[Stage 07 formal audit](formal-audit/README.md) records the dated fresh run, per-model durations and source/output hashes, independent graph oracles, and separately versioned counterexample and factor-separation results. See the exact assumptions before generalizing.
