# Source Registry

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Source Registry» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED source/observation contract**.

## Purpose
A central registry makes authorization, observation assumptions, freshness, cost and lifecycle explicit before a connector may contribute Evidence.

## Source definition
Each source records at minimum:
- stable `source_id`, owner/provider, domain/type;
- authorization/use/license metadata;
- access method and connector version;
- schema/version and geographic/temporal scope;
- observation-model identifier/assumptions where inferentially relevant;
- expected latency/freshness and refresh modes;
- sensitivity/classification and retention;
- provenance identity rules/deduplication keys;
- coverage/detection/missingness metadata where known;
- source-reliability model/version and adjudication basis where estimated;
- rate/concurrency/cost limits;
- health/status and backoff policy.

`authority` as an organizational/source role is not automatically truth probability. A reliability tier/score is never canonical mathematics unless its meaning, estimator and validation are declared.

## Refresh modes
`ON_DEMAND`, `SCHEDULED`, `INCREMENTAL`, `MANUAL`. Continuous collection is not the default merely because it is possible.

## Source classes
Official/public APIs; public datasets/registries; RSS/structured feeds; public web/search discovery; user-supplied documents; user-authorized application connectors; geospatial/environmental; scientific/standards/regulatory; market/economic sources where authorized/licensed.

## Academic rule
A source may contribute Evidence without having a calibrated reliability probability. In that case uncertainty remains explicit; PALPATINE does not invent one. Negative Evidence requires an observation/coverage model that makes non-observation informative.

## Compact profile
Prototype begins with a small diverse source set; discovery sources may remain on-demand. Adding a source is first a governed registry/policy/modeling decision, then an ingestion implementation.

## Verification
Authorization/property tests, duplicate-provenance tests, source-model calibration where claimed, freshness/coverage telemetry and connector crash/restart/failure testing.
