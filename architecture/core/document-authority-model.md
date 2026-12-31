# Модель нормативной силы документов PALPATINE

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Модель нормативной силы документов PALPATINE» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **N1 — canonical document-governance contract**, версия 2026-08-26.

Документ управляет семантической властью документов, а не runtime authority. Цель — один нормативный owner для каждого материального понятия без потери специализаций, assurance overlays и implementation guidance.

## 1. Базовое правило

Для каждого понятия q существует ровно один нормативный semantic owner в определённом scope:

owner(q) → document.

Другие документы могут специализировать, ограничивать, проверять, реализовывать или объяснять q, но не переопределять его. Несовместимые определения создают BLOCKING_DOCUMENT_CONFLICT. Намеренное изменение owner semantics требует versioned contract change, ADR при достижении порога и обновления Verification Matrix.

State owner и semantic owner различаются. Runtime component владеет durable state; документ владеет его нормативным значением. Полный state-owner registry: [Canonical State Ownership](canonical-state-ownership.md).

Canonical owner name является identifier, а не свободным prose label. `Action Coordinator`, `Evidence Ledger`, `Procedure Registry` и другие имена из owner registry используются в specs дословно. Alias допустим только как UI/display name с явной ссылкой на canonical owner ID; alias не создаёт второй write principal, API или store.

## 2. Роли документов

| Role | Нормативная функция |
|---|---|
| N0 — CANONICAL_OVERVIEW | граница, композиция, словарь и навигация; детали принадлежат N1/N2 |
| N1 — NORMATIVE_FOUNDATION | architecture-wide или domain-foundational semantics/invariants |
| N2 — NORMATIVE_SPECIALIZATION | subsystem contract внутри N1 envelope; не может ослабить foundation |
| O1 — PROFILE_OVERLAY | монотонно усиливает/сужает base profile |
| A1 — ASSURANCE | falsification, measurement, audit и promotion evidence; может отклонить claim, но не изменить runtime meaning |
| I1 — IMPLEMENTATION_GUIDANCE | physical realization/build order без изменения logical semantics |
| D1 — ADR | принятое решение и rationale; не отменяет более новый explicit canonical owner |
| H1 — HISTORICAL EVIDENCE | evidence, history и UNKNOWN; не определяет текущий runtime |
| E1 — AUDIT EVIDENCE | evidence конкретной ревизии; не становится semantic owner исправления |
| NAV | индекс или краткая проекция канона |

Overlay удовлетворяет monotonicity: множество допустимых операций overlay является подмножеством base, если base owner явно не определил versioned extension point.

## 3. Порядок разрешения конфликта

1. Определить точное понятие и scope.
2. Найти semantic owner в §4.
3. Применить его определение.
4. N2 допускается только внутри N1 envelope; O1 — только как усиление.
5. A1 определяет evidence admissibility, не runtime semantics.
6. I1 определяет physical realization, не logical contract.
7. ADR/H1/E1/NAV не отменяют действующий normative owner.
8. Реальное изменение owner проходит ADR/spec/migration/verification discipline до зависимости кода.

## 4. Реестр semantic owners

### Composition, formalism и contracts

| Понятие | Owner |
|---|---|
| composition, system boundary, end-to-end topology | `/ARCHITECTURE.md` |
| document roles/conflict resolution | `core/document-authority-model.md` |
| logical components/placement | `core/component-catalog.md` |
| durable state owner/API/event/threat/test | `core/canonical-state-ownership.md` |
| academic claim admissibility J(c) | `core/academic-foundations.md` |
| cross-system transition/authority/action/workflow/reliability formalism | `core/formal-system-model.md` |
| universal implementation-contract shape | `/specs/contract-standard.md` |
| lifecycle transition grammar | `execution/state-machines.md` |
| event grammar | `execution/event-catalog.md` |

### Data, truth, time и semantics

