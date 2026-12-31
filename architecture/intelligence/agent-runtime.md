# Agent Runtime

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Agent Runtime» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED PALPATINE runtime contract**.

## Agent identity
An Agent is a versioned resource. Every execution/session binds to concrete AgentVersion, policy/configuration and provider/tool versions needed for its declared reproducibility level.

## Core objects
Agent, AgentVersion, Session, ContextSnapshot, ResourceBudget, ModelInvocation, ToolCallGroup/ToolCall, Observation, Decision/Proposal/Answer, ActionRequest, ExecutionMemory references and typed execution status.

## Runtime loop
`resolve actor/version -> open/resume Session -> policy/budget -> deterministic/query fast path -> governed retrieval/context -> optional model invocation -> parse typed output/tool requests -> bounded capability execution -> observations -> trace/resource accounting -> replan/continue -> typed terminal result`.

## State ownership
Session state is working conversation/execution context. Durable facts never become canonical merely because they appear in session/model memory. They are committed only through the canonical owner identified in `../core/component-catalog.md` — e.g. Evidence/semantic, Resource/Configuration, Action/Workflow or Assurance state.

## Model boundary
An LLM/provider is treated as an external nondeterministic or stochastic transducer unless a stronger statistical model is explicitly justified. Its outputs are not assumed calibrated probabilities. Model output cannot directly mutate canonical state.

## Deterministic governed shell
Resource/version resolution, schema/type checks, authority/policy decisions, budget accounting and canonical transition semantics are deterministic for a fixed declared envelope where feasible; externally variable timing/provider behavior is recorded rather than falsely labeled deterministic.

## Parallel capability groups
Bounded concurrent ToolCalls are allowed under `ResourceBudget`. Their causal parentage and merge/integration rule are explicit. Concurrency is not total-ordered by wall time.

## Fast path
Exact lookup, structured query, graph traversal, valid cached/materialized result or deterministic Function should bypass LLM invocation when they satisfy the required contract.

## Failure / cancellation / degraded mode
Provider failures are typed. Retry is bounded/versioned; fallback only uses eligible providers. Session/tool/action cancellation propagates through declared state transitions. Query-only/no-model operation remains useful. External Action effects use independent idempotency/reconciliation.

## Verification
State-machine/property tests for forbidden mutation, authority/budget bounds, cancellation/retry, provider outage/fallback, failed-branch isolation, causal ToolCall aggregation and provider replacement without canonical-state migration.
