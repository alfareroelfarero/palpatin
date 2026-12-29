# Formal model audit / Математический аудит

Public Research Edition 1.8. Frozen source baseline 1.7 commit c731ce012bbe3bcaf55b54811ecd8d944d0eeae8, 29 December 2026. **All 17 inherited local bounded models passed individually and via the original runner.** 19 source/runner/replay hashes matched the existing manifest, and the fresh runner's stdout byte-for-byte matched the saved replay. No proprietary runtime, deployment or comparative performance claim is made.

- [Model inventory](model_inventory.json): source hash, status, domain, algorithm, properties, assumptions, per-model duration and raw files.
- [Replay manifest](replay_manifest.json) and [raw observations](runs/); actual Node v24.24.0 and Python 3.12.16; timing is not a benchmark.
- [Proof assumptions and new conditional characterization](theorem_assumptions.md), [minimal witnesses and factor separation](counterexamples.md), [reproduction report](reproduction_report.md).

The fresh independent graph check reproduces all 4,096 loop-free four-literal graphs, 65,536 seed masks and 131,072 single-seed retractions, with 17,668 unsupported warm cases. The new conditional theorem characterizes the greatest fixed point after seed removal in finite positive unary graphs; it does not extend to unrestricted logic. An independent enumerator and separate algorithms agree. Denominator is one eligible literal removed, not source documents or independent events.

The original replay stays immutable. No original mathematical model or evidence record was edited. Supplementary results are versioned separately (F07-S01–F07-S09). Clarified equality of conditional terminal losses and induced kernels in policy transfer. Historical guard prevents future leakage, not necessarily exact snapshot equality. See scope and counterexamples before generalizing.

Run from repository root:
```sh
node research/unified-core-run-suite.mjs
python3 scripts/validate-investigation.py
python3 research/formal-audit/validate_formal_audit.py
python3 research/formal-audit/test_formal_guards.py
# New raw invocation logs can be saved outside the tracked folder:
python3 research/formal-audit/replay_driver.py . /tmp/palpatine-new-run
```

The driver compares to pinned original output; new timings will differ. Actual deployment, CI on another environment and empirical/blind accuracy remain untested.