| Понятие | Owner |
|---|---|
| epistemic ladder and promotion boundary | `core/temporal-epistemic-kernel.md` |
| valid/system time, commit order, WorldReadFence | `data/temporal-consistency.md` |
| formal epistemic/statistical/decision mathematics | `data/formal-mathematical-foundations.md` |
| falsification tests for dependency, coverage, units, uncertainty | `assurance/mathematical-assurance.md` |
| multimodal/virtual data assets and bindings | `data/multimodal-data-plane.md` |
| source authorization and ingestion | `data/source-registry.md`, specialized by `data/evidence-ingestion-versioning.md` |
| canonical/derived consistency and materialization | `data/state-consistency.md`, specialized by `data/materialization-query-plane.md` |
| entity partition/mastering | `data/entity-resolution.md` |
| Ontology model semantics | `semantic/ontology-world-model.md` |
| operational Ontology query/mutation/transaction/CDC/history | `semantic/ontology-engine.md` |
| world-state quality | `data/world-state-quality.md` |

### Identity, security, privacy и assurance

| Понятие | Owner |
|---|---|
| trust topology | `core/trust-boundaries.md` |
| principals/grants/runtime identity/authorization freshness | `control/iam-zero-trust.md` |
| base authority algebra/PDP/PEP/information flow | `control/security-policy.md` |
| purpose binding/minimization/export/deletion/abuse | `assurance/privacy-abuse-controls.md` |
| optional quantitative privacy accounting | `assurance/privacy-accounting.md` |
| adversary chains and mitigations | `assurance/threat-model.md` |
| system-safety hazard/assurance-case specialization | `assurance/system-safety-case.md` |
| trace/lineage | `assurance/observability-lineage.md` |
| consequential audit integrity and restore anti-rollback | `assurance/audit-recovery-integrity.md` |
| operational recovery/RPO/RTO | `assurance/recovery-continuity.md` |
| executable architecture verification | `assurance/verification-matrix.md` |
| component academic justification | `assurance/academic-justification-matrix.md` |

### Intelligence, capability, execution и learning

| Понятие | Owner |
|---|---|
| model mediation | `intelligence/model-gateway.md` |
| context compilation | `intelligence/context-retrieval.md` |
| decision/policy fidelity of compression | `intelligence/context-decision-fidelity.md` |
| session/agent orchestration | `intelligence/agent-runtime.md` |
| active acquisition/EVSI | `intelligence/active-intelligence-planner.md` |
| tool identity/pinning/sandbox/result boundary | `intelligence/tool-capability-plane.md` |
| remote authority attenuation | `execution/capability-delegation.md` |
| compute admission/placement/job/artifact | `control/compute-plane.md` |
| atomic resource budgets | `control/resource-budget-ledger.md` |
| shared-capacity scheduling specialization | `control/resource-scheduling.md` |
| Function/Action intent/effect/reconciliation | `execution/functions-actions.md` |
| durable Workflow | `execution/workflows-automation.md` |
| Trigger/Condition/Effect Automation | `execution/automation-plane.md` |
| WorldBranch/Scenario semantics | `execution/world-branching-scenarios.md` |
| execution/procedural memory lifecycle | `data/execution-procedural-memory.md` |
| taint/memory write/procedure evaluation firewall | `assurance/memory-learning-security.md` |
| bounded evolution | `control/evolution-governor.md` |
| runtime sequence shield specialization | `control/runtime-assurance.md` |

### Outcome, decision и human assurance

| Понятие | Owner |
|---|---|
| prediction/outcome/calibration base semantics | `assurance/outcome-calibration.md` |
| finite-sample/selective risk guarantees | `assurance/statistical-risk-control.md` |
| causal partial identification/OPE | `assurance/causal-policy-evaluation.md` |
| trajectory evaluation | `assurance/trajectory-evaluation.md` |
| object-centric process conformance | `assurance/process-conformance.md` |
| human/model/joint/defer evaluation | `interface/human-ai-delegation.md` |
| robust ambiguity/tail-risk decision profile | `intelligence/robust-decision-profile.md` |
| research-gated foresight | `intelligence/foresight-governor.md` |

### Platform, product и operations

| Понятие | Owner |
|---|---|
| schema compiler, SDK, applications and packages | `platform/developer-application-product.md` |
| offering, metering, SLO, portability and commercial gates | `platform/commercial-readiness.md` |
| execution workload substrate | `control/execution-substrate.md` |
| deployment release/promotion | `control/deployment-lifecycle.md` |
| compact co-location/isolation rules | `control/compact-runtime-profile.md` |
| reference physical profile | `implementation/reference-profile.md` |
| federation and bilateral authority | `high-assurance/authority-federation.md` |
| transfer package semantics | `high-assurance/data-transfer-gateway.md` |
| high-assurance restrictions | `high-assurance/README.md` and local O1 documents |

