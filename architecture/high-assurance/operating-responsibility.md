# Operating Responsibility and Separation of Duties

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «Operating Responsibility and Separation of Duties»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical high-assurance governance contract.

## Principle
Accountability is modeled as explicit authority/role relations, not inferred from conversational participation.

## Role separation
A deployment defines incompatible-role predicates such as

`Conflict(role_i, role_j)=true`.

For a protected operation requiring separation of duties, no ordinary principal may satisfy conflicting roles within the same decision unless an explicit emergency/break-glass policy authorizes a narrowly scoped exception.

Examples may include requester vs approver, policy author vs production promoter, incident investigator vs artifact destroyer, or model/vendor operator vs independent acceptance reviewer.

## Approval cardinality
Where dual control is required, the Action/workflow contract declares the required number and independence relation of approvers. Counting two approvals from identities controlled by the same authority does not automatically establish independence.

## Emergency exception
Break-glass use requires separate authority, purpose, expiry, reason, elevated audit/notification and post-event review. Emergency mode narrows ordinary capabilities; it does not grant unlimited authority.

## Human fallibility
Reviewers are not assumed infallible. High-impact profiles may measure disagreement, approval error and latency. Approval validates an Action under policy; it does not transform weak source Evidence into stronger Evidence without an attributable adjudication operation.

## Verification
Policy-model tests for incompatible roles/cardinality, attempts at self-approval/role aliasing, break-glass expiry/revocation, and audit/review completeness.
