# Contract-to-Implementation Stage Map

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `I1+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Contract-to-Implementation Stage Map» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **I1 + A1 canonical implementation mapping**, версия 2026-08-26.

Карта связывает [Build Order](build-order.md) с technology-neutral contracts. Каждый task объявляет semantic owner → state owner → input/output contracts → lifecycle/events → threat → verification IDs → exit evidence. Все specs наследуют [Contract Standard](../../specs/contract-standard.md).

| Stage | Primary contracts | Обязательные exit properties |
|---|---|---|
| 0 Contract foundation | contract-standard; EventEnvelope; Trace | owner/version/failure/test metadata; generated compatibility checks |
| 1 Control/IAM/Audit/Budget | Resource; PolicyDecision; IAM; DataUse; Emergency; Audit/Recovery; ResourceBudget | deny-by-default, atomic mutation/outbox/budget, independent audit |
| 2 Data/hostile ingestion | DataAsset/Dataset/Binding; Source; ConnectorRun; Evidence; Observation; Provenance; Classification | isolated parsing, immutable evidence, no source-authority inheritance |
| 3 Temporal-Epistemic/math | TemporalVersion; Claim; BeliefState; Hypothesis; Prediction; Measurements; StatisticalSemantics | bitemporal replay, typed uncertainty/coverage/dependence/units |
| 4 Entity/Ontology/Query | Entity/Relationship/Resolution; Domain Event; Ontology Engine; ProjectionState; Query | partition/merge reversibility, transaction/history/CDC, coherent read fence |
| 5 Developer/Application | CanonicalTypeSystem; ApplicationDefinition; SolutionPackage; Commercial contracts | generated round trips, scope isolation, install/upgrade/export compatibility |
| 6 Context/Model/Agent | ContextSnapshot; ContextFidelity; ModelProfile; AgentVersion; Session; DecisionRecord | provider replaceability, taint/egress, decision/policy fidelity, no-model path |
| 7 Workflow/Automation | Workflow; Automation; EventEnvelope; Trace | durable wait/restart/dedup, bounded triggers, effects remain proposals |
| 8 Compute/Tools/Actions | ComputeWorkload; Tool; ToolCall; Action; RuntimeAssurance; SchedulingDecision | digest/sandbox, atomic reservation, intent/effect/reconciliation, sequence shield |
| 9 Memory/Outcome/Evaluation | ExecutionMemory; MemoryLearning; Procedure; Outcome; Calibration; Trajectory; RiskGuarantee; PolicyEvaluation | branch isolation, evaluation firewall, proper validity/causal/selection semantics |
| 10 Branch/Package/Commercial | WorldBranch/Scenario; platform/package; DeploymentManifest; commercial contracts | exact-head review, simulated isolation, repeatable release/rollback/metering/SLO |
| 11 Federation/High-Assurance | Federation; TrustZone; SafetyCase; PrivacyLedger; Audit/Recovery | replay/resync, overlay monotonicity, evidence-linked safety and restore drills |
| 12 Research-gated foresight | Hypothesis; Prediction; RobustDecisionRecord; ScenarioState | simulation never observed; measurable value and calibrated abstention before dependency |

## Stage 0 — Contract foundation

Primary: [Contract Standard](../../specs/contract-standard.md), [EventEnvelope](../../specs/execution/event-envelope.md), [Trace](../../specs/execution/trace.md), [Resource](../../specs/control/resource.md). Every generated artifact carries canonical type-system and generator digests. Exit: DOC-01, CON-01, OWN-01 and EVT-01 have executable harness designs.

## Stage 1 — Control, IAM, privacy, audit and budget

Primary: [PolicyDecision](../../specs/control/policy-decision.md), [IAM](../../specs/control/iam-security.md), [Data Use](../../specs/control/data-use.md), [Emergency](../../specs/control/emergency-control.md), [Audit/Recovery/Incident](../../specs/assurance/audit-recovery-incident.md), [ResourceBudget](../../specs/execution/resource-budget.md). Exit: exact operation/payload/purpose/versions are bound; budget reservation and owner mutation are serializable; denial and consequential audit are independently reconstructable.

## Stage 2 — Data and hostile ingestion

Primary: [Data Assets](../../specs/data/data-assets.md), Source, ConnectorRun, [Evidence](../../specs/domain/evidence.md), [Observation](../../specs/domain/observation.md), Provenance and DataClassification. Exit: parser/connector cannot write canonical state or access ambient secrets/network; virtual/local binding preserves logical identity; artifact replay and schema drift are typed.

## Stage 3 — Temporal-Epistemic and mathematics

Primary: [TemporalVersion](../../specs/domain/temporal-version.md), Claim, BeliefState, Hypothesis, Prediction, [Measurements](../../specs/domain/measurements.md), [Statistical Semantics](../../specs/assurance/statistical-semantics.md). Exit: as-known-at replay has no future leakage; dependency/coverage/UNKNOWN/unit and adaptive-selection semantics are testable.

## Stage 4 — Entity, Ontology Engine and Query

Primary: EntityResolutionDecision, Entity, Relationship, Domain Event, [Ontology Engine](../../specs/semantic/ontology-engine.md), ProjectionState and Query. Exit: non-transitive pair scores cannot collapse cluster; historical decisions retain resolution snapshot; projection rebuild equals canonical fence; unauthorized fields never reach result/context.

## Stage 5 — Developer/Application/Product

Primary: [Developer/Application/Package](../../specs/platform/developer-application-package.md), [Commercial Contracts](../../specs/platform/commercial-contracts.md), DeploymentManifest. First product surface is read-only PALPATINE Insight. Exit: generated clients preserve IDs/time/policy; package install has signature/semantic diff/rollback; entitlement never grants authority.

## Stage 6 — Context, Model and Agent

Primary: ContextSnapshot, [ContextFidelityEvaluation](../../specs/execution/context-fidelity-evaluation.md), ModelProfile, AgentVersion, Session, DecisionRecord. Optional: [RobustDecisionRecord](../../specs/execution/robust-decision-record.md). Exit: model/provider swap requires no canonical-state migration; hostile content remains tainted DATA_ONLY; compressed context preserves protected decisions/policy or falls back.

## Stage 7 — Workflow and Automation

Primary: Workflow, [Automation](../../specs/execution/automation.md), EventEnvelope and Trace. Applicable: [ProcessConformanceResult](../../specs/assurance/process-conformance-result.md). Exit: crash/duplicate/out-of-order signal yields one logical transition; trigger storms and self-loops are bounded; any effect enters Action as proposal.

## Stage 8 — Compute, Tools and governed Actions

Primary: [Compute Workload](../../specs/control/compute-workload.md), Tool, ToolCall, Action. Profiles: [RuntimeAssurancePolicy](../../specs/control/runtime-assurance-policy.md), [SchedulingDecision](../../specs/control/scheduling-decision.md). Exit: digest-pinned sandbox blocks SSRF/RCE/secret escape; crash at every Action boundary creates no untracked/duplicate effect; EFFECT_UNKNOWN reconciles rather than retries blindly.

## Stage 9 — Memory, outcomes and evaluation

Primary: ExecutionMemory, [Memory Learning](../../specs/assurance/memory-learning.md), Procedure, Outcome, CalibrationResult, TrajectoryEvaluation. Profiles: [RiskGuarantee](../../specs/assurance/risk-guarantee.md), [PolicyEvaluationRecord](../../specs/assurance/policy-evaluation-record.md), [DelegationDecision](../../specs/execution/delegation-decision.md). Exit: hostile/failed data cannot enter durable memory/procedure; held-out/evaluator independence enforced; causal/partial-ID/OPE and selected-risk validity explicit.

## Stage 10 — Branches, packages and commercial operations

Primary: [WorldBranch/Scenario](../../specs/execution/world-branch.md), package/application/commercial contracts and DeploymentManifest. Exit: approval bound to exact diff/head; Scenario uses no production credential/effect; installation/upgrade/rollback/export/metering and SLO telemetry are repeatable.

## Stage 11 — Federation and high assurance

Primary: [Federation](../../specs/control/federation.md), TrustZone, [SafetyCase](../../specs/assurance/safety-case.md), [PrivacyLedger](../../specs/assurance/privacy-ledger.md), audit/recovery contracts. Exit: bilateral replay/gap/revocation/resync tests, independent audit/restore, overlay monotonicity and deployment-specific qualification evidence.

## Stage 12 — Research-gated foresight

Uses Hypothesis, Prediction, ScenarioState and optional RobustDecisionRecord. Simulator/model output remains derived and cannot satisfy Evidence, Observation, Outcome or ActionReceipt. Production dependency requires measured incremental value, sensitivity analysis, reliable abstention and explicit promotion.

## Rule

Если cross-plane value не выражается contracts, team сначала классифицирует его как local implementation detail, safe extension, profile artifact или новый thin-waist semantic. Только последнее изменяет architecture boundary и требует owner/ADR/spec/migration/verification update до зависимости кода.
