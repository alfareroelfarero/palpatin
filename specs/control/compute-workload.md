# Контракты вычислений и workload

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты вычислений и workload` |
|---|---|
| Status | CANONICAL compute boundary contracts. |
| Semantic owner | architecture/control/compute-plane.md. |
| Canonical state owner | Compute Control Plane. |
| Thin-waist role | YES — ComputeJob/ComputeArtifact. |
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
| Verification | CMP-01, BUD-01, SUP-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL compute boundary contracts**.  
Semantic owner: `architecture/control/compute-plane.md`.  
State owner: Compute Control Plane.  
Thin-waist role: YES — ComputeJob/ComputeArtifact.  
Conforms to: `../contract-standard.md`.
Verification references: CMP-01, BUD-01, SUP-01.

## `ComputeCapability`

Поля: `capability_id`, `version`, `input_schema_ref`, `output_schema_ref`, `execution_classes`, `determinism_class`, `declared_side_effects`, `required_data_classes`, `required_runtime_features`, `acceptance_contract_ref`.

## `ComputeRuntime`

Поля: `runtime_id`, `version`, `provider_ref`, `execution_classes`, `capabilities`, `identity_ref`, `artifact_digest`, `network_profile`, `isolation_profile`, `attestation_ref?`, `health_ref`, `state`.

## `ComputeProfile`

Поля: `profile_id`, `cpu_limit`, `memory_limit`, `gpu_class?`, `storage_limit`, `wall_time_limit`, `concurrency_limit`, `network_policy_ref`, `data_locality`, `precision_mode`, `checkpoint_policy`.

## `ComputeJob`

Поля: `job_id`, `logical_job_id`, `attempt`, `capability_ref`, `function_version_ref`, `input_refs_and_versions`, `runtime_ref`, `profile_ref`, `placement_ref`, `policy_decision_ref`, `budget_reservation_ref`, `artifact_manifest_ref`, `seed?`, `deadline`, `state`, `checkpoint_refs`, `result_refs`, `failure_or_unknown_reason?`, `trace_id`, `created_at`, `updated_at`.

## `ComputePolicy`

Поля: `compute_policy_id`, `version`, `allowed_runtimes`, `allowed_execution_classes`, `classification_rules`, `egress_rules`, `side_effect_rules`, `max_profiles`, `attestation_requirements`, `human_review_rules`.

## `ComputePlacement`

Поля: `placement_id`, `job_ref`, `candidate_runtimes`, `selected_runtime`, `zone_ref`, `reason_codes`, `data_locality_proof`, `policy_version`, `decided_at`, `expires_at`.

## `ComputeArtifact`

Поля: `artifact_id`, `digest`, `media_type`, `size`, `producer_job_ref`, `input_lineage_ref`, `runtime_digest`, `dependency_manifest_ref`, `scanner_status`, `completeness`, `created_at`, `retention_policy_ref`.

`completeness`: `PARTIAL | COMPLETE | REJECTED`.

## `WorkloadSpec`

Поля: `workload_spec_id`, `version`, `artifact_digest`, `entry_contract_ref`, `runtime_identity_ref`, `compute_profile_ref`, `placement_policy_ref`, `network_policy_ref`, `secret_binding_refs`, `health_contract_ref`, `scaling_policy_ref`, `upgrade_strategy_ref`, `rollback_strategy_ref`.

## `RuntimeAttestation`

Поля: `attestation_id`, `runtime_ref`, `artifact_digest`, `environment_measurement`, `identity_ref`, `policy_version`, `issued_at`, `expires_at`, `issuer_ref`, `verification_status`.

## Общие инварианты

- Admission и budget reservation предшествуют dispatch.
- `Function` не получает неявных side-effect capabilities.
- Artifact публикуется только по digest и после completeness/scanner checks.
- Remote timeout не трактуется как доказанный failure.
- Runtime report не мутирует canonical job state без validation/reconciliation.
- Scaling не расширяет authority и не обходит tenant/zone quotas.
