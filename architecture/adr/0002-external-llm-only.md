# ADR-0002: External LLMs in Initial Versions

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR-0002: External LLMs in Initial Versions», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: Accepted

## Context

Training and operating a foundation model would dominate cost and complexity without proving the surrounding agent architecture.

## Decision

Initial PALPATINE versions use external LLM APIs or compatible self-hosted endpoints through Model Gateway. PALPATINE owns no foundation-model training pipeline.

## Consequence

Architecture effort focuses on world data, context, tools, actions, security, memory and evaluation. Provider portability is required from the first implementation.
