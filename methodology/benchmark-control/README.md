# EWTAR external control / Контрольная оценка EWTAR

PALPATINE Public Research Edition 1.9. Stage 08 executed on pinned public Marquez 0.50.0 (Apache-2.0). **NOT_BLIND, packet-constrained exploratory comparison, no superiority established.** See [benchmark report](benchmark_report.md) for all numbers and limitations.

- [Preregistration](preregistration.md), [protocol and freeze](blind_protocol.json).
- [Source packet](packet.json), [anonymized reader packet](reader_packet_frozen.json), [frozen questions](questions_frozen.json), [packet-only warrant key](warrant_key_frozen.json).
- [Frozen predictions](predictions_frozen.json), [pinned code/static-contract key](ground_truth.json), [reveal manifest](reveal_manifest.json).
- [Score matrix](scored_rows.json), [primary scores](scoring.json), [independent scores](independent_scores.json).
- [Independent lead crosschecks](crosschecks.md), [separate synthetic fixture](synthetic_fixture.py).

The probe was preregistered before predictions; code key material withheld by procedure until both predictions hashed. Shared environment did not permit a verified blind isolation claim. No source release/runtime tests executed. One static ground-truth unit unresolved. All 21 selected units retained. Mechanism correctness and evidence warrant are separate metrics; no extrapolation to Palantir.

Reproduce scoring and synthetic fixture:
```sh
python3 methodology/benchmark-control/validate_benchmark.py
python3 methodology/benchmark-control/test_benchmark_guards.py
```
