# Контракты измерений и метрик

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты измерений и метрик` |
|---|---|
| Status | CANONICAL measurement semantics. |
| Semantic owner | architecture/data/formal-mathematical-foundations.md и architecture/assurance/mathematical-assurance.md |
| Canonical state owner | owning domain aggregate; shared definitions belong to Metric Registry. |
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
| Verification | MAT-01, MAT-05.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL measurement semantics**.  
Semantic owners: `architecture/data/formal-mathematical-foundations.md` and `architecture/assurance/mathematical-assurance.md`.  
State owner: owning domain aggregate; shared definitions belong to Metric Registry.  
Thin-waist role: NO.  
Conforms to: `../contract-standard.md`.
Verification references: MAT-01, MAT-05.

## `MeasurementValue`

Поля: `measurement_id`, `subject_ref`, `measure_definition_ref`, `original_value`, `original_unit_ref`, `dimension`, `normalized_value?`, `normalized_unit_ref?`, `precision`, `scale`, `rounding_mode`, `measurement_uncertainty_ref?`, `valid_time`, `observed_at`, `provenance_ref`.

## `CurrencyValue`

Поля: `currency_value_id`, `amount`, `currency`, `price_basis`, `fees_or_tax_basis`, `valid_time`, `precision`, `rounding_mode`.

## `ConversionRecord`

Поля: `conversion_id`, `input_value_ref`, `output_value`, `conversion_type`, `rate_or_formula_ref`, `source_ref`, `valid_time`, `timezone_calendar`, `rounding_mode`, `method_version`, `created_at`.

## `MetricDefinition`

Поля: `metric_definition_id`, `version`, `semantic_name`, `measure_dimension`, `grain`, `population`, `numerator`, `denominator`, `filters`, `deduplication_key`, `temporal_aggregation`, `unit`, `null_missingness_semantics`, `precision_rounding`, `compatibility_class`.

## Инварианты

- Incompatible dimensions не агрегируются.
- Conversion сохраняет original value и source/as-of rate.
- DST/timezone/calendar и currency basis являются частью semantics.
- Threshold Action использует declared precision/rounding version.
