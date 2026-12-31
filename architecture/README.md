# Индекс архитектуры PALPATINE

[PALPATINE · EN](../README.md) · [PALPATINE · RU](../README.ru.md) · [Repository map / Карта репозитория](../docs/REPOSITORY_MAP.md)

**04 / Architecture · Архитектура**

**From observation to a verified decision.** This is an independent, technology-neutral architecture specification: how a system could select permitted information, compare alternatives, authorize an exact action, establish its outcome and admit knowledge.

**От наблюдения к проверенному решению.** Авторская проектная модель объясняет, откуда берутся данные, кто владеет состоянием, как формируется решение, кто разрешает действие и что после проверки результата может остаться в памяти.

> **Status / Статус:** independent specification baseline. The experimental V0 profile is proposed and requires review. No deployed runtime or verified proprietary Palantir implementation. / Авторская спецификация; V0 предложен, нужен review. Рабочая платформа и закрытая архитектура Palantir не подтверждены.

**[Design overview / Общая архитектура](../ARCHITECTURE.md)** · **[Walk through a decision / Путь решения](../docs/atlas-v2/walk.ru.md)** · **[67 logical contracts / 67 контрактов](../specs/README.md)**

[Walkthrough EN](../docs/atlas-v2/walk.md) · [Public evidence / Публичное исследование](../reconstruction/README.md) · [Evidence scope / Границы реконструкции](../docs/atlas-v2/relations.ru.md)

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/decision-map-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/decision-map-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/decision-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/decision-map.svg">
  <img src="../docs/editorial/guide/en/decision-map.svg" width="680" alt="Independent design: ten steps from intent to memory. If the receipt is missing, the normal path stops at step eight.">
</picture>

*From intent to memory / От намерения к памяти.* An independent architecture map, not a deployed system. [Русская схема](../docs/editorial/guide/ru/decision-map.svg) · [Тёмная версия](../docs/editorial/guide/ru/decision-map-dark.svg) · [Text route / Текстовый маршрут](../docs/atlas-v2/walk.ru.md)

## Start here / С чего начать

| Question / Вопрос | Design entry / Проектный документ | Contract example / Пример контракта |
|---|---|---|
| 01 · Identity and ownership / Кто владеет состоянием? | [State ownership](core/canonical-state-ownership.md) · [Component catalog](core/component-catalog.md) | [Resource](../specs/control/resource.md) |
| 02 · Evidence and time / Что было известно в момент решения? | [Temporal-Epistemic Kernel](core/temporal-epistemic-kernel.md) · [Temporal consistency](data/temporal-consistency.md) | [Observation](../specs/domain/observation.md) · [TemporalVersion](../specs/domain/temporal-version.md) |
| 03 · Context / Что видит агент и почему? | [Context retrieval](intelligence/context-retrieval.md) · [Trust boundaries](core/trust-boundaries.md) | [ContextSnapshot](../specs/execution/context-snapshot.md) |
| 04 · Planning / Какие варианты допустимы? | [Agent runtime](intelligence/agent-runtime.md) · [Active Intelligence Planner](intelligence/active-intelligence-planner.md) | [DecisionRecord](../specs/execution/decision-record.md) |
| 05 · Execution / Кто разрешает действие, как проверить исход? | [Functions and Actions](execution/functions-actions.md) · [State machines](execution/state-machines.md) | [ToolCall](../specs/execution/tool-call.md) · [Action](../specs/execution/action.md) |
| 06 · Memory / Что можно сохранить и использовать снова? | [Execution and procedural memory](data/execution-procedural-memory.md) · [Memory and learning security](assurance/memory-learning-security.md) | [ExecutionMemory](../specs/execution/execution-memory.md) · [Memory contracts](../specs/assurance/memory-learning.md) |
| 07 · Verification / Что необходимо доказать до реализации? | [Verification Matrix](assurance/verification-matrix.md) · [Experimental V0](implementation/v0-profile.md) | [Contract Standard](../specs/contract-standard.md) |

## Run the demonstrator / Запустить демонстратор

