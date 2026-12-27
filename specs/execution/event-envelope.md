# EventEnvelope Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `EventEnvelope Contract` |
|---|---|
| Status | CANONICAL thin-waist event contract. |
| Semantic owner | architecture/execution/event-catalog.md. |
| Canonical state owner | producing canonical owner outbox; retained envelope copy is DERIVED in Trace Store. |
| Thin-waist role | YES — causal/audit event boundary. |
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
| Verification | EVT-01, EPI-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist event contract**.
Semantic owner: `architecture/execution/event-catalog.md`.
State owner: producing canonical owner outbox; retained envelope copy is DERIVED in Trace Store.
Thin-waist role: YES — causal/audit event boundary.
Conforms to: `../contract-standard.md`.
Verification references: `EVT-01`, `EPI-02`.

## Required fields

`event_id, schema_version, event_type, event_version, event_class, occurred_at, recorded_at, producer_ref, subject_ref, subject_version?, actor_ref?, authority_scope_ref?, policy_decision_ref?, correlation_ref?, causation_ref?, parent_event_refs[], command_or_request_ref?, trace_ref, classification_ref, partition_or_ordering_key?, idempotency_scope?, payload_or_payload_ref, payload_hash?, provenance_refs[]`.

`event_class`: `DOMAIN_OBSERVATION | CANONICAL_STATE_TRANSITION | EXECUTION | EXTERNAL_EFFECT_REQUESTED | EXTERNAL_EFFECT_OBSERVED | EXTERNAL_EFFECT_UNKNOWN | RECONCILIATION | ASSURANCE | SECURITY | CONTROL`.

## Delivery semantics

Baseline transport may be at-least-once. Ordering guarantees exist only for declared subject/partition/causal contracts. Consumers must use event identity/idempotency semantics appropriate to the operation.

**Review candidate UO-018:** supply a lossless mapping to [Event Catalog](../../architecture/execution/event-catalog.md) producer_owner, aggregate_id/version, producer_commit_sequence, tenant_and_zone, classification and payload_digest for applicable canonical transitions, by explicit field or stable resolvable reference. producer_ref alone is not proof of canonical ownership. Causal parents must remain complete or explicitly unresolved. No ordering inferred from wall time. Consumer inbox acceptance and local mutation commit atomically under the existing owner boundary; external effects are separate. Schema compatibility and retention must be reviewed before promotion.

## Invariants

1. Commands/requests/proposals are distinct from events asserting completed/observed transitions.
2. Event is immutable after publication; correction/reconciliation creates a new event.
3. Wall-clock timestamps alone do not impose causal order; recorded causation/parent/happens-before relations are preserved.
4. Duplicate delivery cannot multiply a single logical mutation where the consumer contract claims idempotent effect.
5. `EXTERNAL_EFFECT_REQUESTED` is not `EXTERNAL_EFFECT_OBSERVED`.
6. Unknown external effect is explicitly representable and reconciled through later events.
7. Event payload classification/provenance/authority references survive transport.
8. Event publication tied to canonical state changes follows commit/outbox semantics so no event claims an uncommitted canonical transition.

## Verification

Duplicate delivery, crash/commit-outbox tests, causal parent reconstruction, timestamp-skew tests, command-vs-event type isolation, effect uncertainty/reconciliation and schema-evolution compatibility.
