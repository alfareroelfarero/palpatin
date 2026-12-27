# Workflow Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Workflow Contract` |
|---|---|
| Status | CANONICAL durable-process contract. |
| Semantic owner | architecture/execution/workflows-automation.md with state semantics from architecture/execution/state-machines.md. |
| Canonical state owner | Workflow Runtime. |
| Thin-waist role | NO; uses Action/Event/Trace thin-waist contracts. |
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
| Verification | WF-01, ACT-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL durable-process contract**.
Semantic owner: `architecture/execution/workflows-automation.md` with state semantics from `architecture/execution/state-machines.md`.
State owner: Workflow Runtime.
Thin-waist role: NO; uses Action/Event/Trace thin-waist contracts.
Conforms to: `../contract-standard.md`.
Verification references: `WF-01`, `ACT-01`.

## WorkflowDefinition

`workflow_resource_ref, workflow_version_ref, schema_version, trigger_types[], state_model_ref, nodes_or_states[], transition_refs[], guard_refs[], retry_policy_ref, timeout_and_deadline_policy_ref, fairness_or_progress_assumptions[], allowed_child_capabilities[], authority_ceiling_ref, budget_composition_ref, runtime_assurance_policy_refs[], terminal_state_set, created_by_ref, approval_refs[], provenance_refs[]`.

## WorkflowInstance

`workflow_instance_id, schema_version, workflow_resource_ref, workflow_version_ref, lifecycle_state, current_state, state_version, input_refs[], child_execution_refs[], waiting_condition?, deadline?, retry_attempt_refs[], actor_context_ref, policy_decision_refs[], resource_budget_ref?, runtime_assurance_state_ref?, created_at, updated_at, terminal_result_ref?, failure_ref?, trace_ref`.

## Lifecycle

`CREATED | RUNNING | WAITING_EVENT | WAITING_HUMAN | WAITING_CHILD | SUSPENDED | COMPLETED | FAILED | CANCELLED`.

**Review candidate UO-020:** align the lifecycle with [State Machines](../../architecture/execution/state-machines.md), which explicitly includes WAITING_RECONCILIATION. Preserve it as a distinct state or a versioned lossless tagged representation with pending Action/effect references and deadlines. Do not equate it with terminal business completion. The local status report described in synthesis 008 is a separate observable, not an implicit terminal workflow transition.

## Invariants

1. Workflow state is durable and independent of chat/model hidden memory.
2. Undefined transitions are forbidden, not coerced.
3. Duplicate signals/events cannot create duplicate logical transitions.
4. Retry is an explicit new attempt preserving prior history and bounded by policy/budget.
5. Every nonterminal state has an enabled transition, durable wait/deadline/human dependency, or explicit suspension; liveness claims declare fairness/external assumptions.
6. Terminal business state cannot silently reopen/mutate outside an explicit new governed transition model.
7. Child capability/authority does not exceed parent ceiling; decomposition cannot manufacture budget.
8. Sequence-dependent runtime assurance may deny an otherwise local transition.
9. External uncertain effects keep the workflow in a reconcilable explicit state rather than blindly retrying.
10. Crash/restart resumes from a valid durable cut/checkpoint.

## Verification

State reachability/dead-state checks, Petri/TLA+/property analysis where selected, duplicate-event/idempotency, crash/restart, retry/deadline behavior, authority/budget composition and runtime-assurance sequence tests.
