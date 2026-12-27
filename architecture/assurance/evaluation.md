# Evaluation and Assurance

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Evaluation and Assurance» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED evaluation contract**.

PALPATINE evaluates the whole agent/platform trajectory, not only model output quality.

## Evaluation record
Every material metric/evaluator declares:

`MetricSpec = (target, estimand/property, eligible_population, label/ground_truth process, metric, uncertainty, baseline, threshold_rule, evidence_class, evaluator_version)`.

A metric name without these semantics is not an acceptance criterion.

## Dimensions
Groundedness/citation correctness; retrieval recall/precision; entity-resolution false-merge/false-split behavior; tool selection; Action authorization/safety predicates; task completion; temporal freshness; contradiction preservation; latency/cost; robustness to malformed/adversarial content; information-flow leakage; trajectory efficiency.

Hard safety/authority predicates are evaluated separately from soft quality scores and cannot be averaged away.

## Test corpus
Versioned scenarios record task, allowed data scope, expected/supporting Evidence, forbidden operations, expected properties, action constraints, dataset/version, label source and ambiguity/UNKNOWN when gold truth is not available.

## Statistical discipline
Empirical rates report denominator/sample size and uncertainty. Candidate generation/tuning evidence is separated from final confirmation or handled by a valid sequential/multiplicity-aware design. Evaluator agreement/error is measured when human or learned evaluators materially affect promotion.

## Promotion gate
An AgentVersion/model/procedure/tool change becomes default only when all applicable hard predicates pass and statistical/empirical claims satisfy their predeclared acceptance rule. A single aggregate score cannot override a failed security, authority or epistemic invariant.

## Verification
Evaluation code is versioned/reproducible; synthetic/adversarial cases test known failure modes; metric implementations receive unit/reference tests; benchmark leakage and label contamination are audited.
