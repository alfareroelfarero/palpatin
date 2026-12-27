# TrajectoryEvaluation Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `TrajectoryEvaluation Contract` |
|---|---|
| Status | CANONICAL assurance contract. |
| Semantic owner | architecture/assurance/trajectory-evaluation.md. |
| Canonical state owner | Trajectory Evaluation Service. |
| Thin-waist role | NO; evaluates execution traces. |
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
| Verification | EVAL-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL assurance contract**.
Semantic owner: `architecture/assurance/trajectory-evaluation.md`.
State owner: Trajectory Evaluation Service.
Thin-waist role: NO; evaluates execution traces.
Conforms to: `../contract-standard.md`.
Verification references: `EVAL-02`.

## Purpose

Represents evaluation of an execution trajectory, including hard invariant failures and soft/statistical quality. A correct final answer does not pass if the path violated a mandatory invariant.

## Required fields

`trajectory_evaluation_id, schema_version, trace_ref, session_ref?, deployment_manifest_ref?, evaluator_ref, evaluator_version, evaluation_profile_ref, eligible_population_ref?, hard_predicate_results[], soft_metric_results[], span_findings[], violated_invariant_refs[], near_miss_refs[], evidence_refs[], severity_summary, uncertainty?, evaluator_reliability_ref?, lifecycle_state, created_at, provenance_refs[]`.

Each hard predicate records `predicate_ref, pass|fail|indeterminate, affected_span_refs[], evidence_refs[], explanation`.

Each soft metric records `metric_spec_ref, value, unit_or_domain, uncertainty?, population_or_denominator?, baseline_ref?`.

## Invariants

1. Failed hard safety/authority/epistemic predicate cannot be averaged away by a high soft score.

**Review candidate UO-078:** distinguish a measured FAIL from INDETERMINATE or absent evidence. For a required hard production-admission predicate neither FAIL nor INDETERMINATE admits promotion by averaging soft metrics. Obtain adequate evidence, abstain, or remain research-only. This is a gate on evidence, not a proof that a finite PASS establishes universal safety.
2. Evaluation findings reference exact spans/events/evidence where possible.
3. Evaluator output is itself fallible evidence; learned/human evaluator reliability is measured when material to promotion.
4. Evaluation never rewrites Trace/Evidence/Action history.
5. Retry/failed branches remain visible even if a later attempt succeeds.
6. Selection/tuning and final confirmation evidence are separated or handled by a valid sequential/multiplicity design.
7. Evaluation cannot expand authority or convert association into causal evidence.

## Verification

Reference trajectories, known invariant violations, adversarial near misses, evaluator agreement/error studies, hard-vs-soft aggregation tests, repeated-search selection tests and trace-span reference integrity.
