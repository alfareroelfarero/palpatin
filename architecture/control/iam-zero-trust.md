# IAM, policy и Zero-Trust

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «IAM, policy и Zero-Trust» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая authorization architecture.
Document role: **N1** within identity and authorization-lifecycle scope.

## Principals

Human, service, workload, agent, application, automation, tool, federation peer и reviewer — разные principal types. Agent действует от собственной runtime identity плюс narrowed delegation, а не от ambient user token.

## Effective authorization

Допустимая операция — пересечение grants:

actor ∩ authentication assurance ∩ application ∩ agent version ∩ delegation chain ∩ tenant/zone ∩ object/property ∩ action/capability ∩ purpose ∩ policy obligations ∩ operating mode.

Explicit deny и classification/zone constraints имеют precedence. Model refusal/prompt не является PEP.

## Credential lifecycle

Credentials краткоживущие, audience/resource/workload-bound, выдаются Secret Broker по RuntimeIdentity и не сериализуются в configs, traces или context. CredentialLease содержит expiry, revocation epoch и exact scopes. Long-running workflow refresh выполняет reauthorization, а не копирует вечный token.

## Delegation

Delegation expiring, purpose/target/action/budget-bound и non-transitive по умолчанию. Каждый hop заново пересекает local grants и проверяет visited domains/hop limit/revocation epochs. Delegate не может создавать более широкую delegation.

## Policy obligations

PolicyDecision содержит permit/deny и typed obligations: redaction, justification, logging, review, rate limit, no-model-egress, locality, retention, output watermark и revalidation. PEP обязан доказать выполнение obligations; «permit» без obligations enforcement недостаточен.

## TOCTOU

Privileged cached decision имеет short TTL и binding к normalized request hash, targets/versions, auth context, policy version и revocation epochs. Перед Action intent/dispatch, branch merge, package install, secret issue и sensitive export выполняется fresh check.

## Break glass

BreakGlassGrant выдаётся независимым authority, time/action/target-bound, требует reason, additional audit и post-event review. Он не отключает immutable audit и не может быть создан Agent Runtime.

## Operating modes

При потере IdP/PDP/revocation/clock возможности уменьшаются. New external consequential Actions запрещены; допустимы predeclared read-only/manual emergency operations с signed local policy snapshot и freshness ceiling.

## Проверка

Token replay, auth downgrade, identity spoofing, confused deputy, forged reviewer, revocation mid-run, stale cached decision, cross-tenant object reference, delegation loop/escalation, SecretLease reuse, unavailable PDP, break-glass misuse и obligation bypass.
