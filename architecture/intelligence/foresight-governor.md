# Foresight Governor

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Foresight Governor» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **RESEARCH_GATED**; not a required v1 dependency.

## Purpose
Mediate counterfactual/simulation artifacts without promoting model-generated futures to observed reality.

## Input
Hypothesis/DecisionAnalysis request, current BeliefState/ContextSnapshot, simulator/model version, intervention/scenario assumptions, ResourceBudget and policy/authority constraints.

## Output
`PredictionCandidate` plus typed decision: `ACCEPT_FOR_ANALYSIS`, `REJECT`, or `ABSTAIN`.

## Acceptance dimensions
Where probabilistic, expose predictive distribution/credal interval and calibration support. Also record rollout disagreement, sensitivity to assumptions/interventions, relevant distribution shift, provenance/model identity and causal-identification status.

There is no generic `low confidence` scalar. Abstention criteria refer to explicit quantities/regions or an explicitly labeled heuristic gate with validation evidence.

## Hard boundaries
- simulation never becomes observed Evidence/Outcome;
- temporal/counterfactual plausibility is not causal identification;
- high-impact Action authorization cannot be satisfied by simulation alone;
- simulator utility/score cannot expand authority;
- research-gated component cannot become a production dependency by configuration accident.

## Verification
Backtesting/proper scoring where applicable, sensitivity analysis, scenario/rollout disagreement tests, type-isolation property tests and explicit causal-identification review for any causal claim.