The local CARTON-DEMO simulator v2 runs one synthetic inventory scenario without real external actions or a persistent production memory. It illustrates the decision/receipt boundary, not the full architecture. / Локальный учебный сценарий иллюстрирует проверку результата; он не является реализацией всей архитектуры.

From the repository root / Из корня репозитория:

```sh
python3 scripts/quickstart.py --lang ru
python3 -B docs/agent-lifecycle/scenario_tests/test_simulator_v2.py
```

[Active lifecycle / Действующий сценарий](../docs/agent-lifecycle/agent_lifecycle.md) · [V2 guards / Ограничения](../docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Finite experiments / Конечные эксперименты](../docs/RESEARCH_RESULTS.md)

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `NAV` |
| Статус | NAVIGATION — индекс канонического корпуса |
| Что | Индексирует и делает достижимым канонический корпус вокруг темы «Индекс архитектуры PALPATINE»; сам не создаёт runtime semantics. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает orphan-документы, stale paths и неявный порядок чтения. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **SPECIFICATION BASELINE**, версия 2026-08-26. V0 предложен, требуется review; рабочая реализация и operational evidence отсутствуют.

## Нормативный порядок

При конфликте применяется [Document Authority Model](core/document-authority-model.md): зарегистрированный N1/N2 semantic owner имеет приоритет в своём scope; O1 только усиливает ограничения; A1 определяет evidence admissibility; I1/D1/H1/E1/NAV и более старый ADR не отменяют действующий owner. Конфликт является release blocker и должен быть устранён, а не интерпретирован локально.

## Контракт чтения каждого документа

Каждый файл корпуса обязан явно отвечать: **что** он определяет и где его scope заканчивается; **как** работают contracts, owners, transitions, failures и verification; **зачем** boundary существует — какой failure/ambiguity он предотвращает и какой residual risk остаётся. ADR выражает это через Context/Decision/Consequences, assurance file — через claim/falsification/evidence, implementation file — через inputs/deliverables/exit gates, NAV file — через descriptions и authority links. Отсутствие одного ответа даёт `PARTIAL_DOCUMENT` и не подтверждает полноту спецификации; допуск V0 и реализация проверяются отдельно.

Точная роль документа и canonical owner определяются [Document Authority Model](core/document-authority-model.md); точный state owner — [Canonical State Ownership](core/canonical-state-ownership.md). Имена state owners являются identifiers и не заменяются локальными aliases.

## Core

The invariant and ownership layer: what the design means, who may change it and where its trust boundary lies. / Инварианты, владельцы и границы доверия.

- [Document Authority Model](core/document-authority-model.md) — один semantic owner на material concept.
- [Academic Foundations](core/academic-foundations.md) — admissibility и evidence classes технических claims.
- [Formal System Model](core/formal-system-model.md) — общая transition/authority/action/workflow/recovery математика.
- [Canonical state ownership](core/canonical-state-ownership.md) — owner/API/transaction/event/threat/test для durable state.
- [Component catalog](core/component-catalog.md) — полный логический состав и placement.
- [Architecture scope](core/architecture-scope.md) — границы системы и замещаемость реализации.
- [Temporal-Epistemic Kernel](core/temporal-epistemic-kernel.md) — модель знания и времени.
- [Constraint profile](core/constraint-profile.md) — ограничения реализации.
- [Trust boundaries](core/trust-boundaries.md) — зоны и переходы доверия.

## ADR

Decision records: why particular boundaries and the compact runtime profile were selected. / Причины принятых архитектурных решений.

- [0001 Core invariants](adr/0001-core-invariants.md)
- [0002 External LLM only](adr/0002-external-llm-only.md)
- [0003 Ontology system of record](adr/0003-ontology-system-of-record.md)
- [0004 Compact runtime profile](adr/0004-compact-runtime.md)
- [0005 Model and world uncertainty](adr/0005-external-model-and-world-uncertainty.md)
- [0006 Temporal-Epistemic Kernel](adr/0006-temporal-epistemic-kernel.md)
- [0007 Execution and procedural memory](adr/0007-execution-and-procedural-memory.md)
- [0008 Active intelligence and compute governance](adr/0008-active-intelligence-and-compute-governance.md)
- [0009 Capability delegation trust](adr/0009-capability-delegation-trust.md)
- [0010 Selective foresight](adr/0010-selective-foresight.md)

