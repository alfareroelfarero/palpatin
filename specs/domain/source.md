# Source Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Source Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/data/source-registry.md. |
| Canonical state owner | Source Registry. |
| Thin-waist role | NO; source metadata feeds Evidence acquisition and inference profiles. |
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
| Verification | SRC-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/data/source-registry.md`.
State owner: Source Registry.
Thin-waist role: NO; source metadata feeds Evidence acquisition and inference profiles.
Conforms to: `../contract-standard.md`.
Verification references: `SRC-01`.

## Purpose

Defines an authorized acquisition source and the assumptions under which its observations may be interpreted. Source authorization is distinct from statistical reliability.

## Required fields

`source_id, schema_version, object_version, name, source_class, owner_ref, access_method, authorization_class, authorization_basis_ref, license_terms_ref, geographic_scope?, temporal_scope?, coverage_scope, observation_model_ref?, missingness_or_censoring_model_ref?, source_quality_model_ref?, freshness_target?, latency_model_ref?, sensitivity_or_classification_ref, rate_limit_policy_ref?, request_cost_profile_ref?, refresh_modes[], refresh_priority?, retention_policy_ref, connector_version_ref, enabled, health_state, created_at, updated_at, trace_ref`.

## Refresh modes

`ON_DEMAND | SCHEDULED | INCREMENTAL | CONTINUOUS | MANUAL`.

Continuous refresh is never implied merely by registration.

## Health state

`HEALTHY | DEGRADED | UNAVAILABLE | AUTH_FAILED | RATE_LIMITED | SCHEMA_DRIFT | SUSPENDED`.

## Invariants

1. Source identity is stable across connector versions.
2. `authorization_class` grants permission to access/use; it is not a probability of truth.
3. Reliability/quality is domain/task/time dependent and references an explicit source-quality model when modeled.
4. Non-observation becomes negative evidence only through a declared observation/coverage model.
5. Missingness/censoring assumptions are explicit when they affect inference.
6. Refresh planning can inspect policy, freshness, coverage, rate/cost and health before contacting the source.
7. Source registration cannot grant the model or connector broader authority than the local policy allows.
8. Health/schema drift may invalidate downstream assumptions and trigger revalidation.

## Verification

Authorization tests, source-version stability, observation-model negative-evidence tests, refresh-mode behavior, rate/health degradation tests and source-model calibration where applicable.
