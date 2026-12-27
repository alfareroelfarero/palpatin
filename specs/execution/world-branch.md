# Контракты ветвления и сценариев

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты ветвления и сценариев` |
|---|---|
| Status | CANONICAL branch/scenario contracts. |
| Semantic owner | architecture/execution/world-branching-scenarios.md. |
| Canonical state owner | World Branch Registry; Scenario Runtime Store. |
| Thin-waist role | YES — WorldBranch/ScenarioState/MergeProposal. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time, causation/correlation и owner commit sequence обязательны; WorldReadFence/effect time применяются по типу операции. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | BR-01..BR-02, SCN-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL branch/scenario contracts**.  
Semantic owner: `architecture/execution/world-branching-scenarios.md`.  
State owners: World Branch Registry; Scenario Runtime Store.  
Thin-waist role: YES — WorldBranch/ScenarioState/MergeProposal.  
Conforms to: `../contract-standard.md`.
Verification references: BR-01..BR-02, SCN-01.

## `WorldCommit`

Поля: `world_commit_id`, `parent_commit_ids`, `tree_digest`, `resource_version_refs`, `schema_version_refs`, `dependency_lock_ref`, `author_ref`, `created_at`, `signature_ref?`, `lineage_ref`.

## `WorldBranch`

Поля: `world_branch_id`, `name`, `base_commit_ref`, `head_commit_ref`, `owner_ref`, `purpose`, `resource_scopes`, `state`, `production_side_effect_authority=false`, `created_at`, `updated_at`.

`production_side_effect_authority` для branch всегда false; поле присутствует для явной проверки, а не для переключения.

## `BranchDiff`

Поля: `diff_id`, `from_commit_ref`, `to_commit_ref`, `schema_changes`, `data_binding_changes`, `ontology_changes`, `function_action_changes`, `agent_tool_changes`, `procedure_workflow_automation_changes`, `application_package_changes`, `permission_diff`, `migration_diff`, `threat_diff`, `verification_diff`, `blast_radius`.

## `BranchConflict`

Поля: `conflict_id`, `branch_ref`, `base_ref`, `resource_ref`, `conflict_class`, `competing_versions`, `semantic_effect`, `resolution_state`, `resolver_ref?`, `resolution_ref?`.

## `BranchReview`

Поля: `review_id`, `branch_ref`, `head_digest`, `base_commit_ref`, `reviewer_ref`, `role`, `policy_version`, `verification_manifest_ref`, `decision`, `conditions`, `expires_at`, `signature_ref`, `created_at`.

## `MergeProposal`

Поля: `merge_proposal_id`, `branch_ref`, `head_digest`, `target_ref`, `target_version`, `diff_ref`, `review_refs`, `migration_plan_ref`, `verification_manifest_ref`, `authorization_snapshot_ref`, `state`, `result_commit_ref?`, `trace_id`.

## `WorldStateSnapshot`

Поля: `world_state_snapshot_id`, `world_commit_ref`, `ontology_snapshot_ref`, `canonical_state_snapshot_refs`, `evidence_high_water_marks`, `system_time`, `valid_time_selector`, `coverage_ref`, `integrity_manifest_ref`.

## `ScenarioState`

Поля: `scenario_id`, `base_world_state_snapshot_ref`, `scenario_branch_parent_ref?`, `assumptions`, `intervention_graph_ref`, `state_delta_ref`, `simulated_event_refs`, `simulation_method_refs`, `uncertainty_ref`, `state`, `created_by`, `created_at`.

## `ScenarioActionReceipt`

Поля: `scenario_action_receipt_id`, `scenario_id`, `simulated_action_definition_ref`, `input_state_version`, `normalized_intent_hash`, `simulated_effect`, `output_state_version`, `method_ref`, `limitations`, `trace_id`.

Receipt обязательно маркируется `SIMULATED`; он несовместим с `EffectReceipt` реального Action.

## Инварианты

- Rebase меняет head digest и инвалидирует старые approvals.
- Merge публикует definitions, но не вызывает внешний side effect.
- Scenario state никогда не становится canonical Observation через merge.
- Branch/scenario scope обязателен в cache, query, trace и tool invocation.
- Rollback создаёт новый commit; historical commits и audit immutable.
