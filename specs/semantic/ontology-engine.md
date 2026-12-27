# Контракты Ontology Engine

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты Ontology Engine` |
|---|---|
| Status | CANONICAL semantic-engine boundary contracts. |
| Semantic owner | architecture/semantic/ontology-engine.md. |
| Canonical state owner | Ontology Registry; Canonical Ontology State. |
| Thin-waist role | YES — Query/Mutation/Transaction/CDC/Snapshot/History. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | valid_time и system_time применяются к world/data semantics; source/observation/retrieval time не подменяют commit order. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | ONT-01..ONT-03, QRY-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL semantic-engine boundary contracts**.  
Semantic owner: `architecture/semantic/ontology-engine.md`.  
State owners: Ontology Registry; Canonical Ontology State.  
Thin-waist role: YES — Query/Mutation/Transaction/CDC/Snapshot/History.  
Conforms to: `../contract-standard.md`.
Verification references: ONT-01..ONT-03, QRY-01.

## `OntologyQuery`

Поля: `query_id`, `schema_version_ref`, `subject_scope`, `selection`, `predicates`, `traversal`, `aggregation?`, `valid_time_selector`, `system_time_selector`, `consistency_requirement`, `freshness_requirement`, `purpose`, `policy_context_ref`, `result_limit`, `query_digest`.

## `Subscription`

Поля: `subscription_id`, `query_ref_or_digest`, `schema_version_ref`, `subscriber_identity_ref`, `purpose`, `policy_scope_ref`, `cursor`, `delivery_semantics`, `lease_expiry`, `state`, `created_at`.

Состояния: `CREATED -> ACTIVE -> PAUSED | REVOKED | EXPIRED -> CLOSED`.

## `Materialization`

Поля: `materialization_id`, `version`, `query_or_projection_digest`, `source_snapshot_ref`, `change_cursor`, `schema_version_ref`, `policy_partition_ref`, `state`, `freshness`, `coverage`, `integrity_manifest_ref`, `built_at`, `validated_at`.

## `OntologyMutation`

Поля: `mutation_id`, `mutation_type`, `schema_version_ref`, `target_refs_and_versions`, `normalized_payload`, `normalized_payload_hash`, `preconditions`, `actor_ref`, `agent_version_ref?`, `delegation_chain_ref?`, `purpose`, `policy_decision_ref`, `authorization_snapshot_ref`, `state`, `committed_versions?`, `trace_id`.

## `OntologyTransaction`

Поля: `transaction_id`, `owner_boundary_ref`, `mutation_refs`, `atomicity`, `isolation_requirement`, `precondition_set`, `authorization_snapshot_ref`, `state`, `commit_sequence?`, `result_refs`, `trace_id`.

`atomicity`: `ALL_OR_NOTHING | ITEM_ATOMIC_WITH_MANIFEST`.

## `BatchMutationResult`

Поля: `batch_id`, `transaction_ref`, `item_results`, `committed_item_refs`, `rejected_item_refs`, `conflict_item_refs`, `manifest_digest`, `completed_at`.

## `ChangeRecord`

Поля: `change_id`, `owner_ref`, `owner_sequence`, `aggregate_ref`, `aggregate_version`, `change_type`, `schema_version_ref`, `system_time`, `valid_time_effect?`, `causal_parent_ids`, `transaction_ref`, `lineage_ref`, `integrity_ref`.

## `OntologySnapshot`

Поля: `snapshot_id`, `owner_ref`, `schema_version_ref`, `high_water_marks`, `system_time`, `integrity_manifest_ref`, `classification_scope`, `created_by`, `created_at`.

Snapshot фиксирует системное состояние, но не заявляет полноту мира.

## `SchemaChange`

Поля: `schema_change_id`, `from_version`, `to_version`, `changes`, `compatibility_class`, `migration_plan_ref`, `backfill_policy`, `validation_contract_ref`, `rollback_or_forward_recovery_ref`, `world_branch_ref`, `approval_ref`, `state`.

## Инварианты

- Один aggregate version коммитится одним canonical owner.
- Policy проверяется при query, delivery и commit, а не только при создании запроса.
- Query/subscription/materialization не создают authority.
- Cross-owner операция не объявляется атомарной без реальной общей transaction boundary.
- Schema version и bitemporal selectors не теряются в API/SDK/tool adapters.
- CDC дублируем и переупорядочиваем; consumer обязан быть idempotent и sequence-aware.
