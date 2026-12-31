# Канонические контракты PALPATINE

[PALPATINE · EN](../README.md) · [PALPATINE · RU](../README.ru.md) · [Repository map / Карта репозитория](../docs/REPOSITORY_MAP.md) · [Architecture / Архитектура](../architecture/README.md)

**05 / Specifications · Контракты**

**67 subject contracts describe the boundaries of the independent PALPATINE design.** A contract defines an object's meaning, owner, identity, version, authority, permitted transitions, failures and verification obligations. These are technology-neutral logical specifications, not deployed endpoints or database tables.

**67 предметных контрактов описывают авторскую систему PALPATINE.** Контракт устанавливает смысл объекта, владельца состояния, версию, полномочия, разрешённые переходы, ошибки и способ проверки. Это логические спецификации, не работающие API или таблицы базы данных.

> **Status / Статус:** specification baseline, independent design. Experimental V0 requires review; the full contracts are not implemented. / Авторская спецификация; V0 требует review. Полная контрактная реализация отсутствует.

**[Contract Standard / Общий стандарт](contract-standard.md)** · **[Owner matrix / Владельцы](../architecture/core/canonical-state-ownership.md)** · **[Verification / Проверки](../architecture/assurance/verification-matrix.md)**

[Design overview](../ARCHITECTURE.md) · [Walkthrough EN](../docs/atlas-v2/walk.md) · [Путь решения](../docs/atlas-v2/walk.ru.md) · [Public reconstruction / Публичное исследование](../reconstruction/README.md) · [Evidence scope / Границы реконструкции](../docs/atlas-v2/relations.ru.md)

**Evidence → Context → Proposal → Authority → Execution → Memory → Review**  
**Свидетельство → Контекст → Предложение → Полномочие → Исполнение → Память → Проверка**

[Decision map / Карта архитектуры](../architecture/README.md)

## Read one decision / Проследить одно решение

Choose the object for each question. The links are proposals for the design, not assertions about a proprietary system. / Сопоставьте вопрос с объектом контракта: это проектные сущности, не утверждение о внутреннем устройстве закрытой платформы.

| Stage / Этап | Question / Вопрос | Start with / Начните с |
|---|---|---|
| 01 · Evidence / Свидетельство | What was actually observed? / Что наблюдали? | [Evidence](domain/evidence.md) · [Observation](domain/observation.md) · [Provenance](domain/provenance.md) |
| 02 · Context / Контекст | Which version and scope may be read? / Какая версия и область доступны? | [Query](execution/query.md) · [ContextSnapshot](execution/context-snapshot.md) |
| 03 · Proposal / Предложение | What is proposed, and what remains uncertain? / Каково предложение и что неизвестно? | [DecisionRecord](execution/decision-record.md) · [RobustDecisionRecord](execution/robust-decision-record.md) |
| 04 · Authority / Полномочие | Who may approve this exact change? / Кто вправе согласовать изменение? | [PolicyDecision](control/policy-decision.md) · [DelegationDecision](execution/delegation-decision.md) |
| 05 · Execution and receipt / Действие и результат | What was dispatched? What outcome is known? / Что отправлено и какой исход подтверждён? | [Action](execution/action.md) · [ToolCall](execution/tool-call.md) · [Outcome](domain/outcome.md) |
| 06 · Memory / Память | What may be retained or reused? / Что допустимо сохранить или переиспользовать? | [ExecutionMemory](execution/execution-memory.md) · [Procedure](execution/procedure.md) · [Memory and learning](assurance/memory-learning.md) |
| 07 · Review / Проверка | What is independently verified? / Что проверено независимо? | [Trace](execution/trace.md) · [SafetyCase](assurance/safety-case.md) · [Verification Matrix](../architecture/assurance/verification-matrix.md) |

## What actually runs / Что реально исполняется

| Artifact / Артефакт | Boundary / Граница |
|---|---|
| [Seven proposed demo tool contracts](../docs/agent-lifecycle/tool_contracts.json) | Proposed schemas only / Проектные схемы |
| [Historical executable subset](../docs/agent-lifecycle/executable_subset.json) · [31 recorded cases](../docs/agent-lifecycle/scenario_tests/acceptance_result.json) | Frozen local baseline, not an implementation of all seven tools / Исторический локальный baseline |
| [Active simulator v2](../docs/agent-lifecycle/scenario_simulator/simulate_v2.py) · [Guard overlay](../docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Regression tests](../docs/agent-lifecycle/scenario_tests/test_simulator_v2.py) | Local synthetic workflow and outcome/memory guards, no production effect / Учебный сценарий, без производственных действий |

From the repository root / Из корня репозитория:

```sh
python3 scripts/quickstart.py --lang en
python3 -B docs/agent-lifecycle/scenario_tests/test_simulator_v2.py
```

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт каталога

| Поле | Норма |
|---|---|
| Роль | `NAV` для implementation contracts |
| Authority | Индекс не переопределяет contracts; общий shape принадлежит Contract Standard, domain meaning — указанному semantic owner, state — Canonical State Ownership. |
| Полнота | 67 предметных contracts; каждый имеет direct passport и Verification references. |
| Зачем | Предотвращает orphan-contracts, hidden inheritance и локальное изобретение wire/state semantics. |

Каталог содержит technology-neutral logical schemas. Это не API implementation и не storage schema. Любая реализация обязана сохранить поля идентичности/версии, ownership, temporal semantics, authorization/purpose binding, provenance, state/failure semantics и audit references.

Все 67 предметных contracts наследуют обязательный [Contract Standard](contract-standard.md) и одновременно содержат прямой нормативный паспорт: status, semantic/state owner, thin-waist role, identity/version/time, provenance, authority/purpose, classification/privacy, typed uncertainty, lifecycle/failures, idempotency/retry, trace/audit, compatibility/recovery и verification.

