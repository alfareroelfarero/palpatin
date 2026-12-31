# Model Routing and Degraded Mode

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Model Routing and Degraded Mode» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED PALPATINE routing contract**.

## Routing inputs
Configured provider/model eligibility, declared capabilities/context limits, policy/data-egress eligibility, measured availability/latency/cost, task-specific evaluation/calibration evidence and remaining ResourceBudget.

Routing may be deterministic or learned. A learned router is a `STATISTICAL/HEURISTIC` component until its decision objective, training/evaluation design and uncertainty are explicit. A generic `reliability score` is not assumed to be a calibrated probability.

## Selection rule
Select only among models/providers already admissible under policy. Ranking may optimize a declared utility or use a versioned empirical policy; authority/data-egress constraints are hard filters, not soft penalties.

## Degraded modes
- provider unavailable -> eligible fallback model/provider if policy permits;
- no eligible provider -> `NO_MODEL`/query-only mode;
- stale/weak world state -> result carries quality/abstain semantics rather than fabricated certainty;
- external Action path unavailable -> retain intent/reconciliation state; do not guess side-effect success.

## Continuity invariant
Loss/replacement of an external model cannot erase canonical state, Evidence, Action/workflow history or manual/deterministic query capability required by the deployment profile.

## Verification
Provider outage/rate-limit/fallback tests, egress-policy property tests, router evaluation against declared objective/baseline, and proof-by-test that routing scores cannot expand model/data/action authority.
