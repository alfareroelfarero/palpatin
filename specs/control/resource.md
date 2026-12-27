# Resource / ResourceVersion Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Resource / ResourceVersion Contract` |
|---|---|
| Status | CANONICAL thin-waist identity/version contract. |
| Semantic owner | architecture/control/resource-control-plane.md. |
| Canonical state owner | Resource Registry. |
| Thin-waist role | YES — ResourceRef / VersionRef. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time, issued/expiry/revocation и decision time обязательны; source clock не управляет authority, TTL или deduplication. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | OWN-01, EVT-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist identity/version contract**.
Semantic owner: `architecture/control/resource-control-plane.md`.
State owner: Resource Registry.
Thin-waist role: YES — `ResourceRef / VersionRef`.
Conforms to: `../contract-standard.md`.
Verification references: `OWN-01`, `EVT-01`.

## Resource

`resource_id, schema_version, resource_type, project_or_domain_scope_ref, owner_ref, created_at, lifecycle_state, active_version_ref?, labels, classification_ref?, dependency_refs[]`.

## ResourceVersion

`resource_id, version_id, schema_version, parent_version_ref?, created_at, created_by_ref, content_digest, compatibility_profile_ref?, status, artifact_or_config_ref, dependency_version_refs[], provenance_refs[], approval_refs[], trace_ref`.

## Lifecycle

Resource: `ACTIVE | SUSPENDED | RETIRED`.
Version: `DRAFT | PUBLISHED | ACTIVE | DEPRECATED | REVOKED`.

## Invariants

1. `resource_id` is stable across versions and is not a filesystem path/process/database key assumption.
2. Published versions are immutable; corrections create a new version.
3. Publication, activation, deprecation and revocation are distinct transitions.
4. Reproducibility-sensitive dependencies reference exact versions/digests.
5. Active-version changes are governed state transitions and causally traced.
6. Dependency graphs obey any declared acyclic constraints; cycles are explicit only where the resource type permits them.
7. Possessing a ResourceRef grants no authority by itself.
8. Compatibility claims are versioned and testable, not inferred from matching names.

## Verification

Stable-ID/property tests, immutable-version checks, active-version conflicts, dependency integrity/cycle constraints, digest resolution and historical version replay.
