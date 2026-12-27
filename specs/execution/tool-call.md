# ToolCall Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ToolCall Contract` |
|---|---|
| Status | CANONICAL capability-invocation contract. |
| Semantic owner | architecture/intelligence/tool-capability-plane.md. |
| Canonical state owner | Tool Mediator. |
| Thin-waist role | YES with ToolCall / ToolResult / ToolArtifact capability boundary. |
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
| Verification | TOOL-01, SEC-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL capability-invocation contract**.
Semantic owner: `architecture/intelligence/tool-capability-plane.md`.
State owner: Tool Mediator.
Thin-waist role: YES with `ToolCall / ToolResult / ToolArtifact` capability boundary.
Conforms to: `../contract-standard.md`.
Verification references: `TOOL-01`, `SEC-02`.

## Required fields

`tool_call_id, schema_version, logical_group_ref?, session_ref, agent_version_ref, tool_ref, tool_version_ref, tool_manifest_digest, normalized_arguments_digest, arguments_or_ref, actor_ref, runtime_identity_ref, authority_scope_ref, purpose_ref, policy_decision_ref, secret_lease_refs[], sandbox_attestation_ref, resource_budget_reservation_ref?, idempotency_key?, side_effect_class, requested_at, started_at?, finished_at?, lifecycle_state, tool_result_or_artifact_ref?, taint_labels[], error_code?, failure_detail_ref?, retry_of_ref?, trace_ref`.

## Lifecycle

`REQUESTED | VALIDATING | AUTH_PENDING | AUTHORIZED | RUNNING | SUCCEEDED | FAILED | TIMED_OUT | CANCELLED | DENIED`.

**Review candidate UO-066:** align with State Machines' EFFECT_UNKNOWN alternative. A local TIMED_OUT report is distinct from confirmed effect failure. Retain the attempt, effect and reservation references needed for reconciliation and governed retry. Review enum compatibility before promotion.

Retry is a new attempt linked to the same logical call/idempotency scope when applicable.

## Invariants

1. Model-generated arguments are untrusted until schema/policy/authority validation.
2. Tool credentials/secrets are never exposed to the model through contract payloads.
3. Registry presence/tool description does not grant invocation authority.
4. Side-effecting tools follow Action/effect semantics or are explicitly classified as safe read-only functions; a tool cannot become a hidden mutation bypass.
5. Repeated idempotency key cannot multiply a declared one-logical-effect operation.
6. Retry preserves prior attempt history and consumes budget according to policy.
7. ToolResult/ToolArtifact is untrusted content and not domain Observation or canonical state until an owning component performs a separate Evidence-linked validation/promotion.
8. Timeouts and unknown external side effects remain distinguishable from confirmed failure/success.
9. Manifest digest, publisher revocation, schemas, endpoint and sandbox attestation are revalidated before execution; rug-pull invalidates stale approval.

## Verification

Schema/prompt-injection tests, authorization/credential isolation, duplicate/retry behavior, side-effect classification, budget accounting, timeout/effect uncertainty and result-to-canonical-state mediation.
