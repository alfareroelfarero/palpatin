# Resource Control Plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Resource Control Plane» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED canonical resource/version contract**.

## Resource model
A Resource has stable identity `rid`, type, immutable/versioned payload references, owner/scope metadata, lifecycle state, dependency edges and authorization metadata.

Resource identity and ResourceVersion identity are distinct. Mutating a versioned definition creates/publishes a new version rather than silently rewriting an active one unless the resource type explicitly defines mutable state semantics.

## Dependency graph
Resources form a directed typed dependency graph. Where cycles are forbidden for a resource class, acyclicity is an explicit invariant; where cycles are legal, lifecycle/activation semantics must state how they are handled.

## Lifecycle
Typical definition lifecycle: `DRAFT -> VALIDATED -> PUBLISHED/ACTIVE -> DEPRECATED -> RETIRED`, with resource-specific variants modeled explicitly.

## Control-plane invariants
- stable IDs are never reassigned to another logical resource;
- published immutable version content is content-addressed or integrity-identifiable;
- references either resolve to an allowed live/versioned target or a typed tombstone/retired state;
- policy/authority is evaluated on consequential control-plane transitions;
- dependency updates are versioned/auditable;
- deployment/runtime views are derived from canonical resource/configuration state.

## Concurrency
Resource mutations declare isolation/version-precondition semantics; stale overwrite produces conflict when it could violate invariants.

## Verification
Referential-integrity/property tests, lifecycle state-machine tests, stale-version/conflict tests, dependency cycle tests for relevant classes and recovery/rebuild tests for derived control-plane views.
