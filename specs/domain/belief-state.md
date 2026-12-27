# BeliefState Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `BeliefState Contract` |
|---|---|
| Status | CANONICAL derived projection. |
| Semantic owner | architecture/core/temporal-epistemic-kernel.md and architecture/data/state-consistency.md. |
| Canonical state owner | DERIVED — Belief Projector; never an independent system of record. |
| Thin-waist role | YES — epistemic/query boundary. |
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
| Verification | EPI-03, TMP-01, PROJ-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL derived projection**.
Semantic owner: `architecture/core/temporal-epistemic-kernel.md` and `architecture/data/state-consistency.md`.
State owner: DERIVED — Belief Projector; never an independent system of record.
Thin-waist role: YES — epistemic/query boundary.
Conforms to: `../contract-standard.md`.
Verification references: `EPI-03`, `TMP-01`, `PROJ-01`.

## Purpose

A `BeliefState` is a reproducible as-of projection over versioned canonical inputs under a declared policy and inference envelope.

## Required fields

`belief_state_id, schema_version, projection_version, subject_or_scope_ref, as_of_valid_time, as_of_system_time, policy_scope_ref, source_snapshot_refs[], claim_refs[], hypothesis_refs[], prediction_refs[], world_state_quality_ref, contradiction_refs[], unknown_refs[], logical_state_summary, probabilistic_state_refs[], credal_state_refs[], heuristic_score_refs[], causal_status_summary?, constructed_by, inference_profile_ref, configuration_version_refs[], provenance_refs[], content_hash, created_at, trace_ref`.

## Invariants

1. `BeliefState = F(canonical_snapshot, time_cut, policy, inference_version)` and is reproducible relative to that envelope.
2. Knowledge retrieved after `as_of_system_time` cannot influence the projection.

**Review candidate UO-041:** the derived BeliefState projector consumes only inputs admitted by the shared historical rule in [Temporal Consistency](../../architecture/data/temporal-consistency.md); propagate the declared replay limitations into the result.
3. Contradiction and UNKNOWN remain explicit; they are not collapsed into one confidence scalar.
4. Probability/credal state exists only where a declared inference model justifies it.
5. `WorldStateQuality` remains structured/vector-valued unless a versioned task-specific projection is referenced.
6. Derived projections cannot become competing canonical owners.
7. Policy filtering occurs before exposure to a model or caller.

## Verification

Historical replay, future-leakage tests, projection-equivalence tests, policy/non-interference checks, provenance reconstruction and typed uncertainty preservation.