## 5. Thin-waist registry

| Stable boundary | Semantic owner |
|---|---|
| ResourceRef/VersionRef | `control/resource-control-plane.md` |
| TemporalVersion/WorldReadFence | `data/temporal-consistency.md` |
| DataAsset/Dataset/Binding | `data/multimodal-data-plane.md` |
| Evidence/Observation/Claim/BeliefState type boundary | `core/temporal-epistemic-kernel.md` |
| Ontology Query/Mutation/Transaction/CDC | `semantic/ontology-engine.md` |
| QueryResult/ContextSnapshot | `intelligence/context-retrieval.md` |
| Principal/PolicyDecision/DataUseDecision | `control/iam-zero-trust.md`, `assurance/privacy-abuse-controls.md` by field scope |
| ToolManifest/ToolCall/ToolResult | `intelligence/tool-capability-plane.md` |
| ComputeJob/ComputeArtifact | `control/compute-plane.md` |
| RemoteTask/RemoteArtifact | `execution/capability-delegation.md` |
| ActionProposal/Intent/EffectReceipt | `execution/functions-actions.md` |
| Workflow/AutomationRun | `execution/workflows-automation.md`, `execution/automation-plane.md` |
| WorldBranch/ScenarioState | `execution/world-branching-scenarios.md` |
| EventEnvelope | `execution/event-catalog.md` |
| ApplicationDefinition/SolutionPackage | `platform/developer-application-product.md` |
| DeploymentManifest | `control/deployment-lifecycle.md` |
| TransferPackage/Receipt | `high-assurance/data-transfer-gateway.md` |
| TraceRef/AuditRecord/RecoveryState | `assurance/observability-lineage.md`, `assurance/audit-recovery-integrity.md` by object scope |

Domain Observation создаётся Observation Ledger через extraction/promotion из Evidence. Сырой результат tool invocation называется ToolResult или ToolArtifact и не пересекает epistemic boundary автоматически.

## 6. Contract и file-role rule

Каждый contract в specs объявляет status, semantic owner, state owner, thin-waist role, schema/version semantics и verification references согласно [Contract Standard](../../specs/contract-standard.md). Каждый новый architecture document объявляет роль N1/N2/O1/A1/I1/D1/H1/E1/NAV и либо входит в §4, либо ссылается на owner, который он специализирует.

Каждый architecture file обязан отвечать на три вопроса непосредственно или через короткий document passport и точные normative links:

1. **Что:** responsibility, scope, exclusions и semantic/state owner.
2. **Как:** contracts, APIs/events, state/failure semantics, security/recovery mechanism и verification.
3. **Зачем:** failure class или ambiguity, которую документ устраняет, и residual risk, который остаётся implementation evidence.

ADR удовлетворяет этому правилу через Context/Decision/Consequences; NAV-файл — через назначение индекса, descriptions и authority links; E1/H1 — через baseline/method/findings/status. Документ без одного из трёх ответов считается `PARTIAL_DOCUMENT` и не может подтверждать полноту спецификации; реализация и V0 admission проверяются отдельно.

Файл не становится semantic owner по близости к коду, длине или дате. Полный перечень документов поддерживается навигационными индексами [architecture](../README.md) и [specs](../../specs/README.md), а не статическим count-based реестром.

## 7. Change discipline

Каждое материальное изменение отвечает:

1. Какое понятие и scope меняются?
2. Кто semantic owner и state owner?
3. Это foundation, specialization, overlay, assurance, implementation или history?
4. Меняется ли thin-waist contract/version?
5. Сохраняются ли protected invariants и overlay monotonicity?
6. Нужны ли ADR, migration, compatibility и rollback/forward recovery?
7. Какие verification/evidence artifacts обновляются?
8. Сохраняется ли научная гарантия для declared population/assumptions/support?

Корпус нормализован, когда для каждого q в определённом scope выполняется |NormativeOwners(q)| = 1. Любое число summaries, profiles и tests допустимо; второй независимый owner — нет.
