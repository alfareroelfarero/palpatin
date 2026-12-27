# SchedulingDecision Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `SchedulingDecision Contract` |
|---|---|
| Status | OPTIONAL_PROFILE for shared expensive-resource scheduling/admission. |
| Semantic owner | architecture/control/resource-scheduling.md. |
| Canonical state owner | Compute Control Plane. |
| Thin-waist role | NO; consumes existing ResourceBudget and execution contracts. |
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
| Verification | SCHED-01, BUD-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **OPTIONAL_PROFILE** for shared expensive-resource scheduling/admission.
Semantic owner: `architecture/control/resource-scheduling.md`.
State owner: Compute Control Plane.
Thin-waist role: NO; consumes existing `ResourceBudget` and execution contracts.
Conforms to: `../contract-standard.md`.
Verification references: `SCHED-01`, `BUD-01`.

## Purpose

Represents an admission/queue/preemption decision for shared LLM/tool/compute capacity. Positive task value does not imply immediate resource availability.

## Required fields

`scheduling_decision_id, schema_version, request_ref, task_class, tenant_or_scope_ref, resource_class, demand_vector, deadline?, priority_class, queue_state_snapshot_ref, capacity_snapshot_ref, fairness_policy_ref, scheduling_policy_ref, decision, reservation_or_slot_ref?, expected_wait_distribution?, deadline_miss_risk?, preemption_terms?, reason, decided_at, trace_ref`.

`decision`: `ADMIT_NOW | QUEUE | DEGRADE | PREEMPTIBLE_ADMIT | REJECT_CAPACITY | CANCELLED`.

## Invariants

1. Scheduler cannot skip policy/security/review gates to reduce latency.
2. Resource admission cannot manufacture or exceed the request's hard `ResourceBudget`.
3. Queue/fairness policy is versioned and attributable.
4. Preemption/cancellation preserves idempotency, checkpoint and effect-reconciliation semantics.

**Review candidate UO-069:** preemption/cancellation requests are not evidence of released worker capacity or closed provider charges. Capacity, cumulative spend and time limits have separate composition and closure rules. Reclaim each only on evidence adequate to that dimension; fencing future starts does not prove an already running job has stopped.
5. Tail latency/deadline claims require measured or justified queue/service models.
6. Starvation across protected task/tenant classes is an explicit measurable failure mode.

## Verification

Load simulation, long-tailed service-time stress tests, overload behavior, fairness/starvation tests, preemption/restart tests and provider-outage capacity scenarios.
