# PolicyEvaluationRecord Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `PolicyEvaluationRecord Contract` |
|---|---|
| Status | CANONICAL profile contract for causal partial identification and off-policy evaluation. |
| Semantic owner | architecture/assurance/causal-policy-evaluation.md. |
| Canonical state owner | Causal Assessment Registry. |
| Thin-waist role | NO. |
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
| Verification | CAUS-01, CPE-01, CPE-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL profile contract** for causal partial identification and off-policy evaluation.
Semantic owner: `architecture/assurance/causal-policy-evaluation.md`.
State owner: Causal Assessment Registry.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `CAUS-01`, `CPE-01`, `CPE-02`.

## Purpose

Represents evidence about the expected effect/value of a target policy or procedure using observational, experimental or historical trajectories without pretending the counterfactual was observed.

## Required fields

`policy_evaluation_id, schema_version, behavior_policy_ref, target_policy_ref, target_population_ref, estimand_ref, causal_status, identification_assumptions[], identified_set_or_bounds?, estimator_family, estimator_version, nuisance_model_refs[], support_overlap_diagnostics, positivity_state, sample_snapshot_ref, uncertainty, sensitivity_analysis_ref?, extrapolation_state, result, created_at, trace_ref, evidence_refs[]`.

## Causal status

`ASSOCIATIONAL_ONLY | PARTIALLY_IDENTIFIED | POINT_IDENTIFIED`.

## Support state

`SUPPORTED | WEAK_SUPPORT | UNSUPPORTED_COUNTERFACTUAL_REGION`.

## Invariants

1. An OPE/counterfactual estimate is never an observed `Outcome` or `Evidence`.
2. Target-policy support outside behavior-policy support is surfaced, not silently extrapolated.
3. Point estimates require point-identification assumptions; otherwise retain bounds/identified sets.
4. Estimator family and nuisance models are versioned.
5. Promotion cannot rely on unsupported regions without a separately declared extrapolation model and review.
6. Policy evaluation cannot expand authority.

## Verification

Synthetic SCM/reference tests, overlap/positivity diagnostics, estimator stress tests, sensitivity analysis, repeated-split/held-out validation and online confirmation when required by the deployment profile.