## Общие правила

- Durable object имеет stable ID, immutable version reference, owner и lifecycle state.
- Canonical mutation выполняется только owner Command API с optimistic version check.
- Cross-owner propagation использует atomic local mutation plus outbox и idempotent inbox.
- EventEnvelope содержит event ID, aggregate version, causation/correlation, producer commit sequence и schema version.
- Source time не управляет authorization, TTL, lease, ordering или deduplication.
- Неизвестное значение хранит typed reason; missing не равно zero/false.
- Projection, generated artifact и ContextSnapshot содержат source version manifest и rebuild semantics.

## Domain и epistemic

Knowledge and modeled-world objects, distinct from observations, decisions and derived summaries. / Предметные объекты, знания, время, связь и неопределённость.

- [TemporalVersion](domain/temporal-version.md)
- [Source](domain/source.md)
- [DataClassification](domain/data-classification.md)
- [Provenance](domain/provenance.md)
- [Evidence](domain/evidence.md)
- [Observation](domain/observation.md)
- [Claim](domain/claim.md)
- [BeliefState](domain/belief-state.md)
- [Hypothesis](domain/hypothesis.md)
- [Prediction](domain/prediction.md)
- [Event](domain/event.md)
- [Outcome](domain/outcome.md)
- [Entity](domain/entity.md)
- [Relationship](domain/relationship.md)
- [EntityResolutionDecision](domain/entity-resolution-decision.md)
- [Measurements, units and typed uncertainty](domain/measurements.md)
- [WorldStateQuality](domain/world-state-quality.md)
- [ConnectorRun](domain/connector-run.md)

## Data и semantic

Data assets and ontology interfaces. / Активы данных и онтология.

- [Data assets, datasets and bindings](data/data-assets.md)
- [Ontology Engine contracts](semantic/ontology-engine.md)

## Query, runtime и execution

The boundaries for reads, sessions, decisions, proposed effects and local execution state. / Запросы, сессии, решения, выполнение и состояние.

- [Query and WorldReadFence](execution/query.md)
- [ProjectionState](execution/projection-state.md)
- [EventEnvelope](execution/event-envelope.md)
- [Trace](execution/trace.md)
- [ContextSnapshot](execution/context-snapshot.md)
- [ContextFidelityEvaluation](execution/context-fidelity-evaluation.md)
- [AgentVersion](execution/agent-version.md)
- [ModelProfile](execution/model-profile.md)
- [Session](execution/session.md)
- [DecisionRecord](execution/decision-record.md)
- [ExecutionMemory](execution/execution-memory.md)
- [Procedure](execution/procedure.md)
- [CapabilityCard](execution/capability-card.md)
- [Delegation](execution/delegation.md)
- [Human-AI DelegationDecision](execution/delegation-decision.md)
- [RemoteTask](execution/remote-task.md)
- [Tool](execution/tool.md)
- [ToolCall](execution/tool-call.md)
- [ResourceBudget](execution/resource-budget.md)
- [Workflow](execution/workflow.md)
- [Automation](execution/automation.md)
- [Action](execution/action.md)
- [WorldBranch and ScenarioState](execution/world-branch.md)
- [RobustDecisionRecord](execution/robust-decision-record.md)

## Control, security и deployment

Permission, scope, governance, resource and deployment contracts. / Полномочия, области доступа, ресурсы и размещение.

- [PolicyDecision](control/policy-decision.md)
- [IAM and security contracts](control/iam-security.md)
- [Data-use, export and deletion](control/data-use.md)
- [Resource](control/resource.md)
- [TrustZone](control/trust-zone.md)
- [Compute workload](control/compute-workload.md)
- [RuntimeAssurancePolicy](control/runtime-assurance-policy.md)
- [SchedulingDecision](control/scheduling-decision.md)
- [DeploymentManifest](control/deployment-manifest.md)
- [EmergencyControl](control/emergency-control.md)
- [Federation](control/federation.md)

## Assurance

Admissible evaluation, recovery, risk and memory-related obligations. / Оценка, риск, восстановление и допуск памяти.

- [Statistical semantics](assurance/statistical-semantics.md)
- [RiskGuarantee](assurance/risk-guarantee.md)
- [PolicyEvaluationRecord](assurance/policy-evaluation-record.md)
- [PrivacyLedger](assurance/privacy-ledger.md)
- [ProcessConformanceResult](assurance/process-conformance-result.md)
- [SafetyCase](assurance/safety-case.md)
- [CalibrationResult](assurance/calibration-result.md)
- [TrajectoryEvaluation](assurance/trajectory-evaluation.md)
- [Memory and learning](assurance/memory-learning.md)
- [Audit, recovery and incident](assurance/audit-recovery-incident.md)

## Platform и commercial

Proposed product and application surfaces. / Проектные платформенные и прикладные интерфейсы.

- [Developer, application and package contracts](platform/developer-application-package.md)
- [Commercial contracts](platform/commercial-contracts.md)

## Изменение контракта

Изменение schema считается breaking, если оно меняет interpretation, write owner, authorization/purpose surface, state transition, ordering, failure/retry semantics или historical readability. Такое изменение требует ADR или migration decision, compatibility declaration, semantic diff, updated event/state documentation, threat review, Verification Matrix case и rollback либо forward-recovery plan.

Каноническая связь каждого contract с owner и test ID: [Canonical State Ownership](../architecture/core/canonical-state-ownership.md). Формальные переходы: [State Machines](../architecture/execution/state-machines.md). Test obligations: [Verification Matrix](../architecture/assurance/verification-matrix.md).
