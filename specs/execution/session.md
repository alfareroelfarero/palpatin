# Session Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Session Contract` |
|---|---|
| Status | CANONICAL execution contract. |
| Semantic owner | architecture/intelligence/agent-runtime.md. |
| Canonical state owner | Agent Runtime. |
| Thin-waist role | NO; binds context, budget, model/tool calls and trace. |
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
| Verification | AGT-02, BUD-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL execution contract**.
Semantic owner: `architecture/intelligence/agent-runtime.md`.
State owner: Agent Runtime.
Thin-waist role: NO; binds context, budget, model/tool calls and trace.
Conforms to: `../contract-standard.md`.
Verification references: `AGT-02`, `BUD-01`.

## Purpose

A Session binds one governed execution/conversation stream to a concrete `AgentVersion`, actor/policy context and resource budget. It is working/execution state, not canonical world truth.

## Required fields

`session_id, schema_version, object_version, agent_ref, agent_version_ref, actor_ref, authority_scope_ref, purpose_ref, initial_policy_decision_ref, resource_budget_ref, lifecycle_state, terminal_reason?, current_execution_memory_ref?, active_context_snapshot_ref?, active_capability_refs[], created_at, updated_at, terminal_at?, trace_ref, deployment_manifest_ref`.

Message/turn content may be represented as ordered event/artifact refs; platform truth is never derived from ordering text alone.

## Lifecycle

`CREATED | RUNNING | WAITING_TOOL | WAITING_REVIEW | WAITING_EVENT | COMPLETED | FAILED | CANCELLED | BUDGET_EXHAUSTED`.

**Review candidate UO-067:** align with State Machines' DEADLINE_EXCEEDED alternative, either a distinct state or a versioned lossless terminal-reason mapping. Ending the local Session does not close external effects or outstanding budget liabilities; retain their references and independent reconciliation.

## Invariants

1. Session state is not canonical world state.
2. Durable facts/decisions/actions are promoted only through their governed contracts.
3. Session cannot gain authority from model output or newly discovered tools; effective authority is locally mediated.
4. Budget usage persists across retries/branches according to budget policy.
5. Terminal session state is immutable except append-only audit/reconciliation metadata.
6. Session restart/resume references valid durable execution/checkpoint state, not hidden provider memory.
7. Active context/tool definitions are versioned/traceable and may change only through explicit execution transitions.
8. Provider outage may move the session to degraded/failure/wait behavior without corrupting canonical state.

## Verification

Lifecycle transitions, terminal immutability, budget exhaustion, provider-degraded behavior, restart/resume, authority preservation and no-world-truth-from-session tests.
