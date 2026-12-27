# TrustZone Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `TrustZone Contract` |
|---|---|
| Status | CANONICAL trust-boundary contract. |
| Semantic owner | architecture/core/trust-boundaries.md with enforcement semantics from architecture/control/security-policy.md. |
| Canonical state owner | Policy/Deployment Registry. |
| Thin-waist role | NO; referenced by policy, deployment and transfer contracts. |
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
| Verification | AUTH-02, FED-01, DR-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL trust-boundary contract**.
Semantic owner: `architecture/core/trust-boundaries.md` with enforcement semantics from `architecture/control/security-policy.md`.
State owner: Policy/Deployment Registry.
Thin-waist role: NO; referenced by policy, deployment and transfer contracts.
Conforms to: `../contract-standard.md`.
Verification references: `AUTH-02`, `FED-01`, `DR-01`.

## Required fields

`trust_zone_id, schema_version, object_version, name, boundary_type, environment_or_domain_scope_refs[], accepted_classification_refs[], actor_identity_requirements[], service_identity_requirements[], ingress_policy_ref, egress_policy_ref, model_egress_policy_ref?, transfer_gateway_ref?, credential_domain_ref?, network_or_process_isolation_profile_ref?, emergency_control_scope_ref?, lifecycle_state, created_at, updated_at, trace_ref`.

## Invariants

1. Trust-zone membership does not imply transitive trust in other zones.
2. Cross-zone data/capability/action flow requires an explicit governed boundary/transfer.
3. Model/provider egress is evaluated per zone/classification/purpose and is never inherited from a prompt.
4. Zone topology cannot expand actor/agent authority by itself.
5. High-assurance overlays may narrow flows/isolation requirements but cannot weaken base policy invariants.
6. Changes to zone boundaries/egress are versioned deployment/security changes with review.
7. Emergency controls remain independently enforceable for the zone.

## Verification

Cross-zone leakage/non-interference tests, no-transitive-trust cases, model-egress denial, identity requirements, overlay monotonicity and zone-change audit/replay.
