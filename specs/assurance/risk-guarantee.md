# RiskGuarantee Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `RiskGuarantee Contract` |
|---|---|
| Status | CANONICAL profile contract for architecture/assurance/statistical-risk-control.md. |
| Semantic owner | architecture/assurance/statistical-risk-control.md. |
| Canonical state owner | Statistical Assurance Registry. |
| Thin-waist role | NO; assurance artifact referenced by decisions/actions when applicable. |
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
| Verification | RISK-01, RISK-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL profile contract** for `architecture/assurance/statistical-risk-control.md`.
Semantic owner: `architecture/assurance/statistical-risk-control.md`.
State owner: Statistical Assurance Registry.
Thin-waist role: NO; assurance artifact referenced by decisions/actions when applicable.
Conforms to: `../contract-standard.md`.
Verification references: `RISK-01`, `RISK-02`.

## Purpose

Represents a scoped statistical risk guarantee. It must never be interpreted as universal confidence in a model or claim.

## Required fields

`risk_guarantee_id, schema_version, method_family, method_version, target_population_ref, prediction_or_decision_scope, loss_definition_ref, nominal_alpha, nominal_delta?, calibration_snapshot_ref, calibration_size, assumptions[], exchangeability_or_shift_profile, selection_rule_ref?, coverage_or_risk_bound, bound_type, support_diagnostics, validity_state, created_at, expires_at?, trace_ref, evidence_refs[]`.

## Validity state

`VALID | INSUFFICIENT_SUPPORT | ASSUMPTION_VIOLATION | SHIFT_INVALIDATED | LEAKAGE_INVALIDATED | EXPIRED | REVOKED`.

## Invariants

1. The guarantee is valid only for its declared population, loss and method assumptions.
2. Selected-prediction guarantees are evaluated on the selected population.
3. Calibration/test leakage invalidates qualification.
4. Distribution shift does not automatically preserve a previous guarantee.
5. The guarantee cannot grant authority or bypass policy/review.
6. `nominal_alpha/delta` require method semantics; they are not generic quality scores.

## Verification

Reference/synthetic coverage tests, held-out calibration, assumption/shift stress tests, selection-conditional evaluation and sequential-valid checks when repeatedly monitored.
