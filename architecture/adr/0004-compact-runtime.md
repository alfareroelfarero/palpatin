# ADR 0004 — Compact runtime profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR-0004 — Compact Physical Realization, Full Logical Parity», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: Accepted.

## Decision

PALPATINE preserves its logical planes, state ownership, identifiers, trust boundaries and execution semantics while intentionally co-locating physical components in the initial implementation.

The default profile is a single-node-first modular monolith with one primary durable store and optional blob storage. Search, graph, state, lineage and execution views may share that store. A durable database-backed queue/event log may replace a distributed broker.

## Why

Our constraint is not logical complexity but operational scale. Introducing distributed infrastructure before measured need would increase failure modes, maintenance burden and implementation time without improving the specified logical semantics.

## Invariant

A later split into services/databases must not change stable identifiers, external contracts or canonical state ownership.

## Rejected

- mandatory microservices from day one;
- mandatory dedicated graph/search/vector databases without demonstrated need;
- distributed event streaming without a justified isolation, throughput or recovery requirement.
