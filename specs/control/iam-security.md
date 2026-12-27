# Контракты IAM и policy

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты IAM и policy` |
|---|---|
| Status | CANONICAL identity/authorization boundary contracts. |
| Semantic owner | architecture/control/iam-zero-trust.md. |
| Canonical state owner | Identity and Access Control Plane; Policy Decision Point. |
| Thin-waist role | YES — ActorContext/Grant/AuthorizationSnapshot. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time, issued/expiry/revocation и decision time обязательны; source clock не управляет authority, TTL или deduplication. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | IAM-01, AUTH-01..AUTH-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL identity/authorization boundary contracts**.  
Semantic owner: `architecture/control/iam-zero-trust.md`.  
State owners: Identity and Access Control Plane; Policy Decision Point.  
Thin-waist role: YES — ActorContext/Grant/AuthorizationSnapshot.  
Conforms to: `../contract-standard.md`.
Verification references: IAM-01, AUTH-01..AUTH-02.

## Principal

Поля: principal_id, principal_type, owning_domain, lifecycle_state, authentication_methods, assurance_ceiling, revocation_epoch, created_at.

## AuthenticationContext

Поля: authentication_context_id, principal_ref, method, assurance_level, device_or_workload_ref, issued_at, expires_at, issuer_ref, risk_signals, integrity_ref.

## RuntimeIdentity

Поля: runtime_identity_id, workload_spec_ref, deployment_ref, tenant_zone_scope, artifact_digest, attestation_ref, issued_at, expires_at, revocation_epoch.

## CredentialLease

Поля: credential_lease_id, runtime_identity_ref, audience, resource_scope, operation_scopes, purpose, issued_at, expires_at, revocation_epoch, secret_binding_ref, state.

Secret value не входит в контракт.

## AccessGrant

Поля: access_grant_id, principal_ref, resource_and_property_scope, operation_scope, purpose_scope, tenant_zone_scope, conditions, obligations, issued_by, effective_from, expires_at, revocation_epoch.

## DelegationProof

Поля: delegation_proof_id, delegator_ref, delegate_ref, parent_delegation_ref?, narrowed_scopes, targets, purpose, budget_ref, hop_limit, visited_domains, issued_at, expires_at, revocation_epochs, signature_ref.

## PolicyObligation

Types: REDACT, JUSTIFY, REVIEW, LOG, RATE_LIMIT, NO_MODEL_EGRESS, DATA_LOCALITY, RETENTION, OUTPUT_CONTROL, REVALIDATE.

## BreakGlassGrant

Поля: break_glass_grant_id, principal_ref, exact_operations_and_targets, reason, approver_refs, issued_at, expires_at, additional_audit_profile_ref, post_review_due_at, state.

## Инварианты

- Human/service/workload/agent identities не взаимозаменяемы.
- Cached authorization связан с exact request and versions.
- Delegation authority только сужается.
- Невыполненная obligation означает deny.
- Недоступная revocation/PDP не допускает новую privileged operation, кроме predeclared break-glass path.

**Review candidate UO-054:** emergency authority remains a separately approved bounded scope with independent control, declared clock/freshness assumptions and immutable audit. Unavailable PDP/revocation/clock narrows capabilities as specified by IAM operating modes; break-glass designation alone does not permit a new external consequential action. Review the exact permitted emergency profile and its enforcement evidence.
