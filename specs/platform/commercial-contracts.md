# Контракты коммерческого продукта

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты коммерческого продукта` |
|---|---|
| Status | CANONICAL product-operation contracts. |
| Semantic owner | architecture/platform/commercial-readiness.md. |
| Canonical state owner | Product Catalog; Entitlement Service; Metering Ledger; Service Management Registry; Product Release Governance. |
| Thin-waist role | NO. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time и version publication time обязательны; valid_time используется только для modeled-world applicability. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | COM-01..COM-04.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL product-operation contracts**.  
Semantic owner: `architecture/platform/commercial-readiness.md`.  
State owners: Product Catalog; Entitlement Service; Metering Ledger; Service Management Registry; Product Release Governance.  
Thin-waist role: NO.  
Conforms to: `../contract-standard.md`.
Verification references: COM-01..COM-04.

## OfferingDefinition

Поля: offering_id, version, included_capabilities, supported_deployment_profiles, required_assurance_gates, API_compatibility, support_boundary_ref, SLO_profile_ref, release_channel_refs.

## FeatureEntitlement

Поля: entitlement_id, tenant_ref, offering_version_ref, feature_scopes, quantitative_limits, environments, issued_at, expires_at?, state.

Инвариант: entitlement только ограничивает product surface; оно не предоставляет data/action authority.

## TenantDeploymentProfile

Поля: tenant_deployment_profile_id, tenant_ref, deployment_class, isolation_requirements, data_residency_constraints, model_provider_policy, key_ownership, federation_mode, SLO_profile_ref, RPO_RTO_profile_ref, responsibility_matrix_ref.

## MeteringRecord

Поля: metering_record_id, tenant_ref, offering_ref, unit_type, quantity, unit_semantics_version, resource_trace_refs, price_snapshot_ref?, observed_at, recorded_at, reconciliation_status.

Metering не является security/audit source of truth.

## ServiceLevelObjectiveProfile

Поля: slo_profile_id, version, indicators, target_windows, exclusions, degradation_modes, error_budget_policy, measurement_sources, reporting_policy.

## SupportBoundary

Поля: support_boundary_id, operator_responsibilities, customer_responsibilities, shared_responsibilities, dependency_provider_responsibilities, incident_contacts_roles, evidence_required_for_escalation.

## CommercialReleaseGate

Поля: release_gate_id, offering_version_ref, architecture_coverage_ref, verification_evidence_ref, security_privacy_review_refs, benchmark_cost_ref, migration_rollback_export_refs, pilot_evidence_ref, signed_release_ref, decision, residual_risks, approved_by, decided_at.
