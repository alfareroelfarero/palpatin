# Relationship Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Relationship Contract` |
|---|---|
| Status | CANONICAL semantic relation contract. |
| Semantic owner | architecture/semantic/ontology-world-model.md. |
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
| Verification | ONT-02, ER-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL semantic relation contract**.
Semantic owner: `architecture/semantic/ontology-world-model.md`.
State owner: Canonical Ontology State.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `ONT-02`, `ER-02`.

## Required fields

`relationship_id, schema_version, object_version, relation_type_ref, subject_ref, object_ref, valid_time?, system_time, evidence_refs[], claim_refs[], logical_support, probabilistic_or_credal_refs[], heuristic_score_refs[], causal_status?, provenance_refs[], lifecycle_state, created_at, updated_at, trace_ref`.

## Invariants

1. Subject/object types satisfy declared ontology domain/range constraints or produce an explicit typed validation/contradiction state.
2. Relation existence may be contested/unknown; relation storage does not erase contradicting Evidence.
3. Probability/credal state is separate from logical support and heuristic scores.
4. Causal relationship claims require causal status/assumptions; semantic linkage does not imply causality.
5. Valid/system time preserve historical changes and corrections.
6. Derived graph projections do not become alternate owners.
7. Relationship visibility is filtered by policy/classification before query/context exposure.

## Verification

Ontology domain/range tests, contradiction preservation, bitemporal replay, causal-status isolation, policy filtering and projection equivalence.