## Data и semantic state

Evidence enters the system, is versioned and interpreted without confusing derived views with authoritative state. / Данные, свидетельства, версии, онтология и память.

- [Multimodal Data Plane](data/multimodal-data-plane.md)
- [World data sources](data/world-data-sources.md)
- [Source Registry](data/source-registry.md)
- [Evidence ingestion and versioning](data/evidence-ingestion-versioning.md)
- [Temporal consistency](data/temporal-consistency.md)
- [State consistency](data/state-consistency.md)
- [Entity resolution](data/entity-resolution.md)
- [World-state quality](data/world-state-quality.md)
- [Materialization and query](data/materialization-query-plane.md)
- [Execution and procedural memory](data/execution-procedural-memory.md)
- [Formal mathematical foundations](data/formal-mathematical-foundations.md)
- [Lifecycle, retention and deletion](data/data-lifecycle-retention-deletion.md)
- [Ontology and world model](semantic/ontology-world-model.md)
- [Ontology Engine](semantic/ontology-engine.md)

## Intelligence

A reasoning loop built around permitted context, alternative plans and replaceable model providers. / Контекст, планирование, модели и инструменты.

- [Agent Runtime](intelligence/agent-runtime.md)
- [Context retrieval and compilation](intelligence/context-retrieval.md)
- [Context decision fidelity](intelligence/context-decision-fidelity.md)
- [Model Gateway](intelligence/model-gateway.md)
- [Model routing and degraded mode](intelligence/model-routing-degraded-mode.md)
- [LLM Resource Governor](intelligence/llm-resource-governor.md)
- [Hierarchical planning](intelligence/hierarchical-planning.md)
- [Active Intelligence Planner](intelligence/active-intelligence-planner.md)
- [Tool and Capability Plane](intelligence/tool-capability-plane.md)
- [Selective Foresight Governor](intelligence/foresight-governor.md)
- [Robust decision profile](intelligence/robust-decision-profile.md)

## Execution и альтернативное состояние

The line between a proposal, a committed intention, a verified outcome and a hypothetical branch. / Переходы, намерения, события и альтернативные состояния.

- [Functions and Actions](execution/functions-actions.md)
- [Canonical state machines](execution/state-machines.md)
- [Event catalog](execution/event-catalog.md)
- [Workflows](execution/workflows-automation.md)
- [Automation Plane](execution/automation-plane.md)
- [Capability delegation](execution/capability-delegation.md)
- [World branches and scenarios](execution/world-branching-scenarios.md)

## Control и deployment

Resource governance and authorization, plus the proposed placement of modules. / Управление ресурсами, полномочиями и размещением.

- [IAM and zero trust](control/iam-zero-trust.md)
- [Security policy](control/security-policy.md)
- [Configuration and secrets](control/configuration-secrets.md)
- [Resource Control Plane](control/resource-control-plane.md)
- [Resource Budget Ledger](control/resource-budget-ledger.md)
- [Compute Plane](control/compute-plane.md)
- [Execution substrate](control/execution-substrate.md)
- [Adaptive Compute Governor](control/adaptive-compute-governor.md)
- [Evolution Governor](control/evolution-governor.md)
- [Runtime assurance](control/runtime-assurance.md)
- [Resource scheduling](control/resource-scheduling.md)
- [Distributed runtime](control/distributed-runtime.md)
- [Compact runtime profile](control/compact-runtime-profile.md)
- [Deployment topology](control/deployment-topology.md)
- [Deployment lifecycle](control/deployment-lifecycle.md)
- [Supply-chain artifacts](control/supply-chain-artifacts.md)

## Interface, platform и commercial

Proposed contracts for applications, operators and products. / Интерфейсы, операторские приложения и платформенные требования.

