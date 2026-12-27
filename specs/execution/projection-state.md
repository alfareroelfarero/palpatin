# ProjectionState Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ProjectionState Contract` |
|---|---|
| Status | CANONICAL derived-materialization contract. |
| Semantic owner | architecture/data/materialization-query-plane.md and architecture/data/state-consistency.md. |
| Canonical state owner | Materialization Manager; DERIVED, never canonical business-state owner. |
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
| Verification | PROJ-01, DB-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL derived-materialization contract**.
Semantic owner: `architecture/data/materialization-query-plane.md` and `architecture/data/state-consistency.md`.
State owner: Materialization Manager; DERIVED, never canonical business-state owner.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `PROJ-01`, `DB-02`.

## Required fields

`projection_state_id, schema_version, projection_type, projection_version, source_snapshot_ref, source_system_time_cut, materializer_version, view_definition_ref, lifecycle_state, serving_generation?, build_started_at?, built_at?, serving_since?, freshness_state, lag_metrics?, validation_state, content_digest?, failure_ref?, trace_ref, provenance_refs[]`.

## Lifecycle

`ABSENT | BUILDING | READY | SERVING | BUILDING_REPLACEMENT | CUTOVER_PENDING | RETIRED | FAILED`.

**Review candidate UO-021:** reconcile with [State Machines](../../architecture/execution/state-machines.md) Projection grammar. Distinguish VALIDATING from BUILDING/READY and explicitly represent VALIDATING_REPLACEMENT, READY_REPLACEMENT, CUTOVER and RETIRED_OLD as states, transitions or a lossless tagged submachine. Serving generation and replacement generation are separate: only a qualified atomic pointer change selects the validated candidate; failed replacement preserves the previous serving generation. Review schema/reader compatibility before changing enumerations.

## Invariants

1. Projection is derived and cannot become an independent system of record.
2. Rebuild from the same declared canonical snapshot/view/config yields validation-equivalent results.
3. Incremental maintenance is equivalent to full recomputation under declared semantics or explicitly documents approximation.
4. Projection lag/freshness/version is observable to callers where material.
5. Failed replacement does not invalidate a known-good serving projection.
6. Cutover is explicit/versioned; stale readers are handled according to declared consistency semantics.
7. Corruption/rebuild cannot mutate canonical inputs.

## Verification

Full-rebuild versus incremental differential tests, failure/cutover tests, stale-version/freshness exposure, corruption recovery and projection non-sovereignty.
