# Resource Scheduling and Admission Control

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Resource Scheduling and Admission Control» в реализацию без выбора конкретного technology stack. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **optional operations-science specialization (`N2 + I1`) of Adaptive Compute/ResourceBudget semantics**.

Purpose: govern concurrent expensive model/tool work when per-session hard budgets alone are insufficient to guarantee tail latency, fairness or system stability.

## Separation rule

`ResourceBudget` constrains one execution. `Scheduler` allocates shared capacity among many executions. Neither changes authority or epistemic truth.

## Queue model

A deployment MAY model a resource pool by:

- arrival process/rate `lambda`;
- service-time/work distribution `S`;
- concurrency/server capacity `c`;
- memory/KV/tool quotas;
- priority/deadline class;
- preemption/cancellation cost;
- tail-SLO targets;
- dependency/blocking structure.

The selected queueing approximation and stationarity assumptions are explicit. A measured non-stationary workload is not forced into an M/M/c model for convenience.

## Stability

Where a classical load model applies, admission/routing policy must maintain an explicit stability margin rather than operate indefinitely in an overloaded regime. Exact stability condition depends on the queue/network model.

Overload produces controlled admission, degradation, deadline-aware cancellation or queueing; it must not silently bypass safety checks to increase throughput.

## Scheduling objectives

Possible deployment-specific objectives include:
- tail latency/deadline miss probability;
- throughput;
- weighted flow/completion time;
- fairness across tenants/task classes;
- monetary/energy cost;
- provider quota utilization;
- model/tool availability resilience.

A weighted scalar objective requires declared units/utility mapping; hard SLO/security constraints remain separate.

## LLM/tool-specific considerations

Model inference can have multi-stage service behavior (prefill/decode), uncertain output length, dynamic memory pressure and provider-specific rate limits. Tool calls may have external rate limits and long-tailed service times. Scheduling profiles must model the actual dominant constraints rather than only token counts.

## Link to VOC

VOC decides whether optional computation is worth requesting. Scheduling decides when/where an admitted computation receives shared capacity. A positive VOC does not guarantee immediate service under overload.

## Verification

- load/queue simulation and replay;
- overload/admission tests;
- tail-SLO and deadline analysis;
- starvation/fairness tests;
- cancellation/preemption correctness;
- provider outage/failover capacity tests;
- queue-state recovery after restart.

## Evidence basis

Grounded in queueing theory, stochastic scheduling/admission control and recent operations-research work on LLM inference scheduling under two-stage compute, memory and tail-latency constraints.
