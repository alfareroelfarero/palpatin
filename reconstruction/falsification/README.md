# Hypotheses, falsification and unknowns / Гипотезы и опровержения

Public Research Edition 1.7. Baseline 1.6 commit 4fbf34e29739aecafc4c31fa670382c6473aecf7. Historical cutoff 23 August 2026; fresh checks on 29 December 2026. **No canonical claim was promoted or refuted.** Original 24 claims (22 HYPOTHESIS, two UNKNOWN), 12 canonical unknowns, 112 observations and 129 source pointers are unchanged. Stage 05 X13 is an additional audit-coverage research question, not a thirteenth canonical U.

- [37 hypothesis/question cards](hypothesis_cards/) with two additional scoped competing variants each, H0, predictions, negative-case criteria and future discriminators. Original alternative records are preserved separately; sets are not asserted exclusive or exhaustive.
- [Workbook](unknowns_workbook.json), [formal comparison matrix CSV](falsification_matrix.csv) (111 rows, including H0), [scoped negative results](negative_findings.md) (11 documentary counterexamples to stronger interpretations), [supplemental no-change log](claim_revision_log.json).
- [Provisional leads](leads.tsv) (seven, not canonical observations), [frozen lead comparison input](pre_registration.tsv), [document checks](checks.tsv).
- [Synthetic discrimination test](palp_06_06_synthetic.py) and [recorded result](palp_06_06_synthetic.json).

## Interpretation

The 74 additional alternatives are LIVE as compatible candidates, not verified mechanisms. Each subject has H0 INSUFFICIENT, not a claim that the mechanism is absent. Inherited alternatives remain separately marked as not adjudicated. Scoped refutations test overbroad statements about documented interfaces, not the original historical C propositions. Some tests use proposed new source leads and remain explicitly unadmitted.

Examples: the documentation supports configuring model changes in an Agent SDK, but does not identify a generic default model router. A documented replacement pipeline does not establish an atomic reader switch. Audit documentation exists, but scoped export does not establish universal event coverage. Historical Highbury cost-label transcription is not proof of engine identity; direct visual recheck was unavailable.

Source dependence: 120 of 129 registered sources share the conservative vendor root; all 24 claim source sets share that root. All five reviewed observations come from it. 35 historical artifacts have publication/revision pins; none establishes deployment validity. Repeated pages or screenshots are not independent witnesses. No empirical confidence score or vendor runtime test.

The lead comparison was fixed before lead external source rechecks, after some specialist findings arrived; specialists individually froze alternatives before their searches. This is not a blinded experiment. Independent public documentary rechecks, not a controlled deployment trial. All newly proposed leads require separate evidence admission. No restricted/private data accessed; no vendor system executed.

For Stage 07, use generic independent mathematical models of scope, observations, equivalence and differentiating witnesses. Separate correctness against a known implementation from warrant given the visible evidence during the later Stage 08 blind benchmark. The synthetic four-world fixture is not that benchmark.

Reproduce:
```sh
python reconstruction/falsification/build_falsification.py
python reconstruction/falsification/validate_falsification.py
python reconstruction/falsification/test_falsification_guards.py
python reconstruction/falsification/palp_06_06_synthetic.py
```
