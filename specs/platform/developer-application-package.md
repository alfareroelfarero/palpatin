# Контракты developer/application/product plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты developer/application/product plane` |
|---|---|
| Status | CANONICAL platform boundary contracts. |
| Semantic owner | architecture/platform/developer-application-product.md. |
| Canonical state owner | Schema Registry; Application Registry; Package Registry. |
| Thin-waist role | YES — CanonicalTypeSystem/ApplicationDefinition/SolutionPackage. |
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
| Verification | APP-01, PKG-01..PKG-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL platform boundary contracts**.  
Semantic owner: `architecture/platform/developer-application-product.md`.  
State owners: Schema Registry; Application Registry; Package Registry.  
Thin-waist role: YES — CanonicalTypeSystem/ApplicationDefinition/SolutionPackage.  
Conforms to: `../contract-standard.md`.
Verification references: APP-01, PKG-01..PKG-02.

## `CanonicalTypeSystem`

Поля: `type_system_id`, `version`, `type_defs`, `constraint_defs`, `ontology_schema_refs`, `api_defs`, `event_defs`, `action_defs`, `tool_defs`, `policy_annotations`, `compatibility_manifest_ref`, `digest`, `published_at`.

## `GeneratedArtifact`

Поля: `generated_artifact_id`, `artifact_type`, `type_system_version`, `generator_id_and_version`, `language_or_protocol`, `compatibility_range`, `digest`, `provenance_ref`, `signature_ref?`, `published_at`.

## `ApplicationDefinition`

Поля: `application_id`, `version`, `ontology_compatibility`, `scope_refs`, `view_refs`, `query_refs`, `subscription_refs`, `action_refs`, `workflow_refs`, `automation_refs`, `agent_capability_refs`, `permission_policy_ref`, `purpose`, `ui_contract_refs`, `budget_profile_ref`, `audit_profile_ref`, `state`.

## `ApplicationRuntime`

Поля: `application_runtime_id`, `application_version_ref`, `runtime_identity_ref`, `deployment_ref`, `tenant_zone_scope`, `external_auth_ref?`, `active_grants`, `health_ref`, `state`.

## `ExternalAppAuth`

Поля: `external_app_auth_id`, `app_identity_ref`, `actor_ref?`, `audience`, `scopes`, `purpose`, `tenant_zone_scope`, `capability_grants`, `issued_at`, `expires_at`, `revocation_ref`, `policy_version`.

## `SolutionPackage`

Поля: `package_id`, `publisher_ref`, `name`, `description`, `current_release_channels`, `classification`, `provenance_ref`.

## `PackageVersion`

Поля: `package_id`, `version`, `content_manifest_digest`, `dependency_refs`, `compatibility_manifest_ref`, `migration_plan_ref?`, `verification_manifest_ref`, `publisher_signature_ref`, `released_at`, `revocation_status`.

## `PackageDependency`

Поля: `dependency_id`, `package_ref`, `version_range`, `resolved_version_and_digest`, `required_capabilities`, `optional`, `source_registry_ref`.

## `Installation`

Поля: `installation_id`, `package_version_ref`, `target_environment_ref`, `customization_overlay_ref?`, `permission_diff_ref`, `migration_run_ref?`, `verification_result_ref`, `approval_refs`, `state`, `installed_commit_ref?`.

## `CustomizationOverlay`

Поля: `overlay_id`, `base_package_version_ref`, `target_resource_refs`, `changes`, `owner_ref`, `compatibility_constraints`, `verification_refs`.

## `MigrationPlan`

Поля: `migration_plan_id`, `from_versions`, `to_versions`, `steps`, `preconditions`, `data_transform_refs`, `validation_contract`, `rollback_or_forward_recovery`, `estimated_blast_radius`, `approval_class`.

## `CompatibilityManifest`

Поля: `manifest_id`, `type_schema_ranges`, `api_event_ranges`, `ontology_ranges`, `action_effect_compatibility`, `workflow_automation_state_compatibility`, `runtime_capabilities`, `policy_requirements`, `known_incompatibilities`, `digest`.

## Инварианты

- Generated artifact не становится canonical schema.
- Package не переносит authority, secrets или live data.
- Installation и activation разделены.
- Overlay не меняет immutable base package.
- Dependency resolution фиксирует digest и registry source.
- External app grants ограничены actor/app/tenant/zone/purpose/audience/expiry.
