# ContextFidelityEvaluation Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ContextFidelityEvaluation Contract` |
|---|---|
| Status | CANONICAL profile contract for context compression/summarization. |
| Semantic owner | architecture/intelligence/context-decision-fidelity.md. |
| Canonical state owner | Evaluation Service; DERIVED assurance state. |
| Thin-waist role | NO; evaluates ContextSnapshot representations without redefining them. |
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
| Verification | CTX-03.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL profile contract** for context compression/summarization.
Semantic owner: `architecture/intelligence/context-decision-fidelity.md`.
State owner: Evaluation Service; DERIVED assurance state.
Thin-waist role: NO; evaluates `ContextSnapshot` representations without redefining them.
Conforms to: `../contract-standard.md`.
Verification references: `CTX-03`.

## Purpose

Tests whether a compressed/summarized context preserves decision-relevant, policy-relevant, epistemic and provenance semantics relative to a source context.

## Required fields

`context_fidelity_evaluation_id, schema_version, source_context_snapshot_ref, compressed_context_snapshot_ref, compression_method_ref, compression_version, task_or_decision_function_ref, protected_property_refs[], comparison_protocol_ref, epistemic_fidelity_state, provenance_fidelity_state, policy_fidelity_state, decision_fidelity_state, downstream_disagreement_metrics?, decision_loss_or_regret?, compression_ratio, failure_refs[], evaluated_at, trace_ref, evidence_refs[]`.

Fidelity states: `PASS | FAIL | INDETERMINATE | INSUFFICIENT_SUPPORT`.

## Invariants

1. Semantic similarity alone is insufficient for qualification.
2. Material contradiction, UNKNOWN, causal status, caveats and policy exceptions must survive when decision-relevant.
3. A compressed context that changes required refusal/review/escalation behavior fails policy fidelity.
4. High-impact failure triggers fallback to a less-compressed/original evidence path.

**Review candidate UO-083:** when fidelity is a required high-impact admission condition, FAIL, INDETERMINATE and INSUFFICIENT_SUPPORT require a less-compressed/original authorized fallback or typed abstention. Fallback does not expand disclosure permission or reconstruct unavailable data.
5. Compression artifact is derived working state, never canonical Evidence.
6. Evaluation is scoped to declared task/decision functions; it is not a universal guarantee of summary quality.

## Verification

Differential full-vs-compressed decision tests, policy/refusal invariance tests, epistemic/provenance preservation checks, adversarial omission cases and compression-ratio versus downstream-loss curves.
