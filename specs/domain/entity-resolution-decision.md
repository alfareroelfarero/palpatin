# EntityResolutionDecision Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `EntityResolutionDecision Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/data/entity-resolution.md. |
| Canonical state owner | Identity Mastering Service. |
| Thin-waist role | NO; canonical identity decision referenced by Entity/Belief projections. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | valid_time и system_time применяются к world/data semantics; source/observation/retrieval time не подменяют commit order. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | Только typed logical support, probability/distribution, credal set, heuristic score, calibration support, causal status или measurement uncertainty; universal confidence запрещён. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | ER-01, ER-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/data/entity-resolution.md`.
State owner: Identity Mastering Service.
Thin-waist role: NO; canonical identity decision referenced by Entity/Belief projections.
Conforms to: `../contract-standard.md`.
Verification references: `ER-01`, `ER-02`.

## Purpose

Represents a governed decision about membership of source records in a canonical identity partition. Pairwise scores may support inference but do not define identity by themselves.

## Required fields

`entity_resolution_decision_id, schema_version, partition_version_before, partition_version_after?, record_refs[], candidate_block_ref?, decision_type, posterior_or_credal_state?, heuristic_scores[], loss_profile_ref, threshold_policy_ref?, evidence_refs[], feature_or_signal_summary?, inference_model_ref, inference_model_version, assumption_refs[], proposed_by, reviewed_by?, review_requirement, status, created_at, committed_at?, reversible_from_ref?, trace_ref, provenance_refs[]`.

## Decision types

`MERGE | SPLIT | KEEP_SEPARATE | POSSIBLE_MATCH | SUPERSEDE | UNEVALUATED`.

## Status

`PROPOSED | REVIEW_REQUIRED | COMMITTED | REJECTED | REVOKED`.

## Invariants

1. Committed canonical identity assignments form an equivalence relation/partition: reflexive, symmetric and transitive.
2. Pairwise candidate blocking is a computational optimization; a blocking miss is not proof of different identity.
3. Original source/evidence identities remain immutable/addressable through mastering revisions.
4. False-merge and false-split costs are declared through a versioned loss profile.
5. High-impact ambiguous decisions may remain `POSSIBLE_MATCH`/`UNEVALUATED` or require review rather than forced merge.
6. Posterior/credal uncertainty is distinct from heuristic matching scores.
7. Merge/split is reversible through a new versioned decision; history is never destructively rewritten.
8. Entity resolution cannot grant authorization or elevate source reliability.

## Verification

Partition/transitivity property tests, reversible merge/split, blocking-miss tests, held-out/synthetic linkage evaluation, threshold/loss provenance and high-impact review behavior.
