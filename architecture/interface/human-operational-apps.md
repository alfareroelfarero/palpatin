# Human Operational Applications

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Human Operational Applications» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED interface role contract**.

## Principle
Human-facing applications are policy-enforcing operational clients, not decorative chat shells.

## Required capabilities
- permission-aware query/graph/state views;
- provenance, temporal quality and epistemic-type inspection;
- typed Decision/Action preview and review;
- correction/dispute/mastering workflows;
- workflow/process state and waiting/human tasks;
- degraded/read-only/effect-uncertain status;
- audit/trace navigation appropriate to actor authority.

## Agent proposal boundary
Agent rationale is explanatory text/artifact. It is not Evidence and cannot substitute for required policy, review, preconditions or supporting source references. UI must preserve this distinction.

## Human decision record
Consequential approval/rejection records actor, authority, typed proposal/version, visible Evidence/context references, policy result and time. Human review is fallible and may be evaluated for disagreement/error/latency where sufficient labeled data exists.

## Safety
No dark-pattern approval, hidden batch default or persuasive language may change the semantics of a typed governed Action. Exact canonical diff is shown only when deterministically computable; external effects use intended-effect/uncertainty/reconciliation presentation.
