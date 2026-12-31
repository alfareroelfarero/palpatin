# Workflows and Automation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Workflows and Automation» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical durable-process semantics.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Workflow model
A workflow is a durable transition system

`W = (S, E, delta, s0, F)`

where `S` is the state set, `E` typed events, `delta` the guarded transition relation, `s0` the initial state and `F` terminal states.

Each transition records workflow definition/version, event identity, actor, guard/policy version, child execution references and resulting state version.

## Safety
A transition may occur only when its guard and authority predicates hold. A duplicate event must either be recognized as duplicate or map to an idempotent logical transition.

`deliver(e,e,...,e)` must not create more logical state transitions than one accepted event under the workflow contract.

## Progress/liveness
Every nonterminal state declares at least one of:
- enabled transition;
- durable wait condition/event subscription;
- deadline/timeout;
- human-decision dependency;
- explicit suspension.

A state with none of these is an invalid dead state.

Liveness claims require explicit fairness assumptions; PALPATINE does not promise eventual completion when an external dependency can wait forever.

## Durable state
- definition/version;
- instance ID and state version;
- current node/state;
- input/output references;
- wait predicates/subscriptions;
- deadline/timeouts;
- retry attempt identities/counters;
- actor identities;
- child agent/function/action executions;
- terminal result/reason.

## Retry semantics
Retry is an explicit transition with bounded policy. It does not erase previous attempts. External uncertain side effects enter reconciliation rather than blind replay.

## Human review
Human approval is a durable state transition with actor, authority and decision record, not conversational text.

## Automation
Automation maps a trigger/event/schedule/condition into a versioned workflow-start proposal. Trigger evaluation itself cannot bypass workflow/action authorization.

## Verification
Model/state-machine tests must cover duplicate events, crash/restart, waiting, timeout, cancellation, bounded retry, stale state version, child failure and unreachable/dead states.

## Proposed refinement: bounded local reporting vs remote completion — review draft

RESEARCH_GATED / non-normative. Distinguish the local workflow's obligation to report a typed status by a durable deadline from resolution of an outstanding external effect. Under declared available-supervisor and clock-progress assumptions, a bounded reporting policy emits either a justified resolved status or an explicit unresolved status referencing the durable Action/effect ledger. A report of unresolved status does not close reconciliation, prove cancellation, release uncertain liability or authorize retry. Later authenticated observations may resolve the ledger while preserving the original report/history. An external endpoint that can remain silent indefinitely cannot be promised eventual definitive resolution; a lost receipt is not evidence that an effect did not occur.

Persist deadline/remaining retry policy across restart; do not restart timeout budgets on recovery. Define the authoritative clock, supervision availability, escalation and failure modes. If supervision is unavailable, state the conditional nature of the reporting bound. Do not equate local terminal report with business completion. See [external uncertainty and reporting](../../research/FOUNDATIONS.md#external-uncertainty-and-local-reporting). Review ACT-02, ACT-03, CMP-01, WF-01, REC-02, DR-01, UX-01 and SCHED-01 for exact coverage.

