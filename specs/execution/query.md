# Query Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Query Contract` |
|---|---|
| Status | CANONICAL permission-aware query contract. |
| Semantic owner | architecture/data/materialization-query-plane.md and architecture/intelligence/context-retrieval.md. |
| Canonical state owner | NONE/DERIVED; Query Gateway returns governed views. |
| Thin-waist role | YES through QueryResult / ContextSnapshot information-delivery boundary. |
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
| Verification | QRY-01, AUTH-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL permission-aware query contract**.
Semantic owner: `architecture/data/materialization-query-plane.md` and `architecture/intelligence/context-retrieval.md`.
State owner: NONE/DERIVED; Query Gateway returns governed views.
Thin-waist role: YES through `QueryResult / ContextSnapshot` information-delivery boundary.
Conforms to: `../contract-standard.md`.
Verification references: `QRY-01`, `AUTH-02`.

## QueryRequest

`query_id, schema_version, actor_ref, authority_scope_ref, purpose_ref, policy_decision_ref, query_type, structured_query_or_expression, subject_or_scope_refs[], as_of_valid_time?, as_of_system_time?, projection_or_consistency_requirements?, freshness_requirements?, world_state_quality_constraints?, max_results?, resource_budget_ref?, requested_at, trace_ref`.

## QueryResult

`query_result_id, query_ref, result_snapshot_ref, result_items[], result_count, serving_projection_refs[], source_system_time_cut, world_state_quality_refs[], contradiction_refs[], unknown_refs[], provenance_refs[], classification_summary, truncation_state, created_at, trace_ref`.

## Invariants

1. Authorization/purpose filtering occurs before data/model exposure.
2. Historical/as-of query excludes future system knowledge.
3. QueryResult preserves material epistemic type, contradiction/UNKNOWN and provenance.
4. Result from a projection carries serving/freshness/version identity.
5. Query fast path can complete without a generative model.
6. Retrieval/ranking heuristic scores are not probabilities or Evidence truth.
7. Unauthorized high-classification input cannot influence a lower-observable result except through an explicit authorized release/declassification channel under the declared security model.
8. Truncation/approximation is explicit and cannot be represented as complete coverage.

## Verification

Policy/non-interference, bitemporal as-of, projection freshness, provenance/epistemic preservation, truncation behavior, deterministic structured query and model-free degraded-mode tests.
