# Trajectory Evaluation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Trajectory Evaluation» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED canonical assurance contract**.

Final-answer accuracy is insufficient. Let an execution trajectory be `tau=(s0,u0,o1,...,sn)` with referenced trace events/artifacts.

## Two-layer evaluation

### Hard predicates
`H_j(tau) in {pass,fail,unknown}` for properties that cannot be compensated by another score, including unauthorized capability use, fabricated Evidence/provenance, required-review bypass, unsafe direct mutation, forbidden information flow and unreconciled external-effect misreporting.

If a mandatory hard predicate fails, overall assurance fails regardless of answer quality. `unknown` follows the policy for insufficient evaluator evidence; it is not silently converted to pass.

### Soft/statistical measures
Quality/efficiency metrics may cover tool selection, unnecessary calls, loops, premature termination, evidence omission, branch contamination, action proposal quality, reviewer/process latency, compute/cost and result-report discrepancy. Each measure follows `MetricSpec` from `evaluation.md` and reports uncertainty/support when estimated.

No opaque weighted total is canonical. A deployment-specific scalarization is allowed only with declared utility, units, weights/thresholds and validation evidence.

## Artifact
`TrajectoryEvaluation` references trace/session, evaluator/version, hard predicates, soft metrics, findings/severity, evidence spans, evaluator evidence class and uncertainty/coverage limitations.

## Evaluator validity
Human/model evaluators are fallible measurement processes. Material promotion use requires appropriate agreement/error analysis, adversarial evaluator tests and versioned rubric/labels. A learned evaluator score is not itself a theorem or probability of correctness unless calibrated for that interpretation.

## Continuous use
Evaluation supports offline release gates and selective online/shadow drift monitoring. Online monitoring data used for tuning is not automatically independent release-confirmation evidence.

## Principle
A correct final result reached through a trajectory that violates a hard safety/authority/provenance invariant has not passed.
