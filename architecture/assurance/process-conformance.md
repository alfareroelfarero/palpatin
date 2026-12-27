# Object-Centric Process Conformance

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Object-Centric Process Conformance» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical optional specialization (`N2 + A1`) of Workflow/Event/Trace semantics**.

Purpose: use process-science methods to discover, monitor and verify operational behavior without creating a second source of canonical truth.

## Projection boundary

Process-mining data is a derived projection from canonical events, objects and causal references:

`ProcessLog_v = F_v(EventEnvelope, Trace, ObjectRefs, WorkflowState)`.

The projection MAY use an OCEL-2.0-compatible object-centric shape when useful. It is not a canonical state owner.

## Why object-centric

PALPATINE operations naturally involve multiple interacting objects — actors, resources, cases, Actions, tools, deployments and evidence. A single case-id event log can collapse these relationships and create misleading process models.

Object-centric logs preserve typed event-to-object and object-to-object relations.

## Conformance contract

Given observed process log `L` and declared process/specification model `M`, a conformance evaluator produces:

`ConformanceResult = (scope, deviations, alignments, violated_constraints, uncertainty, data_quality, model_version, log_snapshot)`.

A deviation is evidence that observed execution differs from the selected model; it is not automatically evidence that the execution was unsafe or illegal. The meaning of a deviation depends on the specification/constraint class.

## Supported analysis classes

- process discovery for descriptive analysis;
- conformance/alignment checking;
- deadlock/bottleneck/performance analysis;
- object-centric predictive monitoring;
- regulation/process-rule conformance where requirements are formally representable;
- comparative analysis across AgentVersion/Procedure/deployment versions.

## Data-quality boundary

Conformance is invalid or qualified when event/object data is incomplete, duplicated, temporally inconsistent or incorrectly correlated. Process-data-quality checks therefore precede strong conformance claims.

Wall-clock order alone does not replace the platform happens-before relation.

## Prescriptive boundary

Predictive or prescriptive process recommendations are DecisionAnalysis artifacts. They cannot become Actions without normal authority/policy/precondition/review gates. Observational process patterns do not establish causal intervention effects.

## Verification

- projection equivalence/rebuild tests;
- object/event identity preservation;
- known-conformance synthetic traces;
- missing/duplicated/misordered event corruption tests;
- model overspecification/underspecification tests;
- comparison of classical case-centric and object-centric projections;
- no derived process model becomes canonical truth by discovery alone.

## Evidence basis

Grounded in process mining, object-centric event logs/process models, workflow nets, conformance checking and 2025–2026 work on object-centric predictive monitoring, data-aware SMT conformance and regulatory process monitoring.
