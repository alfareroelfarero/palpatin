# AgentVersion Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `AgentVersion Contract` |
|---|---|
| Status | CANONICAL immutable agent-configuration contract. |
| Semantic owner | architecture/intelligence/agent-runtime.md. |
| Canonical state owner | Agent/Model Registry. |
| Thin-waist role | NO; referenced by Session/Decision/Trace. |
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
| Verification | AGT-01, SUP-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL immutable agent-configuration contract**.
Semantic owner: `architecture/intelligence/agent-runtime.md`.
State owner: Agent/Model Registry.
Thin-waist role: NO; referenced by Session/Decision/Trace.
Conforms to: `../contract-standard.md`.
Verification references: `AGT-01`, `SUP-02`.

## Required fields

`agent_id, agent_version_id, schema_version, parent_version_ref?, created_at, created_by_ref, lifecycle_state, instruction_or_policy_prompt_ref?, context_compiler_profile_ref, model_routing_profile_ref, default_model_profile_refs[], allowed_tool_or_capability_refs[], memory_profile_refs[], resource_budget_profile_ref, delegation_profile_ref?, action_policy_profile_ref, evaluation_profile_refs[], deployment_compatibility_refs[], configuration_digest, provenance_refs[], approval_refs[], trace_ref`.

## Lifecycle

`DRAFT | VALIDATED | PUBLISHED | ACTIVE | DEPRECATED | REVOKED`.

## Invariants

1. Published AgentVersion is immutable; changes create a new version.
2. Instructions/prompts are behavior configuration, never an authorization/security boundary.
3. Allowed capability list is an upper configuration bound; effective runtime authority is still policy/intersection based.
4. AgentVersion cannot own canonical world state.
5. Provider/model substitution behind declared routing contracts does not mutate AgentVersion semantics unless configuration/profile version changes.
6. Evaluation/promotion evidence is version-linked and does not rewrite prior versions.
7. Revoked AgentVersion cannot begin new governed Sessions unless an explicit emergency/recovery exception exists.

## Verification

Immutability/digest tests, prompt-vs-authority isolation, capability ceiling, version activation/revocation, deployment compatibility and historical replay.
