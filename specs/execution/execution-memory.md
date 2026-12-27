# ExecutionMemory Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ExecutionMemory Contract` |
|---|---|
| Status | CANONICAL long-horizon execution-state contract. |
| Semantic owner | architecture/data/execution-procedural-memory.md and architecture/intelligence/agent-runtime.md. |
| Canonical state owner | Execution Memory Manager. |
| Thin-waist role | NO; session/runtime working state. |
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
| Verification | MEM-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL long-horizon execution-state contract**.
Semantic owner: `architecture/data/execution-procedural-memory.md` and `architecture/intelligence/agent-runtime.md`.
State owner: Execution Memory Manager.
Thin-waist role: NO; session/runtime working state.
Conforms to: `../contract-standard.md`.
Verification references: `MEM-01`.

## Purpose

Persists long-horizon task execution as an explicit DAG/tree with checkpoints and branch validity so work can resume without treating chat transcript/provider memory as canonical execution state.

## Required fields

`execution_memory_id, schema_version, object_version, session_ref, root_node_ref, active_path_refs[], node_refs[], checkpoint_refs[], compressed_branch_refs[], failed_branch_refs[], current_subgoal_ref?, revision, resource_budget_ref?, lifecycle_state, created_at, updated_at, trace_ref`.

Each node records:

`node_id, parent_refs[], node_type, subgoal_or_task_ref, pre_state_ref?, input_refs[], output_refs[], context_snapshot_refs[], tool_or_action_refs[], trace_refs[], validity_state, failure_state?, integration_state, compression_summary_ref?, created_at, completed_at?`.

`validity_state`: `ACTIVE_VALID | COMPLETED_VALID | FAILED | SUPERSEDED | QUARANTINED`.

`integration_state`: `ISOLATED | ELIGIBLE | INTEGRATED | REJECTED`.

## Invariants

1. Only validated/eligible active-path or explicitly integrated branch state enters working context automatically.
2. Failed/quarantined branch artifacts cannot contaminate the active state without an explicit integration decision.
3. Checkpoint identifies a valid durable cut with enough version/context refs for declared resume semantics.
4. Compression may reduce working representation but cannot destroy canonical Evidence/Action/Trace/Decision lineage.
5. Resume does not depend on hidden provider memory.
6. Revision creates explicit version/state transitions; prior branch history remains reconstructable.
7. Hierarchical decomposition preserves authority/budget constraints independently of memory structure.
8. A node result/model summary is not canonical world truth merely because it is stored in ExecutionMemory.

## Verification

Crash/resume, valid-cut reconstruction, failed-branch contamination, revision history, compression lineage, active-path eligibility and budget/authority propagation tests.
