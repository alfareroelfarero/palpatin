# Non-Functional Requirements and Initial SLOs

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Non-Functional Requirements and Initial SLOs» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: PALPATINE design targets; operational values must be measured.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Correctness
- canonical writes are transactional within their state owner;
- duplicate delivery yields one logical effect under idempotency/reconciliation contracts;
- every material decision references versions/provenance;
- stale projection state is detectable;
- degraded mode preserves its declared safety invariants.

## Reliability model
For component/service `i`, reliability over interval `t` may be represented as `R_i(t)=P(T_i>t)` when a probabilistic failure model is justified. Architecture MUST NOT assume independent component failures without evidence.

Availability, failure correlation, latency and recovery are measured operational properties, not consequences of component count.

## SLO semantics
For SLO target success fraction `S` over `N` eligible requests:

`ErrorBudget = (1-S)N`.

Latency SLOs use quantiles/distributions (P95/P99), not averages. Each metric specifies eligibility set, measurement window, exclusions and failure semantics.

## Initial compact-profile targets
Prototype/pilot targets to be measured and revised:
- metadata/resource lookup P95 < 150 ms;
- canonical object lookup P95 < 250 ms;
- common filtered query P95 < 1 s on declared dataset envelope;
- context compilation excluding remote source/model latency P95 < 1 s;
- internal Action canonical commit P95 < 500 ms;
- projection convergence target < 10 s for ordinary incremental changes;
- trace availability after execution < 5 s;
- operator emergency-control propagation < 5 s on single-site compact profile.

These are hypotheses/targets until benchmark telemetry exists.

## Capacity envelope
Every deployment declares a vector envelope including entities/evidence/day, storage growth, retention, QPS, concurrent workflows/sessions, external requests, model tokens/cost and recovery load.

Crossing an envelope triggers measurement and a scale/rearchitecture decision; it does not silently invalidate complexity assumptions.

## Degraded operation
Loss of an external model does not remove deterministic query/retrieval/manual paths. Loss of a rebuildable projection should preserve canonical state. External side-effect failure/uncertainty cannot erase committed intent.

## Maintainability
- provider/tool/source addition preserves runtime contracts;
- rebuildable projections identify canonical reconstruction inputs;
- schema/policy/model versions are explicit;
- undocumented direct database coupling is forbidden.

## Observability
Every consequential request exposes trace/correlation identity, actor, relevant resource versions, policy decision, budget usage, timing and terminal/outcome state.

## Verification
Performance and reliability claims require benchmark/load/fault telemetry. Safety/correctness claims require property/integration/model-checking tests where appropriate. One class of evidence cannot substitute for the other.
