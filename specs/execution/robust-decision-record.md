# RobustDecisionRecord Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `RobustDecisionRecord Contract` |
|---|---|
| Status | OPTIONAL_PROFILE for distributionally robust / minimax-regret / tail-risk decision making. |
| Semantic owner | architecture/intelligence/robust-decision-profile.md. |
| Canonical state owner | Decision Ledger. |
| Thin-waist role | NO; records decision analysis behind existing Decision/Action boundaries. |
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
| Verification | ROB-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **OPTIONAL_PROFILE** for distributionally robust / minimax-regret / tail-risk decision making.
Semantic owner: `architecture/intelligence/robust-decision-profile.md`.
State owner: Decision Ledger.
Thin-waist role: NO; records decision analysis behind existing Decision/Action boundaries.
Conforms to: `../contract-standard.md`.
Verification references: `ROB-01`.

## Purpose

Represents a decision analysis performed under model ambiguity or tail-risk concerns without replacing base admissibility/authority rules.

## Required fields

`robust_decision_record_id, schema_version, decision_problem_ref, admissible_action_refs[], ambiguity_set_ref, ambiguity_set_construction, ambiguity_parameter_refs[], objective_family, loss_or_regret_ref, tail_risk_level?, candidate_results[], selected_action_ref?, sensitivity_analysis_ref, baseline_comparison_refs[], uncertainty, assumptions[], created_at, trace_ref, evidence_refs[]`.

`objective_family`: `WORST_CASE_EXPECTED_LOSS | MINIMAX_REGRET | CVAR | OTHER_DECLARED`.

## Invariants

1. Robust optimization operates only over already-admissible actions.
2. Ambiguity-set radius/shape has derivation, calibration or explicit heuristic status.
3. Distribution-shift detection alone does not define an ambiguity set.
4. Tail-risk estimates expose finite-sample/estimation uncertainty.
5. Robustness does not imply causal identification or factual certainty.
6. Decision analysis is not authority to execute; execution still requires `Action` governance.

## Verification

Reference optimization problems, ambiguity/sensitivity sweeps, comparison against Bayesian/simple conservative baselines, finite-sample stress tests and reproducibility of selected objective.
