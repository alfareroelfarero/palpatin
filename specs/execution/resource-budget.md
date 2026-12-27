# ResourceBudget Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ResourceBudget Contract` |
|---|---|
| Status | CANONICAL hard-limit execution contract. |
| Semantic owner | architecture/control/adaptive-compute-governor.md for compute-governance semantics and architecture/core/formal-system-model.md for budget conservation. |
| Canonical state owner | ResourceBudget Ledger. |
| Thin-waist role | NO; consumed by execution components. |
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
| Verification | BUD-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL hard-limit execution contract**.
Semantic owner: `architecture/control/adaptive-compute-governor.md` for compute-governance semantics and `architecture/core/formal-system-model.md` for budget conservation.
State owner: ResourceBudget Ledger.
Thin-waist role: NO; consumed by execution components.
Conforms to: `../contract-standard.md`.
Verification references: `BUD-01`.

## Purpose

Defines hard and optional soft resource limits for one session/execution branch/task. A budget is a ceiling, not a spending target or authority grant.

## Required fields

`resource_budget_id, schema_version, budget_scope_ref, parent_budget_ref?, configured_limits, soft_targets?, reserved_capacity?, cumulative_usage, pending_reservations, budget_policy_ref, exhaustion_state, exhaustion_reason?, fallback_or_degraded_policy_ref?, created_at, updated_at, trace_ref`.

Each dimension declares `dimension_name, unit, hard_limit?, soft_target?, current_usage, reserved_usage?, composition_rule, source_or_derivation_ref`.

Typical dimensions:

`model_calls, input_tokens, output_tokens, money, reasoning_steps, tool_calls, concurrent_tool_calls, external_requests, wall_clock_duration, context_size, retrieval_volume, memory_or_compute_units`.

## Invariants

1. Hard limit is never silently exceeded.

**Review candidate UO-059:** the hard-limit contract specializes the enforceable exposure bound and overrun behavior in [ResourceBudget Ledger](../../architecture/control/resource-budget-ledger.md), including explicit rejection or separately reviewed weaker risk profile where a bound is unavailable.
2. Child/decomposed budgets obey declared composition; additive dimensions satisfy `sum(children)+reserve <= parent`.
3. Reservation/commit/release semantics prevent concurrent over-allocation where relevant.

**Review candidate UO-060:** the reservation/commit/release fields implement the shared exposure and settlement rule in [ResourceBudget Ledger](../../architecture/control/resource-budget-ledger.md). A timeout or expiry alone is not closure evidence; require fenced pre-dispatch release or proven settlement.
4. Budget possession grants no operation/authority by itself.
5. Mandatory security/policy/validation/review work cannot be bypassed because optional VOC is negative or budget is tight; the system must instead stop/degrade/abstain.
6. Heterogeneous units are not added into one scalar unless a declared utility/cost mapping exists.
7. Scheduler capacity and per-task ResourceBudget are separate; a task can have budget yet be queued/rejected for shared capacity.
8. Retry consumes/credits budget according to an explicit policy; retry cannot reset cumulative usage by creating a new attempt.

**Review candidate UO-062:** the retry contract implements the shared incremental funding and settlement identity rule in [ResourceBudget Ledger](../../architecture/control/resource-budget-ledger.md); preserve prior attempts and unresolved exposure.

## Exhaustion states

`AVAILABLE | SOFT_PRESSURE | HARD_EXHAUSTED | DEADLINE_EXCEEDED | CANCELLED`.

## Verification

Budget conservation/property tests, concurrent reservation races, retry accounting, hard-limit enforcement, child-budget generation, degrade/abstain behavior and unit/dimensional consistency.
