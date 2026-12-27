# Базовые временные контракты

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Базовые временные контракты` |
|---|---|
| Status | CANONICAL shared temporal contract. |
| Semantic owner | architecture/data/temporal-consistency.md. |
| Canonical state owner | inherited from the containing canonical aggregate. |
| Thin-waist role | YES — common bitemporal/version envelope. |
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
| Verification | TMP-01..TMP-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL shared temporal contract**.  
Semantic owner: `architecture/data/temporal-consistency.md`.  
State owner: inherited from the containing canonical aggregate.  
Thin-waist role: YES — common bitemporal/version envelope.  
Conforms to: `../contract-standard.md`.
Verification references: TMP-01..TMP-02.

## `TemporalVersion`

Поля: `logical_id`, `version_id`, `valid_from`, `valid_to`, `system_from`, `system_to`, `committed_seq`, `supersedes_version_ref?`, `change_reason`, `time_precision`, `timezone_or_calendar?`, `source_clock_trust?`, `clock_uncertainty?`.

Интервалы half-open `[from,to)`. Неизвестная граница представляется typed UNKNOWN.

## `WorldReadFence`

Поля: `read_fence_id`, `world_commit_ref`, `world_branch_ref`, `ontology_schema_version`, `policy_version`, `entity_resolution_snapshot_ref`, `canonical_high_water_marks`, `projection_checkpoint_vector`, `as_of_valid_time`, `as_of_system_time`, `consistency_mode`, `created_at`.

## `ReplayCapability`

Значения: `REPRODUCIBLE | HASH_VERIFIABLE_ONLY | REDACTED_BY_POLICY | SOURCE_UNAVAILABLE`.

Все belief-bearing specs в `domain/` встраивают `TemporalVersion`, если не указано, что объект immutable artifact/decision at one system instant.
