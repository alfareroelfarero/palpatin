# Outcome Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Outcome Contract` |
|---|---|
| Status | CANONICAL observed-result type. |
| Semantic owner | architecture/assurance/outcome-calibration.md with causal mathematics from architecture/data/formal-mathematical-foundations.md. |
| Canonical state owner | Outcome Ledger. |
| Thin-waist role | YES through epistemic/evaluation boundary. |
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
| Verification | OUT-01, CAUS-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL observed-result type**.
Semantic owner: `architecture/assurance/outcome-calibration.md` with causal mathematics from `architecture/data/formal-mathematical-foundations.md`.
State owner: Outcome Ledger.
Thin-waist role: YES through epistemic/evaluation boundary.
Conforms to: `../contract-standard.md`.
Verification references: `OUT-01`, `CAUS-01`.

## Purpose

An Outcome records what was later observed about a target after a prediction/decision/action context. Temporal linkage to an Action does not by itself establish causation.

## Required fields

`outcome_id, schema_version, object_version, target_ref, outcome_definition_ref, observed_value_or_state, event_at?, observed_at, retrieved_at?, accepted_at?, valid_time?, system_time, source_refs[], evidence_refs[], provenance_refs[], related_prediction_refs[], related_decision_refs[], related_action_refs[], observation_model_ref?, data_quality_state?, causal_status, created_at, trace_ref`.

## Causal status

Default: `ASSOCIATIONAL_ONLY`.
May be upgraded only through a separately justified causal evaluation to `PARTIALLY_IDENTIFIED` or `POINT_IDENTIFIED` for a declared estimand; the raw Outcome itself remains an observation.

## Invariants

1. `Outcome != causal effect`.
2. Outcome observations retain source/Evidence lineage and time semantics.
3. Later corrections create new versions rather than rewriting prior evaluation history.
4. Action→Outcome succession is preserved as execution/temporal relation, not causal proof.
5. Simulated result is never stored as observed Outcome.
6. Outcome definition/version used for evaluation is stable and replayable.
7. Missing outcome/coverage is explicit rather than silently counted as success/failure.

## Verification

Outcome-source lineage, bitemporal correction replay, prediction-evaluation linkage, simulated-vs-observed isolation and causal-status guard tests.
