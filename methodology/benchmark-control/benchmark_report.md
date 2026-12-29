# EWTAR controlled comparison — Marquez 0.50.0

**EXECUTED_EXPLORATORY / PACKET_CONSTRAINED_NOT_BLIND.** The experiment was real but not a technically isolated blinded trial. Pinned open-source control, not a Palantir analogue. Both reconstruction arms used the same 15 public-facing paraphrased observations; input was anonymized. P01–P19 held intact, compound P20 split into two before predictions. 21 OSS units (12 explicit, 2 inferable, 7 underdetermined); four separate artificial units. Packet questions/warrant rubric pre-frozen; keeper independently inspected static code and tests, 20 resolved and 1 KEY_UNRESOLVED; predictions fixed before reveal. Actual key hash came after prediction freeze. Both arms reported no external reads of code/key; unverified technical isolation, prior model familiarity, inherited background, token/time parity and no executed OSS tests are important limits. See [protocol](blind_protocol.json), [preregistration](preregistration.md), [frozen predictions](predictions_frozen.json), [ground truth](ground_truth.json), [score rows](scored_rows.json) and [lead crosschecks](crosschecks.md).

## Real OSS result

| Metric | Baseline ordinary reading | EWTAR |
|---|---:|---:|
| Eligible OSS units | 21 | 21 |
| Resolved code/static-contract key | 20 | 20 |
| Correct issued (TP+TN) | 14 | 14 |
| Wrong issued (FP+FN) | 0 | 0 |
| TP / FP / FN / TN | 7 / 0 / 0 / 7 | 7 / 0 / 0 / 7 |
| Abstained positive / negative | 2 / 4 | 2 / 4 |
| KEY_UNRESOLVED (excluded from correctness only) | 1 | 1 |
| Known-key coverage | 70% | 70% |
| Known-key all-item exact accuracy | 70% | 70% |
| Conditional issued accuracy | 100% (14/14) | 100% (14/14) |
| Positive precision / recall / F1 | 1 / 7/9 / .875 | 1 / 7/9 / .875 |
| Negative precision / recall / F1 | 1 / 7/11 / .7778 | 1 / 7/11 / .7778 |
| Warranted explicit/inferable assertions | 14/14 | 14/14 |
| Warranted UNKNOWN (underdetermined packet) | 7/7 | 7/7 |
| Unsupported assertions | 0 | 0 |
| Issued coverage all eligible warrant units | 14/21 | 14/21 |
| Paired gains, losses and ties | 0 / 0 / 20 + 1 unresolved | 0 / 0 / 20 + 1 unresolved |

As preregistered, abstained positives affect recall, but are not false-negative *assertions*. One unresolved static key P18 stays in warrant denominator. Conditional precision is undefined for the underdetermined stratum (no assertions). Warrant 21/21 is a packet rubric result, not 100% recovery of implementation. Both arms correctly read all documentation-explicit/inferable items and declined all underdetermined ones. **EWTAR showed zero measured gain here.** No statistical-equivalence inference or claim of empirical superiority is justified. The data are hand-selected, correlated, nonrandom and documentation-heavy; ceiling effect is plausible. Full [scoring](scoring.json) and [independent recount](independent_scores.json).

## Separate synthetic result

Two byte-identical opaque *observation descriptions* (different record IDs) with distinct actual toy storage implementations plus two disclosed controls. [Fixture](synthetic_fixture.py) was executed, visible transcripts identical across A/B; hidden state differs. Both arms warranted UNKNOWN on 2/2 opaque cases and correctly answered 2/2 disclosed cases; 2/4 all-item exact, 2/2 conditional correctness. These four are not combined with OSS measures. No unsupported lucky guesses. The alternate restart fixture in RC1 preregistration was a proposal not executed; final chosen catalogue fixture and split were frozen before predictions.

## What next

Use harder precommitted nonredundant inferable items, several lawful civilian controls, technically separated roles and externally auditable key/forecast chronology, comparable measured budgets, independent blinded warrant adjudication, transparent negative results and replication. Do not select only successful runs, claim statistical significance, use vendor runtime or infer closed architecture. The original Stage 03 method, 24 hypotheses, 12 unknowns, 129 source pointers, 112 observations, and 17 independent model results remain unchanged by this pilot.
