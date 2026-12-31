# Execution and Procedural Memory

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Execution and Procedural Memory» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical.

## Memory classes
PALPATINE keeps memory by function, not as a universal vector store.

### Session Memory
Current conversational/execution context.

### Execution Memory
A hierarchical execution-state tree:
- active root-to-current path;
- subgoal boundaries;
- checkpoints;
- compressed completed branches;
- failed/abandoned branches isolated from active state;
- resume/fork lineage.

### Procedure Memory
Reusable validated `Procedure` objects distilled from trajectories.

A Procedure contains at minimum:
- procedure_id/version;
- applicability conditions;
- ordered/conditional steps at a technology-neutral level;
- required capability classes;
- known failure modes;
- source trajectory refs;
- outcome/evaluation statistics;
- trust/sensitivity scope;
- created/updated/revoked state.

### Semantic/Evidence Memory
Evidence, Claims, Ontology and derived world state.

### Decision Memory
Decisions, reviews, Actions and Outcomes.

## Consolidation
Compression/consolidation may reduce working context but cannot destroy canonical evidence, audit or decision lineage.

## Forgetting
Forgetting is controlled deactivation/expiry of memory from retrieval, not silent historical deletion. Retention and legal/audit rules remain authoritative.

## Procedure promotion
Candidate procedure -> replay/evaluation -> validation -> scoped publication -> monitoring -> revision/revocation.

The model cannot self-promote a procedure directly into trusted production behavior.