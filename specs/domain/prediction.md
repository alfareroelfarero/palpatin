# Prediction Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Prediction Contract` |
|---|---|
| Status | CANONICAL epistemic/evaluation type. |
| Semantic owner | architecture/data/formal-mathematical-foundations.md and architecture/assurance/outcome-calibration.md. |
| Canonical state owner | Epistemic Ledger. |
| Thin-waist role | YES through epistemic boundary; evaluated by assurance. |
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
| Verification | EPI-02, CAL-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL epistemic/evaluation type**.
Semantic owner: `architecture/data/formal-mathematical-foundations.md` and `architecture/assurance/outcome-calibration.md`.
State owner: Epistemic Ledger.
Thin-waist role: YES through epistemic boundary; evaluated by assurance.
Conforms to: `../contract-standard.md`.
Verification references: `EPI-02`, `CAL-01`.

## Purpose

A Prediction is a versioned forecast about a future/unknown outcome under a declared horizon and context. It is never an observed fact.

## Required fields

`prediction_id, schema_version, object_version, target_ref, target_definition_ref, prediction_horizon, issued_at, evaluation_window, context_snapshot_ref, belief_state_ref?, model_or_procedure_ref, model_or_procedure_version, output_type, probability_or_distribution?, credal_state?, nonprobabilistic_output?, assumption_refs[], calibration_profile_ref?, risk_guarantee_ref?, causal_status?, lifecycle_state, created_at, trace_ref, provenance_refs[]`.

`output_type`: `BINARY_PROBABILITY | CATEGORICAL_DISTRIBUTION | CONTINUOUS_DISTRIBUTION | INTERVAL_OR_SET | NONPROBABILISTIC`.

## Lifecycle

`DRAFT | ISSUED | HORIZON_STARTED | EVALUABLE | EVALUATED | VOID_INVALID_ASSUMPTION | RETIRED`.

## Invariants

1. Once the evaluation horizon starts, the issued predictive output is immutable; corrections create a new Prediction/version.

**Review candidate UO-038:** prospective evaluation binds the specific issued version and selection protocol before eligible outcome information can affect forecast selection. Pre-horizon amendments remain distinct versions; do not retrospectively select the best forecast among them. Separate retrospective research evaluation and prospective evidence. See [Outcome Calibration](../../architecture/assurance/outcome-calibration.md).
2. Prediction is not Evidence, Observation or Outcome.
3. Probabilistic outputs reference a declared calibration/evaluation profile; model confidence text is not substituted for probability.
4. Distribution-free/selective guarantees are represented by a scoped `RiskGuarantee`, not copied as generic confidence.
5. Causal forecasts retain causal status/assumptions separately from predictive accuracy.
6. Simulation-generated predictions remain explicitly simulated/analytical where applicable.
7. Evaluation uses the original immutable prediction and versioned outcome definition.

## Verification

Prediction immutability, horizon transition tests, proper-scoring reproducibility, calibration/risk-guarantee linkage, causal-status preservation and context/version replay.
