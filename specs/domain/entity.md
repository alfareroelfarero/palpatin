# Entity Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Entity Contract` |
|---|---|
| Status | CANONICAL semantic/mastered object contract. |
| Semantic owner | architecture/semantic/ontology-world-model.md; identity mastering semantics owned by architecture/data/entity-resolution.md. |
| Canonical state owner | Canonical Ontology State. |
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
| Verification | ONT-01, ER-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL semantic/mastered object contract**.
Semantic owner: `architecture/semantic/ontology-world-model.md`; identity mastering semantics owned by `architecture/data/entity-resolution.md`.
State owner: Canonical Ontology State.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `ONT-01`, `ER-01`.

## Required fields

`entity_id, schema_version, object_version, entity_type_ref, canonical_identifier_set, source_record_refs[], partition_version_ref, property_value_refs[], relationship_refs[], valid_time?, system_time, lifecycle_state, provenance_refs[], created_at, updated_at, trace_ref`.

## Invariants

1. Canonical entity identity is backed by a versioned identity partition/mastering decision.
2. Source records remain independently addressable; mastering does not destroy their identities.
3. Entity properties retain provenance/epistemic typing rather than becoming unqualified facts by attachment.
4. Ontology domain/range/type constraints are validated without deleting conflicting Evidence.
5. Merge/split creates new entity/partition versions and preserves history.
6. Entity identity grants no access authority by itself.
7. Derived projections/search indexes do not become alternate entity owners.

## Verification

Partition/version integrity, merge/split replay, source-record preservation, ontology constraint tests, property provenance and projection non-sovereignty.
