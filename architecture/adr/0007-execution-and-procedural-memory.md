# ADR 0007 — Execution and Procedural Memory

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0007 — Execution and Procedural Memory», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: ACCEPTED

## Decision
PALPATINE memory is expanded beyond session history into two explicit architectural stores/views:

1. `ExecutionMemory` — active execution tree, subgoals, branch boundaries, completed work, failed branches, resumable checkpoints and compressed summaries.
2. `ProcedureMemory` — reusable, versioned patterns distilled from successful/validated trajectories.

## Rules
- failed/invalid branches remain available for diagnosis but are not merged into the active execution path;
- procedure promotion requires outcome evidence and evaluation;
- procedures are recommendations/templates, not authority;
- procedure retrieval is permission- and context-scoped;
- procedures are revocable/versioned and retain source trajectory lineage.

## Consequence
Long-horizon work can resume from valid boundaries without treating the entire transcript as memory, while repeated tasks can improve without changing the foundation model.