# ADR 0005 — External Model and World Uncertainty

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0005 — External Model and World Uncertainty», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: ACCEPTED.

## Decision
PALPATINE assumes the reasoning model may be external, replaceable, unavailable and nondeterministic. The platform therefore owns canonical state, permissions, Evidence, temporal/epistemic semantics, workflows and lineage independently of the model provider.

World state is incomplete and delayed by construction. Queries/context expose material freshness, coverage, provenance, contradiction and drift instead of collapsing them into a generic confidence number.

When an explicit inference model exists, Claims may carry posterior/credal uncertainty. Model-provider scores/logprobs remain model-specific quantities and are not Evidence reliability or authority.

## Consequences
- provider outage degrades model-dependent reasoning but leaves authorized query/deterministic/manual paths where the deployment requires them;
- external provider memory is never required for identity or continuity;
- model output enters as proposal/artifact, never direct canonical mutation;
- missing data stays UNKNOWN unless an observation model makes non-observation informative;
- provider/model replacement does not require migration of canonical world/process state.

## Verification
Provider substitution/outage, model-egress policy, canonical-state independence and epistemic-type preservation are explicit implementation tests.
