# World Data Sources

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «World Data Sources» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical source-category and acquisition-strategy guidance. Concrete source availability/licensing is deployment-specific.

## Principle
PALPATINE does not maximize data volume. It acquires authorized observations whose expected decision value justifies cost/risk and whose provenance/observation limitations can be represented honestly.

## Source categories
Official/public APIs and registries; licensed/public datasets; RSS/structured feeds; search/web discovery; user-provided documents; authorized enterprise/application connectors; geospatial/environmental; scientific/standards/regulatory; economic/market sources where licensed/authorized.

## Source quality is not one score
Evaluate source metadata as a vector/structured model: organizational role/authority, observation process, temporal latency/freshness, coverage/detection/missingness, provenance/dependence, historical adjudicated reliability by domain/task when measurable, schema stability, legal/use restrictions and operational cost/availability.

A deployment MAY define a task-specific ranking utility, but weights/units/thresholds and validation evidence are versioned. A source-role tier is not a truth probability; a heuristic source score is not a calibrated reliability estimate.

## Primary vs discovery sources
Primary/authoritative sources are preferred where they directly observe/record the relevant event/property. Discovery/search sources may identify candidate Evidence but their downstream copies do not create independent corroboration without provenance analysis.

## Refresh policy
Refresh may be on-demand, scheduled, incremental/event-driven or manual. Frequency is selected from decision value, latency need, source constraints, cost and policy — not an assumption that continuous collection is always better.

## Negative evidence
Failure to find a record does not establish absence unless an explicit observation/coverage model makes non-observation informative.

## Data minimization
Collect only fields/time ranges/entities necessary for declared purposes and retain according to the lifecycle/retention contract. High-assurance profiles may impose stricter locality/transfer constraints.

## Verification
Measure freshness/coverage where estimable, validate source/observation models against adjudicated outcomes, audit provenance dependence and test connector/source failure/drift behavior.
