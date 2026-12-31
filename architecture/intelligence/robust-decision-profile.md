# Robust Decision-Making Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Robust Decision-Making Profile» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **optional specialization (`N2`) of decision theory in `../data/formal-mathematical-foundations.md`**.

Purpose: support decisions when a single posterior/generative model is too brittle under misspecification, measurement error or distribution shift.

## Baseline

Bayesian expected-loss decision remains valid when its model assumptions are defensible. This profile does not replace it universally.

## Ambiguity set

A robust profile declares an uncertainty/ambiguity set `P_set` over plausible distributions/models, constructed from a justified source such as:

- credal/model uncertainty;
- statistical confidence/uncertainty region;
- contamination model;
- Wasserstein/f-divergence neighborhood;
- scenario set;
- partially identified causal set.

The set radius/shape is a scientific parameter requiring derivation/calibration/sensitivity analysis, not a “conservatism knob” with no semantics.

## Decision rules

Permitted explicit criteria include, where appropriate:

`a* = argmin_a sup_{P in P_set} E_P[L(a,theta)]`

for worst-case expected loss, or minimax regret:

`a* = argmin_a sup_{P in P_set} Regret(a,P)`.

Tail-risk profiles MAY use a coherent/declaration-backed risk measure such as CVaR when the loss distribution and interpretation justify it.

No single robust criterion is canonical across domains.

## Relationship to hard constraints

Security, authority, legal/purpose and non-negotiable safety invariants remain admissibility constraints. Robust optimization occurs only within the admissible action set.

## Distribution shift

A detected shift may trigger a more conservative ambiguity set, abstention or revalidation, but the shift statistic itself does not determine the ambiguity set without a calibrated mapping.

## Decision-focused evaluation

Predictive accuracy is insufficient when errors have asymmetric decision consequences. Evaluate downstream regret/loss and stability under measurement/distribution perturbations in addition to prediction metrics.

## Verification

- ambiguity-set coverage/calibration studies;
- worst-case/adversarial scenario tests;
- sensitivity to ambiguity radius/model class;
- regret/task-loss comparison against Bayesian and simple conservative baselines;
- tail-loss estimation uncertainty;
- abstention behavior under non-identification or unsupported shift.

## Evidence basis

Grounded in distributionally robust optimization, coherent/tail risk measures, robust MDP/control and recent 2025–2026 robust decision-focused learning under measurement error and distribution shift.
