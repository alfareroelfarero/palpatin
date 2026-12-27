# PrivacyLedger Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `PrivacyLedger Contract` |
|---|---|
| Status | OPTIONAL_PROFILE for deployments claiming formal quantitative privacy guarantees. |
| Semantic owner | architecture/assurance/privacy-accounting.md. |
| Canonical state owner | Privacy Assurance Ledger. |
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
| Verification | DP-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **OPTIONAL_PROFILE** for deployments claiming formal quantitative privacy guarantees.
Semantic owner: `architecture/assurance/privacy-accounting.md`.
State owner: Privacy Assurance Ledger.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `DP-01`.

## Purpose

Tracks composition of formally defined privacy mechanisms across releases/training/query operations. It is not interchangeable with access control, retention, encryption or `ResourceBudget`.

## Ledger fields

`privacy_ledger_id, schema_version, privacy_profile_ref, population_scope_ref, adjacency_definition_ref, accountant_family, accountant_version, approved_budget, consumed_budget_state, release_refs[], created_at, updated_at, policy_ref, trace_ref`.

Each release entry records:

`release_id, mechanism_family, mechanism_version, dataset_snapshot_ref, query_or_training_ref, epsilon?, delta?, alternative_privacy_parameters?, sensitivity_or_clipping_ref?, composition_input, composition_output, approval_ref, released_at, evidence_refs[]`.

## Invariants

1. Repeated releases compose; budget cannot reset per call.
2. Privacy parameters are meaningful only relative to declared adjacency/population/mechanism assumptions.
3. `PrivacyBudget != ResourceBudget != access quota`.
4. Exceeding approved composition bound produces `DENIED` or requires a new governed policy decision.
5. Deletion/unlearning/access control must not be mislabeled as differential privacy.
6. Empirical attacks supplement but do not replace theorem-level guarantees when such guarantees are claimed.

## Verification

Reference accountant tests, known-composition cases, overflow/denial tests, mechanism-parameter validation and privacy-policy version replay.
