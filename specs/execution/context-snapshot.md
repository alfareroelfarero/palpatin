# ContextSnapshot Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ContextSnapshot Contract` |
|---|---|
| Status | CANONICAL thin-waist context contract. |
| Semantic owner | architecture/intelligence/context-retrieval.md. |
| Canonical state owner | Context Compiler; DERIVED working state, never canonical world state. |
| Thin-waist role | YES — permission-safe information delivery boundary. |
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
| Verification | CTX-01, CTX-02, SEC-03.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist context contract**.
Semantic owner: `architecture/intelligence/context-retrieval.md`.
State owner: Context Compiler; DERIVED working state, never canonical world state.
Thin-waist role: YES — permission-safe information delivery boundary.
Conforms to: `../contract-standard.md`.
Verification references: `CTX-01`, `CTX-02`, `SEC-03`.

## Purpose

Immutable description of the exact governed context exposed to a model invocation, deterministic reasoning step or evaluation step.

## Required fields

`context_snapshot_id, schema_version, snapshot_version, session_ref?, execution_step_ref, actor_ref, policy_decision_ref, purpose_ref, source_belief_state_ref?, ordered_sections[], included_object_refs[], included_evidence_refs[], included_claim_refs[], tool_or_capability_refs[], world_state_quality_refs[], contradiction_refs[], unknown_refs[], probabilistic_or_credal_refs[], heuristic_score_refs[], retrieval_query_refs[], compiler_version, ranking_or_selection_profile_ref, compression_profile_ref?, context_fidelity_evaluation_ref?, token_or_size_estimate, classification_summary, redaction_decision_refs[], egress_decision_ref?, retained_content_ref_or_reconstruction_recipe, content_hash, created_at, trace_ref`.

Each ordered section records its semantic type, source refs, provenance refs and whether content is verbatim, structured, derived or compressed.

## Invariants

1. Snapshot is immutable after use; a changed context is a new snapshot.
2. Unauthorized data is filtered before inclusion/model egress.
3. `BOTH`, `UNKNOWN`, causal status and material provenance dependence survive when decision-relevant.
4. A generic confidence scalar is not substituted for typed epistemic/quality objects.
5. Hash-only identity does not claim replay if retained/reconstructable content is unavailable.
6. Compression/summarization is derived context, not canonical Evidence; high-impact compression may require `ContextFidelityEvaluation`.
7. Snapshot records enough version/configuration identity for its declared replay level.
8. Model/provider hidden memory is never required to reconstruct the platform-owned context envelope.

## Verification

Permission/non-interference, replay-level checks, omission/contamination tests, epistemic/provenance preservation, compression differential tests, context-size limits and egress/redaction policy enforcement.
