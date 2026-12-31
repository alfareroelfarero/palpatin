# Evidence, Ingestion and Version History

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Evidence, Ingestion and Version History» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED PALPATINE data contract**.

## Responsibility
Turn heterogeneous authorized sources into immutable/versioned Evidence and explicitly typed Observations/Claims without confusing source output with truth.

## Pipeline
`Source Registry -> ConnectorRun -> raw acquisition -> parse/normalize -> Evidence -> Observation -> Claim extraction/inference -> Entity Resolution -> governed semantic/canonical proposal -> materialization`.

## Source Registry contract
Source identity, authorization/use basis, schema/version, refresh modes, temporal/coverage scope, observation-model metadata, retention/classification, connector version and operational rate/cost limits are explicit.

## Evidence / Observation / Claim
- **Evidence**: source-grounded artifact/record with provenance and acquisition metadata.
- **Observation**: typed statement of what a source/measurement process emitted at a time.
- **Claim**: interpreted proposition with logical support state and optional probability/credal metadata only under a declared inference model.

`Observation` is not merely a Claim status. `Evidence(e) != Truth(content(e))`.

## Time model
Preserve event time where known, source-observed time, retrieval/ingestion time, valid interval and system/transaction time as distinct fields/relations. Historical reconstruction must satisfy future-knowledge non-leakage.

## Entity resolution
Source records map to canonical entity partitions via the versioned mastering process in `entity-resolution.md`. Ambiguity/contradiction remains representable; blocking misses are not negative identity Evidence by default.

## Change propagation
Governed canonical changes emit causal/versioned materialization work. Source-driven and operator-driven transitions both enter lineage.

## Storage/algorithm uncertainty
Physical storage layout, merge algorithms and conflict heuristics remain implementation choices. PALPATINE choices must declare academic basis, consistency/isolation and verification evidence.

## Verification
Crash/checkpoint and duplicate-ingestion tests, provenance reachability, temporal non-leakage replay, Observation/Claim type tests, and consistency between canonical commit and emitted materialization events.
