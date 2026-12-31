# LLM Resource Governor

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «LLM Resource Governor» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED adaptation for an external reasoning model**.

## Principle
An LLM call is an expensive, rate-limited, privacy-sensitive and failure-prone capability. Agent Runtime requests inference through a resource governor rather than invoking it unconditionally.

Mathematical basis: [`../core/formal-system-model.md`](../core/formal-system-model.md), [`../data/formal-mathematical-foundations.md`](../data/formal-mathematical-foundations.md).

## Pre-model fast path
Before model invocation, prefer exact lookup, structured query/filter, deterministic Function, valid cached/materialized artifact, lexical/graph retrieval or explicit user-provided context when these satisfy the task contract.

The LLM is invoked only when synthesis, interpretation, planning or generation is expected to add downstream value.

## ResourceBudget
Each execution/session has explicit hard ceilings for model calls, input/output tokens, measurable monetary cost, wall-clock time, reasoning rounds, tool calls/concurrency, external requests and context/retrieval size. A budget is a ceiling, never a target.

## Value of computation
Let `V(B)` be downstream decision/task value. If computational cost has been mapped into the **same utility/loss units**, denote it `C_U(r)` and define

`VOC(r|B) = E[V(B_after_r)] - V(B) - C_U(r)`.

Privacy, security, authority, deadlines and other heterogeneous constraints remain hard admissibility constraints unless a justified common utility model explicitly represents them. They are not silently subtracted as arbitrary scalar penalties.

If exact VOC is infeasible, a versioned empirical proxy is permitted only with `HEURISTIC` status, uncertainty/evaluation evidence and comparison against simpler baselines.

Mandatory authorization, policy, validation, audit and review are never bypassed by negative estimated VOC.

## Model selection
Model Gateway selects only configured eligible providers/models using declared capability/context limits, policy/data-egress eligibility, measured cost/latency/availability and task-specific evaluation/calibration evidence. Learned routing is optional and requires its own statistical/heuristic validation.

## Failure modes
Timeout/rate-limit/outage/schema/provider failures produce typed states. Runtime may retry within policy, select another eligible provider, return a partial grounded result or enter `NO_MODEL`/query-only degraded mode.

## Context economy and caching
Context Compiler uses bounded permission-safe selection. Caches include relevant model/version/context/policy/freshness identities. Cached model output does not become Evidence or canonical state merely because it is reused.

## Privacy
The governor enforces which data classes may leave PALPATINE for each provider. Provider credentials never imply access to PALPATINE stores.

## Verification
Measure cost/latency/value curves on declared tasks, validate any VOC proxy, fault-inject provider failures, and property-test that no compute/routing score can expand authority, egress scope, hard budget or review permissions.
