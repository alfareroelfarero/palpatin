# ProcessConformanceResult Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ProcessConformanceResult Contract` |
|---|---|
| Status | CANONICAL profile contract for object-centric process conformance. |
| Semantic owner | architecture/assurance/process-conformance.md. |
| Canonical state owner | Process Assurance Registry; DERIVED analytics state. |
| Thin-waist role | NO; derived assurance artifact. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | evaluation/observation window и system_time фиксируются; изменение population, assumptions или evidence invalidates result where declared. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | Только typed logical support, probability/distribution, credal set, heuristic score, calibration support, causal status или measurement uncertainty; universal confidence запрещён. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | PROC-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL profile contract** for object-centric process conformance.
Semantic owner: `architecture/assurance/process-conformance.md`.
State owner: Process Assurance Registry; DERIVED analytics state.
Thin-waist role: NO; derived assurance artifact.
Conforms to: `../contract-standard.md`.
Verification references: `PROC-01`.

## Purpose

Represents a reproducible comparison between observed object-centric execution and a declared process model/constraint set.

## Required fields

`process_conformance_id, schema_version, process_model_ref, process_model_version, event_log_snapshot_ref, object_scope_refs[], causal_order_semantics, conformance_method, method_version, result_state, deviation_refs[], data_quality_issue_refs[], bottleneck_metrics?, uncertainty?, created_at, trace_ref, lineage_refs[]`.

`result_state`: `CONFORMANT | DEVIATION_FOUND | INDETERMINATE | DATA_QUALITY_INVALID`.

Each deviation records `deviation_id, constraint_or_model_ref, involved_event_refs[], involved_object_refs[], deviation_type, severity_class?, explanation, evidence_refs[]`.

## Invariants

1. Event-log projection is derived from canonical events/trace; it does not become state owner.
2. Happens-before/causal references dominate naive wall-clock sorting when they disagree.
3. Missing/duplicate/corrupt telemetry may yield `DATA_QUALITY_INVALID`, not a fabricated business deviation.
4. Predictive/prescriptive process output remains analysis, not an Action or causal effect.
5. Conformance method/model version is reproducible.

## Verification

Synthetic conformant/deviant traces, corruption tests, deterministic log reconstruction, method-version replay and event/object reference integrity.
