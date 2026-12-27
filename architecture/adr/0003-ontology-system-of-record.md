# ADR-0003: Ontology as Operational Semantic Interface

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR-0003: Ontology as Operational Semantic Interface», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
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
Agents interact with normalized semantic entities, relationships, events and typed interfaces rather than depending directly on raw connector schemas.

Raw/source Evidence remains authoritative for what was observed and for provenance. Ontology is authoritative for the **current governed semantic interpretation and interface contract** of those data; it is not the sole system of record for resource, workflow, Action, policy or assurance state.

## Consequences
- connector schemas may change without rewriting agent/domain logic;
- conflicting observations can coexist under Temporal-Epistemic semantics;
- semantic assertions preserve provenance/inference version;
- canonical ownership remains distributed according to `../core/component-catalog.md`;
- ontology constraints validate semantic projections but do not rewrite source Evidence.
