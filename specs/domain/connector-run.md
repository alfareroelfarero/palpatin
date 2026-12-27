# ConnectorRun Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ConnectorRun Contract` |
|---|---|
| Status | CANONICAL acquisition-execution contract. |
| Semantic owner | architecture/data/evidence-ingestion-versioning.md. |
| Canonical state owner | Connector Runtime. |
| Thin-waist role | NO. |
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
| Verification | SRC-01, DATA-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL acquisition-execution contract**.
Semantic owner: `architecture/data/evidence-ingestion-versioning.md`.
State owner: Connector Runtime.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `SRC-01`, `DATA-02`.

## Required fields

`connector_run_id, schema_version, source_ref, connector_version_ref, trigger_type, requested_scope, policy_decision_ref, checkpoint_before_ref?, checkpoint_after_ref?, requested_at, started_at?, finished_at?, lifecycle_state, acquired_candidate_refs[], accepted_evidence_refs[], quarantined_refs[], error_code?, retry_of_ref?, resource_usage?, trace_ref`.

## Lifecycle

`PLANNED | RUNNING | CHECKPOINTED | COMPLETED | FAILED | CANCELLED | DENIED`.

## Invariants

1. Connector scope is bounded by Source authorization and local policy.
2. Crash/retry resumes from explicit checkpoint semantics; it does not silently duplicate independent Evidence support.
3. Partial output visibility follows explicit commit/acceptance semantics.
4. Source/connector schema drift is surfaced as a typed failure/degraded state.
5. Connector output is Evidence candidate/acquisition data, not canonical truth.
6. Retry preserves previous attempts and budget/rate-limit accounting.
7. Checkpoint identity/version is reconstructable and attributable.

## Verification

Crash/checkpoint replay, duplicate ingestion, authorization/rate limits, schema drift, partial commit behavior and evidence provenance tests.
