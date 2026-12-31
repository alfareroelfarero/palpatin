# Канонические автоматы состояний

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Канонические автоматы состояний» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: implementation-blocking semantics. Неуказанный переход запрещён.

## Формальная модель перехода

Каждая реализация компилирует нижеследующие автоматы в таблицу TransitionRule со схемой: machine_version, from_state, command_or_event_type, guard_refs, required_authorization, atomic_writes, outbox_events, next_state, timeout_semantics, retry_semantics, compensation_or_recovery. Transition выполняется только через owner Command API с optimistic version check. Mutation canonical aggregate и outbox events атомарны; consumer deduplicates по event_id и logical operation id. Любой отсутствующий rule возвращает typed rejection и не изменяет state.

Approval, policy, target, payload, tool digest, branch head и relevant data fence входят в normalized transition digest. Изменение любого элемента делает approval stale. Source timestamp не определяет commit order, authorization freshness, lease, TTL или idempotency.

## Session

`CREATED -> RUNNING -> WAITING_TOOL | WAITING_REVIEW | WAITING_EVENT -> RUNNING -> COMPLETED`

Terminal alternatives: `FAILED`, `CANCELLED`, `BUDGET_EXHAUSTED`, `DEADLINE_EXCEEDED`. Terminal session immutable кроме append-only audit annotation.

## ToolCall

`REQUESTED -> VALIDATING -> AUTHORIZED -> RUNNING -> SUCCEEDED | FAILED | EFFECT_UNKNOWN | CANCELLED | DENIED`

Timeout remote/side-effecting tool создаёт `EFFECT_UNKNOWN`. Retry — новый attempt внутри logical call/idempotency scope.

## Action

`PROPOSED -> VALIDATED -> AUTH_PENDING`.

`AUTH_PENDING -> AUTHORIZED` при отсутствии review obligation; иначе `AUTH_PENDING -> REVIEW_PENDING -> AUTHORIZED`. Любой переход в `AUTHORIZED` включает fresh revalidation actor authentication, delegation/revocation epochs, purpose/policy, exact target versions, normalized payload, tool/endpoint digest, branch head, WorldReadFence, budget, review digest и expiry.

`AUTHORIZED -> INTENT_COMMITTED -> DISPATCHING -> EFFECT_CONFIRMED | EFFECT_FAILED | EFFECT_UNKNOWN`.

`EFFECT_UNKNOWN -> RECONCILING -> EFFECT_CONFIRMED | EFFECT_FAILED | EFFECT_UNKNOWN`.

`EFFECT_CONFIRMED | EFFECT_FAILED -> COMPLETED`. Если recovery policy требует compensation до terminal completion: `EFFECT_CONFIRMED -> COMPENSATING -> COMPLETED | COMPENSATION_FAILED`; сам compensation effect выполняет отдельный child Action со своим полным автоматом.

До intent commit: `REJECTED | CONFLICT | CANCELLED`. `AUTH_PENDING` и `REVIEW_PENDING` не дают dispatch authority. После intent commit cancellation не является доказательством отсутствия effect.

## Workflow

`CREATED -> RUNNING -> WAITING_EVENT | WAITING_HUMAN | WAITING_CHILD | WAITING_RECONCILIATION -> RUNNING -> COMPLETED`

Alternatives: `FAILED`, `CANCELLED`, `SUSPENDED`. State, timers, leases, child/action refs durable.

## AutomationDefinition / AutomationRun

Definition: `DRAFT -> VALIDATED -> APPROVED -> ACTIVE -> PAUSED -> RETIRED`.

Run: `TRIGGERED -> DEDUPLICATED -> CONDITION_EVALUATED -> EFFECT_PROPOSED -> EFFECT_DISPATCHED -> COMPLETED | SKIPPED | FAILED | EFFECT_UNKNOWN | RECONCILING`.

## WorldBranch

`DRAFT -> VALIDATING -> READY_FOR_REVIEW -> APPROVED -> MERGING -> MERGED`.

Alternatives: `CONFLICTED`, `REJECTED`, `ABANDONED`, `SUPERSEDED`. Rebase/head change invalidates approval.

## ScenarioState

`CREATED -> READY -> RUNNING -> PAUSED -> COMPLETED | INVALIDATED | ABANDONED`. Нет перехода в canonical world state.

## ComputeJob

`SUBMITTED -> VALIDATING -> ADMITTED -> PLACED -> DISPATCHED -> RUNNING -> SUCCEEDED | FAILED | CANCELLED | EFFECT_UNKNOWN`.

Optional: `CHECKPOINTING`, `PAUSED`, `RECONCILING`. Remote timeout не равен failed.

## Projection

`ABSENT -> BUILDING -> VALIDATING -> READY -> SERVING`.

Replacement: `SERVING + BUILDING_REPLACEMENT -> VALIDATING_REPLACEMENT -> READY_REPLACEMENT -> CUTOVER -> RETIRED_OLD`. Failed replacement не повреждает serving view.

## ConnectorRun / Binding

ConnectorRun: `PLANNED -> RUNNING -> CHECKPOINTED* -> COMPLETED | FAILED | CANCELLED | PARTIAL`.

Binding: `DECLARED -> VALIDATING -> ACTIVE -> DEGRADED -> SUSPENDED -> RETIRED`.

## Deployment

`DRAFT -> VALIDATED -> STAGED -> CANARY -> ACTIVE -> DEPRECATED -> RETIRED`.

Rollback создаёт новый deployment decision. Irreversible migration требует forward-recovery.

## Memory / Procedure promotion

Memory write: `PROPOSED -> TAINT_CLASSIFIED -> POLICY_EVALUATED -> APPROVED | REJECTED -> COMMITTED -> EXPIRED | REVOKED`.

Procedure: `CANDIDATE -> REPLAYED -> HELD_OUT_EVALUATED -> ADVERSARIAL_EVALUATED -> APPROVED -> CANARY -> PUBLISHED -> MONITORED -> REVOKED`.

## Emergency mode

Независимый control plane может установить `NO_MODEL`, `NO_EXTERNAL_ACTIONS`, `READ_ONLY`, `CONNECTOR_ISOLATED`, `QUARANTINE`, `RECOVERY`. Agent Runtime не может отменить emergency state.
