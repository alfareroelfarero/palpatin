# Каталог компонентов

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Каталог компонентов» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **N1 canonical logical topology map**. Детальное durable-state владение: [Canonical State Ownership](canonical-state-ownership.md). Document semantics: [Document Authority Model](document-authority-model.md).

## Academic admission

Каждый canonical component обязан заполнить J(c): formal object, declared variables/assumptions, academic basis, invariants, quantitative obligations, algorithms/estimators and complexity envelope, failure states, verification method, acceptance evidence and references. Универсальный confidence, magic threshold, скрытая causal assumption, implicit authority expansion или второй semantic/state owner запрещены. Общие требования: [Academic Foundations](academic-foundations.md), [Formal System Model](formal-system-model.md), [Formal Mathematical Foundations](../data/formal-mathematical-foundations.md), [Contract Standard](../../specs/contract-standard.md) и [Academic Justification Matrix](../assurance/academic-justification-matrix.md).

| Plane | Компонент | Ответственность | Основные contracts | Initial placement |
|---|---|---|---|---|
| Control | Resource Registry | IDs, versions, dependencies, lifecycle | Resource/WorldCommit | primary control store |
| Control | Classification Registry | versioned information-flow labels and handling rules | DataClassification | policy/control store |
| Control | Configuration Registry / Secret Broker | immutable effective config and short-lived secret leases | ConfigurationVersion/SecretLease | separate config and privileged secret domains |
| Control | IAM/PDP/PEP | principals, grants, obligations, revocation | IAM contracts, PolicyDecision | separate identity/policy runtime |
| Control | Data Catalog | logical/physical data registration | DataAsset/Dataset/Binding | primary store |
| Data | Connector/Ingestion Gateway | acquisition, checkpoints, quarantine | ConnectorRun/IngestionEnvelope | isolated worker |
| Data | Evidence/Observation Ledgers | source artifacts and attributed observations | Evidence/Observation/Provenance | primary/blob |
| Assurance | Evidence Assurance | dependency, coverage, quality, typed uncertainty | EvidenceDependency/Coverage | worker + store |
| Assurance | Metric Registry | units, metric meaning, precision and versioned measurement schemas | MetricDefinition/MeasurementSchema | control store |
| Assurance | Privacy/Data-use Control | purpose binding, minimization, export and deletion coverage | DataUseDecision/ExportManifest/DeletionEvidence | policy + data lifecycle |
| Epistemic | Claim/Hypothesis/Prediction Ledger | competing assertions and uncertainty | Claim/Hypothesis/Prediction | primary store |
| Semantic | Identity Mastering | candidate/cluster/merge/split | ER contracts | isolated worker + store |
| Semantic | Ontology Registry | types/properties/relationships/interfaces/schema | SchemaChange | primary store |
| Semantic | Ontology Engine/State | query/mutation/transaction/history/CDC | Ontology contracts | primary store/runtime |
| Data | Materialization Manager | search/graph/state/vector views | ProjectionBuildManifest | workers/indexes |
| Query | Query Gateway | policy-aware coherent read | Query/WorldReadFence | runtime |
| Execution | Owner Outbox/Inbox Fabric | causal event publication, delivery dedup and consumer checkpoints | EventEnvelope/InboxReceipt | owner stores + worker/queue |
| Intelligence | Active Intelligence Planner | decision-relevant acquisition | DecisionProblem/AcquisitionDecision | runtime |
| Intelligence | Context Compiler | typed minimized taint-preserving context | ContextSnapshot/ContentEnvelope | runtime |
| Control | ResourceBudget Ledger | atomic hierarchical reservations | ResourceBudget/Reservation | control store |
| Intelligence | Agent/Model Registry | immutable AgentVersion and ModelProfile publication/revocation | AgentVersion/ModelProfile | control store |
| Intelligence | Model Gateway | replaceable providers, DLP, degraded mode | ModelProfile/ModelRun | provider-isolated runtime |
| Intelligence | Agent Runtime | sessions/plans/tasks/reasoning lifecycle | AgentVersion/Session | runtime |
| Intelligence | Decision Ledger | immutable decision, abstention, delegation and robust-decision records | DecisionRecord/DelegationDecision/RobustDecisionRecord | primary store |
| Memory | Execution Memory Manager | checkpoints/active/failed branches | ExecutionMemory | store/runtime |
| Memory | Memory Write Gate | durable memory decisions, TTL/revoke | MemoryItem/WriteDecision | policy runtime |
| Memory | Procedure Registry | evaluated reusable procedures | Procedure/PromotionBundle | store/evaluation |
| Capability | Capability Registry | digest-pinned tool/capability identity, schema and attestation | ToolManifest/CapabilityCard | registry |
| Capability | Tool Mediator | authorized isolated invocation and typed result/artifact boundary | ToolCall/ToolResult | isolated workers |
| Compute | Compute Control Plane | admission/placement/jobs/artifacts | Compute contracts | control + workers |
| Compute | Artifact Registry | immutable verified compute/release artifact manifests | ComputeArtifact/ArtifactManifest | registry + blob references |
| Capability | Trust/Delegation Gateway | attest/narrow remote capabilities | Delegation/RemoteTask | optional runtime |
| Execution | Action Coordinator | intent/auth/effect/reconciliation | Action family | separate privileged runtime |
| Execution | Workflow Runtime | durable orchestration | Workflow | store + worker |
| Execution | Automation Registry | versioned definitions, approval and activation | AutomationDefinition | primary store |
| Execution | Automation Runtime | authenticated triggers, runs, leases and bounded fan-out | AutomationRun | store + scheduler |
| Branching | World Branch Registry | definitions/change sets/merge/rollback | WorldBranch/MergeProposal | control store |
| Scenario | Scenario Runtime | isolated alternative state | ScenarioState | isolated store/runtime |
| Platform | Schema Registry | canonical type-system and schema-version ownership | CanonicalTypeSystem/SchemaVersion | control store |
| Platform | Schema Compiler/SDK | deterministic generated clients/tools/fixtures from registered schemas | GeneratedArtifact | build pipeline |
| Platform | Application Registry/Runtime | versioned definitions plus views/queries/actions/agents/UI scopes | ApplicationDefinition | registry + API/UI runtime |
| Platform | Package Registry | solution/package/install/overlay/migration | Package contracts | registry/build |
| Product | Product Catalog | offering versions and release channels | OfferingDefinition | control store |
| Product | Entitlement Service | purchased feature surface without authority expansion | FeatureEntitlement | control store |
| Product | Metering Ledger | append/reconcile usage independent of truth and IAM | MeteringRecord | accounting store |
| Product | Service Management Registry | versioned SLO and support responsibility | SLOProfile/SupportBoundary | operations store |
| Product | Product Release Governance | evidence-gated commercial release decision | CommercialReleaseGate | independent product governance |
| Deployment | Deployment Controller | workload/upgrade/rollback/attestation | Workload/Deployment | operations plane |
| Deployment | Runtime Inventory | verified workload identity, placement, attestation and health leases | RuntimeReport/Attestation | operations store |
| Assurance | Trace/Lineage | operational reconstruction/provenance | Trace/Provenance | telemetry/store |
| Assurance | Independent Audit Ledger | tamper-evident consequential history | AuditRecord/Checkpoint | separate identity/domain |
| Assurance | Outcome Ledger | eligible observed consequences linked to prediction/decision/action | OutcomeObservation | primary store |
| Assurance | Causal Assessment Registry | identification, partial identification and OPE assessments | CausalAssessment/PolicyEvaluationRecord | offline/background |
| Assurance | Evaluation Service | sealed datasets/runs/results and context fidelity evidence | Evaluation/ContextFidelityEvaluation | offline/background |
| Assurance | Calibration Service | versioned calibration protocols/results | CalibrationResult | offline/background |
| Assurance | Statistical/Process/Safety Registries | scoped guarantees, conformance results and assurance cases | RiskGuarantee/ProcessConformanceResult/SafetyCase | assurance stores |
| Control | Evolution Governor | candidate/replay/canary/rollback | PromotionDecision | independent control |
| Federation | Transfer Gateway | bilateral data exchange, no authority import | TransferPackage/Receipt | high-assurance profile |
| Recovery | Recovery/Emergency Control | backup/restore/incidents/operating modes | BackupSet/RestoreRun/Incident | independent operations |

## Compaction

Co-location is allowed only where threat model permits. Action-capable compact profile физически отделяет hostile workers, Action/PDP, Secret Broker и Audit writer identities. Scale-out не изменяет contracts, IDs, event causality, policy, epistemics или ownership.
