# Procedure Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Procedure Contract` |
|---|---|
| Status | CANONICAL reusable-know-how contract. |
| Semantic owner | architecture/data/execution-procedural-memory.md with promotion/evaluation constraints from architecture/control/evolution-governor.md and architecture/assurance/outcome-calibration.md. |
| Canonical state owner | Procedure Registry. |
| Thin-waist role | NO. |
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
| Verification | LEARN-01, EVO-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL reusable-know-how contract**.
Semantic owner: `architecture/data/execution-procedural-memory.md` with promotion/evaluation constraints from `architecture/control/evolution-governor.md` and `architecture/assurance/outcome-calibration.md`.
State owner: Procedure Registry.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `LEARN-01`, `EVO-01`.

## Required fields

`procedure_id, schema_version, object_version, name, applicability_conditions, step_or_policy_graph, required_capability_classes[], authority_requirements?, resource_profile_ref?, known_failure_modes[], source_trajectory_refs[], evaluation_refs[], policy_evaluation_refs[], calibration_refs[], risk_guarantee_refs[], outcome_statistics?, causal_status?, assumption_refs[], permission_scope, classification_scope, lifecycle_state, created_at, updated_at, published_at?, revoked_at?, provenance_refs[], trace_ref`.

## Lifecycle

`CANDIDATE | UNDER_EVALUATION | VALIDATED | PUBLISHED | DEPRECATED | REVOKED`.

**Review candidate UO-080:** coarse lifecycle states must have a lossless mapping to the required promotion gates and their versioned evidence, including independent replay, held-out and adversarial evaluation, approval, canary and monitoring. VALIDATED alone cannot authorize PUBLISHED. Specify gate ordering and compatibility before changing an enumeration; monitoring and revocation continue independently of candidate generation.

## Invariants

1. Procedure is reusable know-how, not a permission grant.
2. Promotion evidence is separated from generation/tuning data or uses a valid sequential/multiplicity-aware design.
3. Causal language requires causal identification; otherwise retained performance evidence is predictive/associational.
4. Historical source trajectories/evaluations remain linked and are not rewritten by later success.
5. Revoked Procedure cannot be retrieved as published know-how.
6. Procedure applicability conditions and capability/authority assumptions are explicit; an agent cannot apply it outside scope by textual analogy alone.
7. Statistical/risk/OPE evidence remains versioned and assumption-scoped.
8. Evolution may propose new Procedure versions but cannot self-promote around mandatory governance gates.

## Verification

Lifecycle/promotion gates, holdout/sequential evidence separation, revocation retrieval tests, applicability/authority validation, provenance linkage and regression/tail-risk evaluation where relevant.
