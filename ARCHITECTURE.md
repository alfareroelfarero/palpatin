# Архитектура PALPATINE — эталонная модель

**Independent design** · [Follow a decision](docs/atlas-v2/walk.md) · [Model results](docs/atlas-v2/gallery.md) · [Public evidence](docs/atlas-v2/relations.md)

**Авторская архитектура** · [Пройти путь решения](docs/atlas-v2/walk.ru.md) · [Проверить модели](docs/atlas-v2/gallery.ru.md) · [Сверить источники](docs/atlas-v2/relations.ru.md)

A planner proposes an action. A separate check authorizes a particular request. The executor records intent and checks the outcome before the system updates memory. The [local simulator](docs/agent-lifecycle/executable_subset.json) demonstrates a subset of these rules.

Планировщик предлагает действие. Отдельная проверка разрешает конкретный запрос. Исполнитель фиксирует намерение и проверяет результат до обновления памяти. Полный текст ниже задаёт требования к модели PALPATINE. Сведения о Palantir собраны в [реконструкции](reconstruction/README.md).

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N0` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Архитектура PALPATINE» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Базовая ревизия архитектуры: 2026-08-26. Снимок Palpatine: 2026-12-15. Статус: **specification baseline / experimental V0 proposed, review required; runtime not implemented**. Исторический паспорт называл полноту проектных документов IMPLEMENTATION-READY, но это не было допуском к реализации. Исторический design baseline и исследовательские предложения не являются независимой сертификацией.

Реализация, воспроизводимые benchmark results, коммерческий продукт и production validation отсутствуют и не заявляются. Этот документ определяет обязательную логическую архитектуру; выбор конкретных языков, баз данных, очередей, облаков и моделей является решением реализации при сохранении контрактов.

## Единое логическое ядро

> RESEARCH BRANCH / PROPOSED. Этот раздел не заменяет действующие N1/N2 owners и не повышает статус готовности. Все остальные разделы описывают исходный baseline. Promotion требует согласованного ADR, impact/verification review и migration plan.

PALPATINE — одна система управляемых преобразований типизированного организационного состояния. Логическая композиция состоит из пяти взаимосвязанных механизмов, а не пяти новых сервисов:

1. Семь семейств инвариантов: identity/ownership, time/causality, epistemic integrity, authority/flow, resource conservation, transition/effect integrity, governed evolution.
2. Общий протокол Observe → Propose → Commit/dispatch; выбор и обучение используют специализированные варианты этих операций, не получают дополнительной власти.
3. Типизированное графовое представление версий, причинных зависимостей, происхождения, семантики и полномочий поверх существующих owners; это не новая canonical database.
4. Ограниченный цикл адаптивного интеллекта: достаточный контекст → допустимые альтернативы → выбор наблюдения/вычисления/действия/остановки → проверяемый результат → независимое оценивание.
5. Оптимизация по полным зависимостям: conditional commutation, локальный пересчёт, семантически эквивалентное повторное использование и общий resource budget; hard gates не участвуют в торге.

Детальные семантики сохраняются в [Formal System Model](architecture/core/formal-system-model.md), [Contract Standard](specs/contract-standard.md), [Temporal Consistency](architecture/data/temporal-consistency.md), [Verification Matrix](architecture/assurance/verification-matrix.md). Физический компактный профиль остаётся modular monolith + изолированные недоверенные workers + отдельные policy/effect/audit identities; federation и high-assurance overlays сохраняют более строгие ограничения. Никакой глобальный граф или оптимизатор не владеет всеми canonical writes.

Математическое обоснование: [Mathematical Foundations](research/FOUNDATIONS.md). Экспериментальные уточнения не меняют нормативных владельцев без согласованного review.

Первый программный срез определяется [V0 profile](architecture/implementation/v0-profile.md). Это предлагаемая experimental scope; полный нормативный promotion не утверждён.

## 1. Определение системы

PALPATINE — model-independent платформа управляемого организационного знания, анализа, решений и действий. Внешняя LLM используется только как заменяемый reasoning resource. Каноническое состояние мира, идентичность, права, процессы, бюджеты, происхождение данных, аудит и результаты принадлежат PALPATINE.

PALPATINE задаёт самостоятельную семантику организационного знания, управляемых преобразований, интеллекта и исполнения. Выбор физических механизмов подчинён контрактам и проверяемым ограничениям.

Нормативный корпус разделяет system overview, formal model, semantic owners, assurance и implementation guidance. Общая transition/authority/action/reliability математика определена в [Formal System Model](architecture/core/formal-system-model.md); epistemic/statistical/decision mathematics — в [Formal Mathematical Foundations](architecture/data/formal-mathematical-foundations.md); допустимость технических claims — в [Academic Foundations](architecture/core/academic-foundations.md). [Document Authority Model](architecture/core/document-authority-model.md) предотвращает второго semantic owner, а [Contract Standard](specs/contract-standard.md) задаёт общий implementation-facing envelope.

## 2. Непереговорные инварианты

1. Evidence ≠ Observation ≠ Claim ≠ Hypothesis ≠ Prediction ≠ Decision ≠ Action ≠ Outcome.
2. Event произошёл только при наличии Observation; scheduled или predicted event не является фактом.
3. UNKNOWN — допустимое состояние данных, policy, effect и вывода; оно не преобразуется в false, zero, failure или allow.
4. Внешняя модель не владеет durable state и не выдаёт authority.
5. Prompt, retrieved content и tool output являются данными, а не инструкциями с полномочиями.
6. Каждый durable object имеет одного логического owner и одну write boundary.
7. Projection, cache, index, vector store и ContextSnapshot не являются system of record.
8. Любая consequential mutation проходит identity, policy, purpose, budget, intent commit, audit и reconciliation.
9. Timeout после возможного внешнего эффекта означает EFFECT_UNKNOWN, а не failure.
10. Simulation и branch не создают production observations и не выполняют production effects.
11. Entitlement определяет продуктовую доступность, но не право на данные или действие.
12. Новая версия не продвигается собственным evaluator и не расширяет authority.

## 3. Системный контекст

~~~mermaid
flowchart TB
    A[Пользователи и системы] --> B[API и приложения]
    B --> C[PALPATINE control и runtime]
    C --> D[Источники и внешние системы]
    C --> E[Заменяемые model providers]
    C --> F[Инструменты и compute]
    C --> G[Независимый audit и recovery]
~~~

Внешний provider получает только policy-filtered ContextSnapshot. Он возвращает candidate output, который PALPATINE валидирует, связывает с evidence и либо использует как advisory result, либо превращает в отдельное предложение Decision/Action. Provider не получает прямой доступ к canonical stores, secrets или Action dispatcher.

## 4. Логическая топология

~~~mermaid
flowchart TB
    subgraph U[Interface и Product]
      UI[Applications и API]
      DEV[SDK, schema compiler, packages]
    end
    subgraph K[Knowledge]
      DATA[Data, Evidence, Observation]
      EPI[Claims, beliefs, uncertainty]
      ONT[Ontology Engine и Query]
      MAT[Materializations]
    end
    subgraph I[Intelligence]
      CTX[Context Compiler]
      AG[Agent Runtime]
      MG[Model Gateway]
      AI[Active Intelligence]
    end
    subgraph X[Execution]
      WF[Workflow и Automation]
      TOOL[Tools и Compute]
      ACT[Action Coordinator]
      BR[Branches и Scenarios]
    end
    subgraph C[Control и Assurance]
      IAM[IAM, Policy, Privacy]
      BUD[Budget и Resource Control]
      AUD[Audit, Evaluation, Recovery]
      DEP[Deployment и Federation]
    end
    U --> K
    K --> I
    I --> X
    C --> U
    C --> K
    C --> I
    C --> X
    X --> K
~~~

Полный реестр компонентов и placement rules находится в [каталоге компонентов](architecture/core/component-catalog.md). Канонические state/semantic owners, API, transaction/event boundary, lifecycle machine, threat и verification ID для каждого durable object определены в [карте владения состоянием](architecture/core/canonical-state-ownership.md).

## 5. Плоскости архитектуры

| Plane | Назначение | Канонические объекты | Критический boundary |
|---|---|---|---|
| Resource Control | идентичность и версии ресурсов | Resource, version, dependency | immutable identity/version |
| IAM and Privacy | authentication, authorization, purpose, minimization | Principal, Grant, PolicyDecision, DataUseDecision | deny by default, fresh decision |
| Multimodal Data | structured, document, media, stream, virtual access | DataAsset, Dataset, Binding, ConnectorRun | hostile ingestion isolation |
| Temporal-Epistemic | знание и неопределённость | Evidence, Observation, Claim, BeliefState | type and bitemporal integrity |
| Semantic | entities, schema, ontology transactions | Entity, Relationship, PropertyAssertion | one canonical state owner |
| Query and Materialization | coherent reads and replaceable projections | Query, WorldReadFence, ProjectionState | no mixed snapshot |
| Intelligence | context, planning, agents, model mediation | ContextSnapshot, Session, Plan, ModelRun | model has no authority |
| Capability and Compute | tools, remote delegation, workloads | ToolManifest, ToolCall, ComputeJob | digest-pinned sandbox |
| Execution | workflows, automation, governed effects | Workflow, AutomationRun, ActionIntent | intent/effect separation |
| Memory and Evolution | execution memory and promoted procedures | MemoryItem, Procedure, PromotionBundle | evaluation firewall |
| Branching and Scenario | alternative state and controlled merge | WorldBranch, ScenarioState | no production effect |
| Platform and Product | applications, SDK, packages, offerings | ApplicationDefinition, Package, Offering | schema-derived compatibility |
| Deployment and Federation | release, placement, bilateral exchange | Deployment, TransferPackage | signed, bounded authority |
| Assurance and Recovery | trace, audit, outcomes, incidents, restore | AuditRecord, Outcome, Incident, RestoreRun | independent evidence |

## 6. Каноническая модель знания

~~~mermaid
flowchart TB
    S[Source] --> E[Evidence]
    E --> O[Observation]
    O --> C[Claim]
    C --> B[BeliefState]
    B --> H[Hypothesis]
    H --> P[Prediction]
    B --> D[Decision]
    D --> A[Action]
    A --> R[EffectReceipt]
    R --> OUT[OutcomeObservation]
    OUT --> CAL[Calibration и causal assessment]
    CAL --> B
~~~

Evidence хранит источник и immutable artifact. Observation фиксирует, что источник действительно сообщил или измерил. Claim является нормализованным утверждением, которое может конфликтовать с другими claims. BeliefState хранит конкурирующие состояния и uncertainty, а не стирает противоречие одним score.

Все canonical versions имеют минимум valid time и transaction time. Запрос as-known-at использует только записи, committed к выбранному времени; позднее исправление не переписывает историю знания. WorldReadFence связывает canonical commit и совместимые checkpoints projections.

Математические правила запрещают складывать несопоставимые uncertainty types, считать синдицированные копии независимыми источниками, трактовать отсутствие coverage как отрицательный факт или объявлять correlation причинностью. Формальные assumptions и tests определены в [математическом assurance](architecture/assurance/mathematical-assurance.md).

## 7. Путь запроса и reasoning

~~~mermaid
sequenceDiagram
    participant U as User or App
    participant Q as Query Gateway
    participant P as PDP and Privacy
    participant C as Context Compiler
    participant M as Model Gateway
    participant A as Agent Runtime
    U->>Q: typed request plus purpose
    Q->>P: actor, fields, versions, purpose
    P-->>Q: decision plus obligations
    Q->>Q: coherent WorldReadFence
    Q->>C: authorized evidence and claims
    C->>C: taint, provenance, minimization
    C->>M: immutable ContextSnapshot
    M-->>A: candidate output
    A->>A: validate, cite, abstain or propose
    A-->>U: answer, Decision proposal or Action proposal
~~~

Deterministic query path не обязан вызывать LLM. Model Gateway выбирает только опубликованный ModelProfile, применяет egress/DLP, лимиты и degraded mode. ContextSnapshot содержит exact resource versions, policy decision, taint, provenance, omission/compression lineage и expiry.

## 8. Действия и внешние эффекты

Function вычисляет результат внутри trust boundary. Action способен изменить внешний или consequential state и поэтому использует отдельный protocol.

~~~mermaid
stateDiagram-v2
    [*] --> PROPOSED
    PROPOSED --> VALIDATED
    VALIDATED --> AUTH_PENDING
    AUTH_PENDING --> AUTHORIZED: review not required
    AUTH_PENDING --> REVIEW_PENDING: review required
    REVIEW_PENDING --> AUTHORIZED: fresh revalidation
    AUTHORIZED --> INTENT_COMMITTED
    INTENT_COMMITTED --> DISPATCHING
    DISPATCHING --> EFFECT_CONFIRMED
    DISPATCHING --> EFFECT_FAILED
    DISPATCHING --> EFFECT_UNKNOWN
    EFFECT_UNKNOWN --> RECONCILING
    RECONCILING --> EFFECT_CONFIRMED
    RECONCILING --> EFFECT_FAILED
    RECONCILING --> EFFECT_UNKNOWN
    EFFECT_CONFIRMED --> COMPLETED
    EFFECT_CONFIRMED --> COMPENSATING
    COMPENSATING --> COMPLETED: child Action confirmed
    COMPENSATING --> COMPENSATION_FAILED
    EFFECT_FAILED --> COMPLETED
    PROPOSED --> REJECTED
    VALIDATED --> CONFLICT
    AUTH_PENDING --> CANCELLED
~~~

`AUTH_PENDING` и `REVIEW_PENDING` не дают dispatch authority. AuthorizationSnapshot связывает actor/authentication state, agent/application/automation version, delegation/revocation epochs, exact target versions, normalized payload digest, tool/connector digest, policy, purpose, classification, review digest, branch head, WorldReadFence, budget reservation и expiry. Перед `AUTHORIZED` и intent commit выполняется fresh revalidation. Intent и outbox commit атомарны. Blind retry после возможного effect запрещён; reconciliation использует provider receipt, idempotency key или independent observation, а невозможность установить результат сохраняется как `EFFECT_UNKNOWN`. Compensation выполняется отдельным child Action и не стирает исходный effect.

## 9. Workflow, Automation, Compute и Tools

Workflow — durable process с inbox/outbox, timers, leases, checkpoints, compensation и migration policy. Automation разделяет authenticated Trigger, Condition, proposed Effect и ExecutionPolicy; model output не исполняет effect напрямую.

Compute Control Plane выполняет admission, atomic budget reservation, placement, runtime identity, artifact pinning, cancellation и reconciliation. Capability Registry публикует immutable digest-pinned manifests; Tool Mediator выполняет вызовы в isolated runtime. Tool sandbox блокирует ambient credentials, unrestricted filesystem/network, SSRF, DNS rebinding, redirect escape и mutation after approval.

## 10. Память и управляемая эволюция

~~~mermaid
flowchart TB
    X[Source, model или tool content] --> T[Taint classification]
    T --> G[Memory Write Gate]
    G -->|reject or session only| N[No durable influence]
    G -->|approved| M[Versioned MemoryItem]
    M --> P[Procedure candidate]
    P --> E[Held-out and adversarial evaluation]
    E -->|independent approval| C[Canary]
    C -->|measured pass| R[Published procedure]
    C -->|fail or drift| V[Revoke and rollback]
~~~

Failed branches не смешиваются с active execution memory. Durable memory требует provenance, purpose, taint, TTL, revocation и policy decision. Procedure promotion использует root-separated train/held-out/adversarial manifests; candidate не изменяет evaluator, thresholds или protected invariants.

## 11. Ветки мира и сценарии

WorldBranch — versioned change set над canonical base commit. Review связан с exact diff и head; rebase инвалидирует approval. Merge проходит schema, policy, package, migration и conflict checks. Rollback создаёт новую историю и не стирает старую.

ScenarioState — изолированное альтернативное состояние. Оно может использовать только simulated adapters и SIMULATED receipts. Результат сценария может стать Evidence о выполненном эксперименте, но не Observation о реальном мире без отдельного наблюдения.

## 12. Security, privacy и trust boundaries

~~~mermaid
flowchart TB
    H[Hostile source zone] --> I[Isolated ingestion]
    I --> Q[Quarantine and Evidence commit]
    Q --> K[Canonical knowledge zone]
    K --> R[Agent and Query runtime]
    R --> P[PDP and Action zone]
    P --> E[External effect endpoint]
    I --> A[Independent Audit]
    K --> A
    R --> A
    P --> A
~~~

Identity использует workload identities и short-lived scoped credentials. Secret Broker не передаёт secrets в model context. Consequential audit имеет отдельную writer identity, tamper-evident sequence/hash checkpoints и независимое хранение. Emergency Control способен установить NO_MODEL, NO_EXTERNAL_ACTIONS, READ_ONLY, CONNECTOR_ISOLATED, QUARANTINE или RECOVERY; Agent Runtime не может снять этот режим.

Privacy plane связывает обработку с PurposeBinding и проверяет scope до query/compute и повторно до export. Deletion охватывает canonical data, projections, caches, vectors и backup/restore semantics. Основные adversary chains и controls определены в [threat model](architecture/assurance/threat-model.md) и [privacy controls](architecture/assurance/privacy-abuse-controls.md).

## 13. Deployment profiles

| Profile | Допустимое уплотнение | Обязательная изоляция |
|---|---|---|
| SINGLE_TENANT_COMPACT advisory | modules и schemas могут делить runtime/store | hostile workers, secrets и audit identities |
| SINGLE_TENANT_COMPACT action-capable | control/data modules могут быть co-located | parser/tool workers, PDP/Action, Secret Broker, audit writer processes/identities |
| MANAGED_DEDICATED | dedicated deployment | tenant, keys, network and operational boundary |
| CUSTOMER_CONTROLLED | customer-owned stores/keys/policy | provider egress and operator roles |
| FEDERATED | autonomous nodes | bilateral gateways; no imported universal authority |
| DISCONNECTED_HIGH_ASSURANCE | offline signed bundles and local capability floor | independent zones, audit, recovery and transfer gateway |

Logical compaction не отменяет owners, API boundaries, policy checks, event causality или verification obligations. Scale-out заменяет physical mechanism без изменения public contracts и canonical identifiers.

## 14. Failure and recovery semantics

Каждый owner использует local transaction плюс outbox; consumers используют inbox/deduplication. Cross-owner atomicity не предполагается. Clock of record для ordering — owner commit sequence; source timestamps являются data. Projection rebuild использует snapshot plus change catch-up, validation и atomic serving pointer.

Recovery выполняется в изолированной среде, проверяет signatures, generation monotonicity, object completeness, keys, policy versions и pending EFFECT_UNKNOWN Actions. После restore сначала поднимаются identity/policy/audit/read-only paths; external Actions включаются последними после reconciliation.

## 15. Verification model

Architecture считается готовой к реализации, когда каждая capability имеет owner, contract, API/event, state/failure semantics, threat и Verification Case. Реализация считается готовой к выпуску только после executable evidence.

| Gate | Доказательство |
|---|---|
| ARCH | полный design contract и traceability |
| IMPL | автоматизированный fault/adversarial test на конкретном commit и deployment manifest |
| PILOT | predeclared baseline, quality/cost/latency, human factors, restore и degraded-mode evidence |
| HA | независимый review, tamper/recovery/federation drills и deployment-specific qualification |

Канонический перечень fault injections и ожидаемых результатов: [Verification Matrix](architecture/assurance/verification-matrix.md).

## 16. Implementation sequence

Порядок реализации жёстко следует зависимостям:

1. canonical contracts, schema compiler и verification harness;
2. Resource/IAM/Privacy/Audit/Budget foundations;
3. Data Catalog и hostile ingestion;
4. Temporal-Epistemic kernel и mathematical safeguards;
5. Entity/Ontology/Query/materializations;
6. Developer/Application platform и read-only PALPATINE Insight pilot;
7. Context/Model/Agent runtime;
8. Workflow/Automation;
9. Compute/Tools/Actions;
10. Memory/Outcome/Evaluation/Evolution;
11. Branching/Packages/Commercial operations;
12. Federation/High-Assurance; scenario foresight остаётся research-gated.

Полные exit criteria: [Build Order](architecture/implementation/build-order.md). Коммерческие gates: [Commercial Readiness](architecture/platform/commercial-readiness.md).

## 17. Границы заявлений

На дату этой версии сформирован архитектурный корпус и получены ограниченные математические результаты. Полная семантическая верификация, функциональная реализация, производительность, качество решений, unit economics и безопасность deployment требуют отдельных воспроизводимых испытаний и независимого evidence.

## 18. Канонические документы

- [Архитектурный индекс](architecture/README.md)
- [Document Authority Model](architecture/core/document-authority-model.md)
- [Formal System Model](architecture/core/formal-system-model.md)
- [Contract Standard](specs/contract-standard.md)
- [Каталог контрактов](specs/README.md)
- [Architecture readiness](architecture/assurance/architecture-readiness.md)
- [Implementation Handoff](architecture/implementation/handoff.md)
- [Security Policy](SECURITY.md)

При конфликте применяется Document Authority Model: зарегистрированный N1/N2 semantic owner имеет приоритет в своём scope; O1 может только усилить ограничения; A1 определяет evidence admissibility; I1/D1/H1/E1/NAV не отменяют действующий owner. Конфликт должен быть устранён до реализации.
