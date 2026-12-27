# Domain Event Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Domain Event Contract` |
|---|---|
| Status | CANONICAL modeled-world occurrence contract. |
| Semantic owner | architecture/semantic/ontology-world-model.md with temporal semantics from architecture/core/temporal-epistemic-kernel.md. |
| Canonical state owner | Canonical Ontology State. |
| Thin-waist role | NO; distinct from transport EventEnvelope. |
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
| Verification | EPI-02, TMP-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL modeled-world occurrence contract**.
Semantic owner: `architecture/semantic/ontology-world-model.md` with temporal semantics from `architecture/core/temporal-epistemic-kernel.md`.
State owner: Canonical Ontology State.
Thin-waist role: NO; distinct from transport `EventEnvelope`.
Conforms to: `../contract-standard.md`.
Verification references: `EPI-02`, `TMP-01`.

## Purpose

Represents an occurrence in the modeled domain/world. It is not the same thing as an execution/transport event envelope describing platform state transitions.

## Required fields

`domain_event_id, schema_version, object_version, event_type_ref, participant_refs[], location_or_scope_refs[], event_time_or_interval, system_time, property_or_measurement_refs[], evidence_refs[], claim_refs[], logical_support, probabilistic_or_credal_refs[], causal_status?, provenance_refs[], lifecycle_state, created_at, trace_ref`.

## Invariants

1. Domain event identity and platform `EventEnvelope` identity are distinct.
2. Event time in the modeled world is distinct from retrieval/recording/system time.
3. A domain event may be contested/unknown; storage does not turn it into unquestioned fact.
4. Temporal succession between domain events is not automatically causal.
5. Corrections create new system-time versions and preserve historical belief state.
6. Simulation-generated events are typed simulated/hypothetical and cannot satisfy observed-event requirements.

## Verification

Bitemporal reconstruction, domain-vs-platform event type isolation, contradiction/unknown preservation, causal-status checks and simulation isolation.
