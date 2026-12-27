# Контракты плоскости данных

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты плоскости данных` |
|---|---|
| Status | CANONICAL data-plane boundary contracts. |
| Semantic owner | architecture/data/multimodal-data-plane.md. |
| Canonical state owner | Data Catalog. |
| Thin-waist role | YES — DataAsset/Dataset/Binding/VirtualDataset. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | valid_time и system_time применяются к world/data semantics; source/observation/retrieval time не подменяют commit order. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | DATA-01..DATA-02, SRC-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL data-plane boundary contracts**.  
Semantic owner: `architecture/data/multimodal-data-plane.md`.  
State owner: Data Catalog.  
Thin-waist role: YES — DataAsset/Dataset/Binding/VirtualDataset.  
Conforms to: `../contract-standard.md`.
Verification references: DATA-01..DATA-02, SRC-01.

## `DataAsset`

Обязательные поля: `data_asset_id`, `version`, `logical_name`, `owner_ref`, `purpose`, `classification`, `modality`, `schema_ref`, `provenance_ref`, `retention_policy_ref`, `authorization_policy_ref`, `quality_contract_ref`, `created_at`, `retired_at?`.

Инвариант: asset описывает управляемый логический объект; наличие asset не передаёт право читать его содержимое.

## `LogicalDataset`

Поля: `logical_dataset_id`, `version`, `data_asset_ref`, `semantic_definition`, `schema_version_ref`, `primary_keys`, `temporal_semantics`, `unit_semantics`, `missingness_semantics`, `quality_contract_ref`, `compatible_binding_types`.

Инвариант: стабильная логическая идентичность не зависит от storage URI.

## `PhysicalBinding`

Поля: `binding_id`, `version`, `logical_dataset_ref`, `adapter_ref`, `endpoint_ref`, `credential_binding_ref`, `capabilities`, `snapshot_semantics`, `read_consistency`, `write_semantics`, `network_policy_ref`, `residency_constraints`, `rate_cost_limits`, `state`, `validated_at`, `attestation_ref?`.

Инвариант: credentials выдаются runtime по ссылке и никогда не входят в сериализованный контракт.

## `VirtualDataset`

Поля: `virtual_dataset_id`, `version`, `logical_dataset_ref`, `source_binding_refs`, `query_or_transform_digest`, `pushdown_policy`, `parameter_schema`, `repeatability_class`, `freshness_contract`, `lineage_template`, `result_limits`.

`repeatability_class`: `SNAPSHOT_REPEATABLE | BEST_EFFORT | NON_REPEATABLE`.

## `DataModality`

Значения: `STRUCTURED | DOCUMENT | MEDIA | EVENT | STREAM | TIME_SERIES | GEOSPATIAL | BLOB | EXTERNAL_DATABASE`.

Модальность не заменяет media type и schema.

## `Stream`

Поля: `stream_id`, `logical_dataset_ref`, `partitioning`, `ordering_scope`, `event_time_field`, `watermark_policy`, `lateness_policy`, `deduplication_key`, `checkpoint_contract`, `replay_boundary`, `delivery_semantics`.

## `TimeSeries`

Поля: `series_id`, `subject_ref`, `measure`, `unit`, `timezone`, `sampling_semantics`, `aggregation_semantics`, `precision`, `gap_semantics`, `valid_time_range`, `system_time_range`.

## `GeoTemporalSeries`

Поля `TimeSeries` плюс: `crs`, `geometry_type`, `spatial_accuracy`, `spatial_resolution`, `trajectory_order`, `geometry_validation_status`.

## `MediaAsset`

Поля: `media_asset_id`, `data_asset_ref`, `blob_digest`, `media_type`, `codec?`, `size_bytes`, `dimensions_or_duration`, `scanner_status`, `parser_status`, `derived_artifact_refs`, `capture_time?`, `location_accuracy?`.

Derived transcript/OCR/frame/embedding всегда содержит собственный `provenance_ref` и method version.

## `StorageAdapter`

Поля: `adapter_id`, `version`, `supported_modalities`, `read_capabilities`, `write_capabilities`, `pushdown_capabilities`, `consistency_classes`, `network_requirements`, `sandbox_profile`, `supply_chain_attestation_ref`.

Объявление capability — не доказательство; binding activation требует локальной validation/attestation.

## `CatalogBinding`

Поля: `catalog_binding_id`, `external_catalog_ref`, `namespace_mapping`, `metadata_sync_mode`, `conflict_policy`, `checkpoint`, `authorization_scope`, `state`.

## `DataReadReceipt`

Поля: `read_id`, `dataset_ref`, `binding_version`, `snapshot_token?`, `query_digest`, `pushdown_digest?`, `actor_ref`, `purpose`, `policy_decision_ref`, `requested_fields`, `returned_schema_ref`, `row_or_item_count`, `truncated`, `quality_ref`, `started_at`, `completed_at`, `lineage_ref`, `trace_id`.

## Общие правила

- Все IDs стабильны и явно версионируются.
- `filtered`, `redacted`, `missing`, `empty`, `parse_failed`, `not_observed` не взаимозаменяемы.
- Binding version и source snapshot входят в provenance любого результата.
- Ни один адаптер не мутирует canonical state вне `Mutation`/`Action` контракта.
- Schema evolution не меняет историческое толкование ранее записанных значений.
