# Контракты Automation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты Automation` |
|---|---|
| Status | CANONICAL automation boundary contracts. |
| Semantic owner | architecture/execution/automation-plane.md. |
| Canonical state owner | Automation Registry; Automation Runtime. |
| Thin-waist role | YES — AutomationDefinition/AutomationRun. |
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
| Verification | AUTO-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL automation boundary contracts**.  
Semantic owner: `architecture/execution/automation-plane.md`.  
State owners: Automation Registry; Automation Runtime.  
Thin-waist role: YES — AutomationDefinition/AutomationRun.  
Conforms to: `../contract-standard.md`.
Verification references: AUTO-01.

## `AutomationDefinition`

Поля: `automation_id`, `version`, `trigger_ref`, `condition_ref`, `effect_ref`, `fallback_effect_ref?`, `execution_policy_ref`, `owner_ref`, `purpose`, `permission_policy_ref`, `budget_profile_ref`, `state`, `world_branch_ref`, `approved_digest`, `created_at`.

## `Trigger`

Поля: `trigger_id`, `type`, `source_ref`, `schema_ref`, `identity_key`, `dedup_window`, `schedule_and_timezone?`, `filter`, `authorization_scope`, `replay_policy`.

## `Condition`

Поля: `condition_id`, `type`, `expression_or_function_ref`, `input_snapshot_requirements`, `determinism_class`, `model_profile_ref?`, `abstention_behavior`, `evaluation_timeout`.

## `Effect`

Поля: `effect_id`, `action_definition_ref`, `parameter_mapping`, `target_scope`, `risk_class`, `review_requirement`, `idempotency_contract_ref`.

## `ExecutionPolicy`

Поля: `execution_policy_id`, `concurrency`, `rate_limit`, `budget_limit`, `retry_policy`, `loop_hop_limit`, `cancellation_policy`, `effect_unknown_policy`, `degraded_mode`, `fallback_rules`.

## `AutomationRun`

Поля: `automation_run_id`, `automation_version_ref`, `trigger_event_ref`, `dedup_key`, `input_snapshot_ref`, `condition_result`, `policy_decision_ref`, `budget_reservation_ref`, `action_intent_ref?`, `state`, `attempt_refs`, `trace_id`, `started_at`, `completed_at?`.

## Инварианты

- Duplicate trigger создаёт один logical run.
- Condition/model output не исполняет effect напрямую.
- Каждый effect проходит текущий Action authorization.
- `EFFECT_UNKNOWN` не считается success или safe retry.
- Automation cycle ограничен causal hop/loop policy и общим budget ledger.
