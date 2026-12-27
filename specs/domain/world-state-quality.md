# WorldStateQuality Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `WorldStateQuality Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/data/world-state-quality.md. |
| Canonical state owner | Evidence Assurance Registry; DERIVED from canonical inputs. |
| Thin-waist role | NO; referenced by Belief/Query/Context. |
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
| Verification | MAT-03, QRY-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/data/world-state-quality.md`.
State owner: Evidence Assurance Registry; DERIVED from canonical inputs.
Thin-waist role: NO; referenced by Belief/Query/Context.
Conforms to: `../contract-standard.md`.
Verification references: `MAT-03`, `QRY-01`.

## Purpose

Represents structured quality/coverage state for a world-model assertion or projection. It is explicitly **not** a universal confidence scalar.

## Required fields

`world_state_quality_id, schema_version, subject_or_scope_ref, snapshot_ref, coverage, freshness, provenance_completeness, source_model_quality, dependence_uncertainty, contradiction_state, calibration_support, drift_state, missingness_or_censoring_state?, observation_model_refs[], source_model_refs[], scoring_policy_ref?, task_specific_projection?, created_at, trace_ref, provenance_refs[]`.

## Rules

1. The canonical object is a vector/structured record.
2. `missing evidence != negative evidence` unless an observation/coverage model makes absence informative.
3. Stale data is never silently equivalent to current data.
4. Copied/downstream reports sharing provenance do not count as independent support by default.
5. Contradiction and UNKNOWN remain first-class states.
6. A task-specific scalar `q_task` requires a versioned scoring policy, declared units/domain and validation evidence.
7. Drift indicates distribution/source/measurement change; it does not by itself prove downstream performance degradation.
8. Quality metadata is attributable to source/configuration/inference versions.

## Verification

Vector completeness, task-scalar provenance, stale/coverage behavior, duplicate-provenance tests, observation-model negative-evidence tests and drift-vs-performance separation.
