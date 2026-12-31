# Configuration, Secrets and Policy Material

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Configuration, Secrets and Policy Material» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical operational boundary.

## Configuration classes
- public/default application configuration;
- environment configuration;
- policy bundles;
- source/model/tool registries;
- secrets/credentials;
- emergency controls.

## Rules
- secrets never live in repository files, model prompts, traces or general configuration exports;
- credentials are scoped per connector/tool/provider and rotated independently;
- agent/model cannot read arbitrary secret material; mediator uses credentials on its behalf;
- policy and consequential configuration are versioned and attributable;
- configuration changes that alter trust boundary or action authority follow deployment review;
- runtime reports effective configuration version/digest.

## Hot vs cold changes
Hot changes may alter non-structural limits/feature flags within policy. Cold changes include schema, trust zone, credential authority, action classes and model-egress rules and require controlled rollout.

## Fail behavior
Missing secret disables the dependent capability rather than causing a fallback to broader credentials. Invalid or unsigned high-impact policy/configuration prevents activation.

## Emergency controls
Emergency switches are independently authorized and auditable and can override agent/tool availability without model cooperation.