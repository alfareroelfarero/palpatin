# Claim Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Claim Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/core/temporal-epistemic-kernel.md with mathematical semantics from architecture/data/formal-mathematical-foundations.md. |
| Canonical state owner | Epistemic Ledger. |
| Thin-waist role | YES — epistemic boundary. |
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
| Verification | EPI-03, MAT-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/core/temporal-epistemic-kernel.md` with mathematical semantics from `architecture/data/formal-mathematical-foundations.md`.
State owner: Epistemic Ledger.
Thin-waist role: YES — epistemic boundary.
Conforms to: `../contract-standard.md`.
Verification references: `EPI-03`, `MAT-01`.

## Purpose

A Claim is a typed assertion/interpreted proposition derived from Evidence/Observations. It is not raw Evidence and is never equated with truth by storage convention.

## Required fields

`claim_id, schema_version, object_version, claim_type, subject_ref, predicate, object_or_value, valid_time, system_time, supporting_evidence_refs[], contradicting_evidence_refs[], provenance_refs[], inference_profile_ref, inference_version, logical_support, probabilistic_state?, credal_state?, heuristic_scores[], assumption_refs[], causal_status?, lifecycle_state, created_at, trace_ref`.

## Logical support

Canonical logical support follows the Temporal-Epistemic Kernel:

- `POSITIVE_ONLY` — positive support and no recorded negative support in the declared scope;
- `NEGATIVE_ONLY` — negative support and no recorded positive support;
- `BOTH` — material positive and negative support coexist;
- `UNKNOWN` — insufficient support to establish either side.

These states are not probabilities.

## Lifecycle

`ACTIVE | RETRACTED | SUPERSEDED`.

Retraction/supersession creates a new system-time transition and never deletes underlying Evidence/history.

## Rules

1. `Evidence != Observation != Claim`.
2. A Claim never deletes or rewrites supporting/contradicting Evidence.
3. `logical_support`, probability/credal state and heuristic scores remain separate typed objects.
4. `BOTH` and `UNKNOWN` are never converted to arbitrary probabilities by convention.
5. Inference method/model/configuration and assumptions are versioned and attributable.
6. Missing observation is not negative evidence without an observation/coverage model.
7. A causal interpretation records `causal_status`; temporal succession alone remains `ASSOCIATIONAL_ONLY`.
8. New evidence may change current Claim state while previous system-time states remain reconstructable.

**Review candidate UO-042:** previous Claim versions remain logically distinct; apply the shared retention-conditional reconstruction rule in [Temporal Consistency](../../architecture/data/temporal-consistency.md), including typed replay limitations. Do not fabricate prior support.

## Verification

Contradiction-preservation tests, future-knowledge non-leakage, evidence-link integrity, inference-version replay, typed uncertainty tests and lifecycle history reconstruction.
