# Канонические контракты PALPATINE

[Design](../ARCHITECTURE.md) · [Walkthrough](../docs/atlas-v2/walk.md) · [Executable subset](../docs/agent-lifecycle/executable_subset.json)

These contracts define the proposed PALPATINE system. To see which rules the simulator actually runs, compare [tool contracts](../docs/agent-lifecycle/tool_contracts.json) with [recorded cases](../docs/agent-lifecycle/scenario_tests/acceptance_result.json).

Контракты описывают авторскую модель PALPATINE. Чтобы понять, какие правила выполняются в симуляторе, сопоставьте [путь решения](../docs/atlas-v2/walk.ru.md) с [результатами прогонов](../docs/agent-lifecycle/scenario_tests/acceptance_result.json). Сведения о публичных интерфейсах Palantir собраны [отдельно](../docs/atlas-v2/relations.ru.md).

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

- [Data assets, datasets and bindings](data/data-assets.md)
- [Ontology Engine contracts](semantic/ontology-engine.md)

## Query, runtime и execution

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

- [Developer, application and package contracts](platform/developer-application-package.md)
- [Commercial contracts](platform/commercial-contracts.md)

## Изменение контракта

Изменение schema считается breaking, если оно меняет interpretation, write owner, authorization/purpose surface, state transition, ordering, failure/retry semantics или historical readability. Такое изменение требует ADR или migration decision, compatibility declaration, semantic diff, updated event/state documentation, threat review, Verification Matrix case и rollback либо forward-recovery plan.

Каноническая связь каждого contract с owner и test ID: [Canonical State Ownership](../architecture/core/canonical-state-ownership.md). Формальные переходы: [State Machines](../architecture/execution/state-machines.md). Test obligations: [Verification Matrix](../architecture/assurance/verification-matrix.md).
