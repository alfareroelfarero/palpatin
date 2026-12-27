# CalibrationResult Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `CalibrationResult Contract` |
|---|---|
| Status | CANONICAL assurance contract. |
| Semantic owner | architecture/assurance/outcome-calibration.md. |
| Canonical state owner | Calibration Service. |
| Thin-waist role | NO; referenced by routing/review/risk profiles. |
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
| Verification | CAL-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL assurance contract**.
Semantic owner: `architecture/assurance/outcome-calibration.md`.
State owner: Calibration Service.
Thin-waist role: NO; referenced by routing/review/risk profiles.
Conforms to: `../contract-standard.md`.
Verification references: `CAL-01`.

## Purpose

Represents a versioned evaluation of probabilistic prediction quality/calibration over a declared population/window. It is not a generic model confidence record.

## Required fields

`calibration_result_id, schema_version, target_type, target_ref, model_or_procedure_version, domain_or_task_class, population_definition_ref, sample_window, evaluation_snapshot_ref, prediction_count, outcome_count, missing_outcome_count, proper_score_results, calibration_diagnostics, uncertainty, calibration_support_state, drift_state, stratification_refs[], evaluator_version, created_at, trace_ref, evidence_refs[]`.

`proper_score_results` may include Brier, log score, CRPS or another justified proper score with units/domain.

`calibration_diagnostics` may include reliability curves/bins/ECE, but those remain diagnostics rather than universal primary objectives.

`calibration_support_state`: `SUFFICIENT | SPARSE | INSUFFICIENT | INVALID_LEAKAGE | INVALID_SHIFT`.

## Invariants

1. Evaluation uses immutable issued Predictions and versioned Outcome definitions.
2. Sample size/population/uncertainty are explicit; sparse strata do not receive precise-looking guarantees.
3. Proper scoring and calibration diagnostics remain distinct quantities.
4. CalibrationResult may inform routing/review thresholds but never rewrites historical Evidence/Predictions.
5. Distribution shift may invalidate applicability without implying the model definitely degraded.
6. A distribution-free finite-sample guarantee, when used, is a separate `RiskGuarantee` artifact.
7. Development/selection data are not automatically independent confirmation evidence.

## Verification

Reference metric tests, immutable prediction/outcome replay, stratified support checks, leakage/shift invalidation, uncertainty computation tests and routing-threshold evidence linkage.
