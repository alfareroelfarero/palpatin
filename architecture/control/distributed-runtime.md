# Distributed Runtime Boundary

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Distributed Runtime Boundary» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED scale-out contract**.

## Principle
PALPATINE begins compact but may distribute physical components without changing logical contracts, canonical ownership, authority or epistemic semantics.

## Causality
Distributed events use stable IDs plus Lamport-style happens-before/parent/causation references. Wall-clock timestamps support observability but do not define a universal causal total order.

## Delivery
Baseline transport may be at-least-once. Where one logical effect is required, correctness comes from idempotency/deduplication/reconciliation, not a claim of exactly-once transport.

## State consistency
Each distributed canonical owner declares its consistency/isolation model. If a workflow/action invariant requires serializable behavior, the implementation must provide serializability or an equivalent explicit protocol. Eventual consistency is acceptable only for projections/read paths whose anomaly/freshness envelope is declared.

## Partition/failure behavior
Network partition, node loss, delayed messages and duplicate delivery are typed failure modes. The system declares which operations remain available, which become read-only/degraded and which must block to preserve safety.

## Scale-out invariants
- stable resource/event/action identities survive topology changes;
- canonical owner remains unique logically;
- authority/information-flow policy remains enforced at every new boundary;
- derived projections remain reconstructable;
- provider/model placement does not become state ownership;
- recovery/rollback has a measured drill path.

## Verification
Partition/latency/duplicate/reordering fault injection, consistency/anomaly tests, causal-trace reconstruction, degraded-mode safety tests and empirical scale measurements before adopting more distributed infrastructure.
