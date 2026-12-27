# Trace / Span Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Trace / Span Contract` |
|---|---|
| Status | CANONICAL thin-waist trace/lineage contract. |
| Semantic owner | architecture/assurance/observability-lineage.md. |
| Canonical state owner | Trace Store. |
| Thin-waist role | YES — TraceRef / LineageRef. |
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
| Verification | OBS-01, AUD-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist trace/lineage contract**.
Semantic owner: `architecture/assurance/observability-lineage.md`.
State owner: Trace Store.
Thin-waist role: YES — `TraceRef / LineageRef`.
Conforms to: `../contract-standard.md`.
Verification references: `OBS-01`, `AUD-01`.

## Hierarchy

`Trace -> Span[]`, with spans for retrieval, context compilation, inference, tool/function calls, delegation, Action, workflow steps, policy decisions, external-effect reconciliation, evaluation, safety/runtime monitors and recovery.

## Trace fields

`trace_id, schema_version, root_subject_ref?, root_actor_ref?, started_at, ended_at?, lifecycle_state, deployment_manifest_ref, correlation_ref?, classification_ref, retained_artifact_policy_ref?, root_span_ref, causal_graph_digest?, created_at`.

## Span fields

`span_id, trace_id, parent_span_ref?, causal_parent_refs[], span_type, actor_ref?, agent_version_ref?, started_at, ended_at?, status, input_refs[], output_refs[], evidence_refs[], provenance_refs[], context_snapshot_ref?, model_ref?, tool_ref?, remote_task_ref?, action_ref?, workflow_ref?, policy_decision_refs[], event_refs[], resource_usage, error_code?, failure_detail_ref?, configuration_version_refs[], content_or_artifact_refs[], content_hashes[], replay_level, classification_ref`.

`replay_level`: `IDENTITY_ONLY | CONFIG_REPLAYABLE | INPUT_RECONSTRUCTABLE | FULL_DECLARED_REPLAY`.

## Invariants

1. Trace preserves causal parentage/happens-before information separately from wall-clock ordering.
2. Sensitive content is referenced/redacted according to policy rather than copied blindly.
3. A hash without retained/reconstructable content does not claim replayability.
4. Every consequential Action/PolicyDecision/review/effect/recovery operation is attributable through trace references.
5. Trace is append/versioned audit state; failures/attempts are not overwritten by later success.
6. Provider/model nondeterminism is recorded as such; trace cannot falsely claim deterministic replay.
7. Trace data classification/retention is independent of ordinary business-object retention and follows policy.
8. Trace can support process-conformance/safety-case reconstruction without becoming a new canonical business-state owner.

## Verification

Causal reconstruction under timestamp skew, missing-parent detection, replay-level tests, sensitive-data redaction, retry/failed-attempt preservation, artifact/hash consistency and source-to-outcome lineage reachability.
