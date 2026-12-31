# Deployment and Release Lifecycle

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Deployment and Release Lifecycle» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical control-plane contract.

## Immutable inputs
A deployment references immutable application artifact, ontology schema, policy bundle, AgentVersion, ModelProfiles, Tool/Action definitions, source/connector definitions and required migrations.

## Promotion state machine
`DRAFT -> VALIDATED -> STAGED -> PILOT/CANARY -> ACTIVE -> DEPRECATED -> RETIRED`.
Promotion changes a manifest/reference; published version contents remain immutable.

## Compatibility
Every release declares readable/writable schema versions, migration prerequisites, rollback/forward-recovery constraints and changed trust/data/action surfaces.

## Canary evidence
Models, policies, entity-resolution logic, Actions and projection schemas use scoped rollout where risk warrants it. Canary claims define eligible population, baseline, success/protected metrics, uncertainty, monitoring horizon and repeated-look/sequential rule. A canary is not proof merely because its point estimate improved.

## Rollback
Known-good artifacts remain addressable. Rollback is a new governed deployment decision. Irreversible data migrations require forward-recovery planning before release.

## Mandatory re-review triggers
New model/provider; sensitive source/trust-zone route; consequential Action; ontology breaking change; security boundary change; federation peer; major storage/runtime migration; material academic-assumption change.

## High-assurance profile
High-impact/isolated deployments additionally satisfy `../high-assurance/assurance-gates.md`, artifact-trust, recovery and deployment-specific compliance qualification.

## Verification
Model/property-test legal lifecycle transitions and rollback compatibility; statistically validate canary claims; fault-inject migration/rollback paths; preserve deployment provenance end-to-end.
