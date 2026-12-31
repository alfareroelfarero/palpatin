# Data Lifecycle, Retention and Deletion

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Data Lifecycle, Retention and Deletion» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical lifecycle semantics.

## Lifecycle
`discovered -> authorized -> collected/observed -> classified -> normalized -> linked -> materialized -> used -> retained/archived -> deleted/tombstoned`.

## Evidence
Evidence is immutable as an observation record while legally/organizationally retainable. Corrections create new evidence/claims; they do not rewrite history. When deletion is required, content may be removed while a minimal non-sensitive tombstone/audit fact is retained only where lawful and necessary.

## Canonical objects
Object properties distinguish source-derived state, governed edits and inferred state. Deletion/rectification propagates to projections, caches, retrieval indexes and context artifacts according to policy.

## Projection purge
Derived search/vector/graph materializations are not independent retention authorities. Purge/rebuild follows canonical deletion events and records completion/failed handlers.

## Model/provider copies
Context sent to an external model is governed by provider/data-handling policy. Provider-side retention or memory may never be relied upon as canonical storage. Prohibited data is not sent merely because deletion might be possible later.

## Sessions/traces
Trace retention is independently classified. Sensitive payloads may be referenced or redacted while preserving actor/version/outcome metadata needed for accountability.

## Deletion coordination
A deletion request fans out to registered handlers: canonical store, blob store, projections, session/context artifacts, caches and allowed downstream systems. Completion requires explicit handler acknowledgements; partial deletion remains visible as a failure state.

## Rule
Lineage does not create a permanent exemption from privacy, secrecy or retention rules.