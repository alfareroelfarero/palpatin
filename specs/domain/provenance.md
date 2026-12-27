# Provenance Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Provenance Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/assurance/observability-lineage.md with mathematical basis in architecture/data/formal-mathematical-foundations.md. |
| Canonical state owner | Trace Store. |
| Thin-waist role | YES through TraceRef/LineageRef boundary. |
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
| Verification | EVD-01, OBS-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/assurance/observability-lineage.md` with mathematical basis in `architecture/data/formal-mathematical-foundations.md`.
State owner: Trace Store.
Thin-waist role: YES through `TraceRef/LineageRef` boundary.
Conforms to: `../contract-standard.md`.
Verification references: `EVD-01`, `OBS-01`.

## Purpose

Provenance records derivation and origin: which source/evidence/transform/model/function/actor/version produced an object or assertion and how it relates to upstream derivations.

## Required fields

`provenance_id, schema_version, subject_ref, provenance_identity, source_refs[], evidence_refs[], transformation_refs[], actor_refs[], model_or_function_refs[], inference_profile_refs[], assumption_refs[], lineage_parent_refs[], causal_parent_refs[], observed_at?, produced_at, method, method_version, classification_ref, trace_ref, integrity_hash?, retained_artifact_refs[]`.

Optional dependence metadata:

`common_origin_group_refs[], dependence_model_ref?, independence_assumption_ref?`.

## Invariants

1. Observed Evidence, deterministic derivation, statistical inference and model-generated content remain distinguishable.
2. Re-ingesting the same `provenance_identity` cannot create additional independent inferential support.
3. Multiple downstream copies of one upstream observation remain traceably dependent.

**Review candidate UO-036:** derived support preserves reachable grounding root identities and rule/configuration versions, or declares incomplete lineage. Deduplicate root identities for provenance accounting; root cardinality is not an effective sample size or a proof of independence. Revoking a root triggers reevaluation of affected derivations, not blanket falsification of descendants or automatic removal of surviving alternative support.
4. Conditional independence is never inferred solely from different source IDs.
5. Provenance survives canonical corrections while retention policy permits.
6. Projections/context/results preserve a path back to canonical provenance.
7. `integrity_hash` without retained/reconstructable artifact is not sufficient evidence of replayability.
8. Provenance is not a probability or quality score.

## Verification

Duplicate-origin tests, lineage reachability/reconstruction, copy/dependence tests, transformation-version replay, retention/tombstone behavior and integrity-vs-replay checks.
