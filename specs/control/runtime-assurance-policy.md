# RuntimeAssurancePolicy Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `RuntimeAssurancePolicy Contract` |
|---|---|
| Status | CANONICAL high-impact profile contract. |
| Semantic owner | architecture/control/runtime-assurance.md. |
| Canonical state owner | Runtime Assurance Registry. |
| Thin-waist role | NO; constrains protected transitions. |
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
| Verification | RTA-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL high-impact profile contract**.
Semantic owner: `architecture/control/runtime-assurance.md`.
State owner: Runtime Assurance Registry.
Thin-waist role: NO; constrains protected transitions.
Conforms to: `../contract-standard.md`.
Verification references: `RTA-01`.

## Purpose

Defines sequence-dependent runtime safety constraints that supplement local Action/workflow guards.

## Required fields

`runtime_assurance_policy_id, schema_version, protected_scope_refs[], temporal_specification_ref, temporal_logic_or_monitor_family, monitor_version, initial_monitor_state, safe_fallback_ref, enforcement_point_refs[], fail_mode, authority_required_to_change, activation_state, created_at, updated_at, trace_ref`.

`activation_state`: `DRAFT | VALIDATED | ACTIVE | SUSPENDED | RETIRED`.

`fail_mode`: `FAIL_CLOSED | SAFE_FALLBACK | ABSTAIN_AND_REVIEW`.

## Runtime decision

For each protected transition proposal record:

`monitor_decision_id, policy_ref, current_monitor_state_ref, proposed_event_or_action_ref, verdict, next_monitor_state_ref?, reason, fallback_ref?, evaluated_at, trace_ref`.

`verdict`: `ALLOW | DENY | SUBSTITUTE_SAFE | ABSTAIN_REVIEW`.

## Invariants

1. Model/agent output cannot disable or rewrite an active monitor.
2. Monitor state is durable/reconstructable for protected workflows.
3. Safe fallback authority is no wider than normal authorized authority.
4. Approximate monitors cannot claim exact proof beyond their declared abstraction.
5. Monitor failure never silently converts protected execution to unrestricted mode.
6. Runtime assurance does not replace base policy/authorization/precondition checks.

## Verification

Temporal-property model tests, sequence adversarial tests, crash/restart reconstruction, bypass attempts, fallback-scope tests and enforcement-latency measurements.