- [API contracts](interface/api-contracts.md)
- [Human operational applications](interface/human-operational-apps.md)
- [Operator safety](interface/operator-safety.md)
- [Human-AI delegation and team evaluation](interface/human-ai-delegation.md)
- [Platform index](platform/README.md)
- [Developer, Application and Product Plane](platform/developer-application-product.md)
- [Commercial readiness](platform/commercial-readiness.md)

## Assurance

What each claim requires before it can be accepted: independent checks, uncertainty, lineage and recovery. / Верификация, оценка и восстановление.

- [Academic Justification Matrix](assurance/academic-justification-matrix.md)
- [Threat model](assurance/threat-model.md)
- [Privacy and abuse controls](assurance/privacy-abuse-controls.md)
- [Mathematical assurance](assurance/mathematical-assurance.md)
- [Memory and learning security](assurance/memory-learning-security.md)
- [Evaluation](assurance/evaluation.md)
- [Outcome calibration](assurance/outcome-calibration.md)
- [Statistical risk control](assurance/statistical-risk-control.md)
- [Causal policy evaluation](assurance/causal-policy-evaluation.md)
- [Privacy accounting](assurance/privacy-accounting.md)
- [Process conformance](assurance/process-conformance.md)
- [System safety case](assurance/system-safety-case.md)
- [Trajectory evaluation](assurance/trajectory-evaluation.md)
- [Feedback loops](assurance/feedback-loops.md)
- [Observability and lineage](assurance/observability-lineage.md)
- [Audit and recovery integrity](assurance/audit-recovery-integrity.md)
- [Recovery and continuity](assurance/recovery-continuity.md)
- [Incident forensics](assurance/incident-forensics.md)
- [Non-functional requirements](assurance/nonfunctional-requirements.md)
- [Verification Matrix](assurance/verification-matrix.md)

## High-assurance overlay

Additional proposed constraints for higher assurance; no certified deployment is implied. / Дополнительные проектные ограничения, не сертификат.

- [Profile index](high-assurance/README.md)
- [Deployment zones](high-assurance/deployment-zones.md)
- [Authority federation](high-assurance/authority-federation.md)
- [Data Transfer Gateway](high-assurance/data-transfer-gateway.md)
- [Assurance gates](high-assurance/assurance-gates.md)
- [Operating responsibility](high-assurance/operating-responsibility.md)
- [Regulatory baseline](high-assurance/regulatory-baseline.md)
- [Architecture readiness](assurance/architecture-readiness.md)

## Передача в реализацию

The planned path toward V0, not evidence that V0 has passed its gates. / План реализации, а не результат её приёмки.

- [Build Order](implementation/build-order.md)
- [Experimental V0 profile](implementation/v0-profile.md)
- [Implementation Handoff](implementation/handoff.md)
- [Reference Profile](implementation/reference-profile.md)
- [Contract Phase Map](implementation/contract-phase-map.md)

Все technology-neutral object schemas индексируются отдельно в [specs](../specs/README.md). Исследовательские материалы не являются каноном и находятся в [research](../research/README.md).


### Historical source anchors / Исторические привязки

The 2.8 documentation status correction changes one passport row (physical line 9) in 19 files referred to by 29 historical obligations. The frozen [obligation register](../research/unified-core-obligations-009.json) retains its original source Git blob, exact line and text. The [validator](../scripts/validate-investigation.py) verifies the current corrected row at line 9, reverses only that one exact byte sequence for the explicitly listed path/obligation/line tuples, hashes the reconstructed historical blob and checks the anchor text in both versions. All other 69 anchors still require a raw-byte Git blob match. No historical text or source ID is silently rewritten.

Редакция 2.8 уточняет статус спецификации, а не изменяет содержание обязательств. В 19 привязанных документах заменена только строка паспорта №9; 29 исторических привязок проверяются по точному восстановленному старому Git blob и неизменным строкам в обеих редакциях. Остальные 69 проверяются непосредственно по исходному blob. Необозначенный путь, другая строка, возврат прежнего статуса, сдвиг строки или дополнительная правка отклоняются.
