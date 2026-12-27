# Academic Justification Matrix

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Academic Justification Matrix» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical implementation-ready design coverage matrix (`A1`)**. Implementation evidence remains PENDING.

This matrix applies the architecture-wide contract in `../core/academic-foundations.md` to every logical component in `../core/component-catalog.md`. Document role and semantic ownership are governed separately by `../core/document-authority-model.md`; academic justification does not grant a second semantic owner.

Legend:
- `F` — formal/mathematical foundation;
- `S` — statistical/decision-theoretic foundation;
- `E` — empirical operational quantity requiring measurement;
- `N` — normative security/engineering standard;
- `R` — research-gated mechanism.

`ACADEMICALLY_SPECIFIED` means the architecture identifies the formal object, assumptions, theory, required property and verification method. It does not claim implementation proof or benchmark evidence.

| Component | Formal object / mathematical basis | Academic basis | Required property / quantitative obligation | Verification path | Design status |
|---|---|---|---|---|---|
| Resource Registry | versioned directed dependency graph; immutable identity relation | graph theory; database keys/version theory; serializable state mutation | stable identity; referential integrity; acyclic constraints where declared | DB constraints + property tests + model checks for lifecycle | ACADEMICALLY_SPECIFIED F |
| Source Registry | authorized source set + observation-model metadata | statistical observation models; access-control relation | source scope, coverage, latency/reliability assumptions explicit | schema/property tests + statistical validation of source models | ACADEMICALLY_SPECIFIED F/S |
| Connector Runtime | checkpointed transition system over acquisition state | state machines; fault-tolerant ingestion; happens-before | restart safety; no duplicate inferential support; bounded scope | crash/fault injection + idempotency/property tests | ACADEMICALLY_SPECIFIED F/E |
| Evidence Ledger | append/versioned temporal relation with provenance tokens | temporal DB theory; MVCC; provenance | historical immutability subject to governed retention; bitemporal reconstructability | temporal property tests + storage consistency checks | ACADEMICALLY_SPECIFIED F |
| Claim Resolver | typed interpretation operator from Evidence to Claims | Belnap/Dunn paraconsistent semantics; Bayesian/credal inference when probabilistic | no Evidence=Truth collapse; explicit inference assumptions/version | logic tests + statistical model validation | ACADEMICALLY_SPECIFIED F/S |
| Temporal-Epistemic Kernel | product of temporal state, four-valued logical support and probabilistic/credal state | temporal databases; four-valued logic; probability theory | future-knowledge non-leakage; BOTH/UNKNOWN preservation | property tests + formal model + historical replay | ACADEMICALLY_SPECIFIED F/S |
| Entity Resolver | posterior/decision over partitions of records | Bayesian entity resolution; decision theory; equivalence relations | reflexive/symmetric/transitive canonical identity; false merge/split loss explicit | synthetic truth sets + held-out linkage evaluation + partition invariants | ACADEMICALLY_SPECIFIED S/F |
| Ontology Registry | interpretation structure for concepts/relations; constraint theory | description logics; model theory | declared reasoning fragment; domain/range/cardinality consistency | reasoner consistency tests + complexity documentation | ACADEMICALLY_SPECIFIED F |
| Belief Projector | deterministic/versioned projection `B=F(X,t,policy)` | database view semantics; temporal query semantics | reproducible as-of belief; no hidden state owner | differential/replay tests + provenance checks | ACADEMICALLY_SPECIFIED F |
| Canonical State | transactional state space `X` with invariant set `I` | Hoare logic; transaction/serializability theory | every commit preserves invariants and declared isolation semantics | DB isolation tests + model/property checks | ACADEMICALLY_SPECIFIED F |
| Change Log / Outbox | causally ordered committed-event relation | Lamport happens-before; transactional commit theory | event corresponds to committed state; at-least-once transport cannot duplicate logical effect | crash/retry tests + causal trace validation | ACADEMICALLY_SPECIFIED F |
| Materializer | incremental view-maintenance operator | Gupta–Mumick–Subrahmanian IVM theory | incremental result observationally equivalent to recomputation under declared semantics | differential full-rebuild vs incremental tests | ACADEMICALLY_SPECIFIED F/E |
| Query Gateway | permission-constrained relational/graph query operator | relational algebra; access-control models; provenance | unauthorized attributes cannot influence returned view except authorized release | query/property tests + information-flow tests | ACADEMICALLY_SPECIFIED F/N |
| Active Intelligence Planner | Bayesian decision / value-of-information meta-decision | statistical decision theory; EVPI/EVSI | acquisition justified by NetVOI or explicitly labeled proxy | simulation/historical decision benchmarks + calibration | ACADEMICALLY_SPECIFIED S |
| Context Compiler | constrained evidence-selection problem under information/size budget | constrained optimization; knapsack/submodular coverage where assumptions fit; provenance-preserving summarization | preserve epistemic type/provenance; optimize declared utility under hard budget | ablation vs retrieval baselines + omission/contamination tests | ACADEMICALLY_SPECIFIED F/S/E |
| Adaptive Compute Governor | metareasoning decision over computations | Russell–Wefald metareasoning; anytime algorithms | optional compute only by positive VOC/proxy; hard gates untradeable | cost-quality curves + policy/property tests | ACADEMICALLY_SPECIFIED S/E |
| Model Gateway | stochastic transducer behind typed interface and policy boundary | probabilistic kernels; abstraction/refinement; fault isolation | provider substitution cannot own canonical state; nondeterminism explicit | contract tests + failover/fault injection | ACADEMICALLY_SPECIFIED F/E |
| Agent Runtime | governed stochastic execution process embedded in deterministic transition shell | stochastic processes/decision systems + labelled transition systems | model output cannot directly mutate state; bounded termination modes | trajectory/property tests + budget/failure simulation | ACADEMICALLY_SPECIFIED F/S |
| Execution Memory Manager | persistent execution DAG/tree + checkpoint relation | graph/state-machine theory; checkpoint/recovery | branch isolation; restart from valid cut; no failed-branch contamination | crash/restart + DAG invariants + replay | ACADEMICALLY_SPECIFIED F |
| Procedure Registry | versioned candidate policy/procedure repository with selection statistics | statistical learning/evaluation; sequential/multiple testing discipline | promotion separated from generation data; uncertainty/regression tracked | untouched holdout or sequential-valid evaluation | ACADEMICALLY_SPECIFIED S |
| Hierarchical Planner | HTN/task-DAG constrained planning system | Erol–Hendler–Nau HTN theory; constrained planning | child authority attenuates; additive budgets conserved; complexity assumptions explicit | plan validator + budget/property checks + planning benchmarks | ACADEMICALLY_SPECIFIED F/S |
| Tool Registry | typed capability relation and immutable/versioned schema | type systems; capability/access-matrix models | identity/schema version integrity; registry entry grants no authority by itself | schema/property tests | ACADEMICALLY_SPECIFIED F |
| Tool Mediator | reference-monitor-like enforcement transition | Saltzer–Schroeder; Lampson; reference monitor; least privilege | complete mediation for capability invocation; no prompt-granted rights | adversarial authorization tests + high-assurance formal policy model | ACADEMICALLY_SPECIFIED F/N |
| Capability Trust Gateway | attenuating delegation order over capability scopes | capability security; access matrices; trust management; partial orders | `A_child <= A_parent`; expiry/non-transitivity enforced | property/model tests + adversarial delegation chains | ACADEMICALLY_SPECIFIED F/N |
| Function Runtime | versioned deterministic/stochastic function `f_v:D->R` | denotational/axiomatic program semantics | reproducibility envelope explicit; function result not canonical mutation | unit/property tests + stochastic reproducibility audit | ACADEMICALLY_SPECIFIED F |
| Action Coordinator | guarded state transformer with Hoare contract | Hoare logic; guarded commands; transaction theory | `{Pre & Auth} A {Post & I}`; idempotent logical effect; reconciliation of uncertain external effects | model/property tests + crash/retry integration | ACADEMICALLY_SPECIFIED F |
| Workflow Runtime | durable transition system / workflow net | Petri nets; workflow-net theory; temporal logic | no silent dead state; sound completion/reachability properties for selected profile | Petri/TLA+ model checking + restart tests | ACADEMICALLY_SPECIFIED F |
| Policy PDP/PEP | protection-state decision relation + information-flow lattice | Lampson access matrix; Denning lattice; least privilege; NIST ZTA | complete mediation; monotone non-expansion; explicit declassification | policy model checking + adversarial tests | ACADEMICALLY_SPECIFIED F/N |
| Trace/Lineage | causal partial-order graph + provenance algebra | Lamport causality; provenance semirings | distinguish causal order from wall time; derivation paths reconstructable | trace invariant/property tests + provenance replay | ACADEMICALLY_SPECIFIED F |
| Outcome Ledger | immutable relation joining context/prediction/decision/action/outcome | decision theory; causal inference; temporal data | observed succession never mislabeled causal effect | linkage/replay tests + causal-status validation | ACADEMICALLY_SPECIFIED F/S |
| Trajectory Evaluation | functional over execution trajectories with hard constraints | sequential decision/process evaluation; formal safety predicates | unsafe/fabricated path fails regardless of final answer score | labeled adversarial trajectories + evaluator reliability studies | ACADEMICALLY_SPECIFIED F/S/E |
| Calibration Service | estimator over probabilistic forecasts/outcomes | proper scoring rules; calibration statistics | Brier/log/CRPS as proper scores; uncertainty/sample size reported | held-out/time-split evaluation + confidence intervals | ACADEMICALLY_SPECIFIED S |
| Evolution Governor | constrained statistical optimization over candidate versions | decision theory; safe policy improvement ideas; statistical selection/sequential testing | hard invariants dominate utility; independent/sequential-valid evidence; rollback | replay + adversarial benchmark + canary + statistical gate | ACADEMICALLY_SPECIFIED F/S/E |
| Foresight Governor | research-gated counterfactual/simulation operator | SCM/potential outcomes; robust decision theory | simulated state cannot become observed Evidence; causal claims require identification | calibration/backtesting + sensitivity analysis; production dependency forbidden until promoted | RESEARCH_GATED R/S |
| Operator Interface | human decision/observation node in governed state machine | human supervisory control; signal-detection/statistical decision analysis where measured | human review is attributable and fallible; separation of duties preserved | reviewer agreement/error/latency studies + workflow tests | ACADEMICALLY_SPECIFIED F/E |
| Federation Gateway | explicit cross-domain information-flow transition | Denning information-flow lattice; distributed systems; zero-trust/federated authorization | no implicit downgrade/cross-zone transfer; provenance preserved | information-flow tests + policy model + transfer replay | ACADEMICALLY_SPECIFIED F/N |
| Deployment Controller | versioned rollout state machine with statistical observation | temporal logic; state machines; sequential experimentation/canary methods | only validated transitions; rollback to known-good version; no unqualified canary inference | model/property tests + deployment fault injection + sequential-valid metrics | ACADEMICALLY_SPECIFIED F/S/E |
| Recovery/Incident Control | recovery operator over failed states into invariant-satisfying states | fault-tolerant systems; database recovery; reliability theory | restore is successful iff required invariants hold and uncertain effects reconcile | restore drills + fault injection + invariant checks + measured RPO/RTO | ACADEMICALLY_SPECIFIED F/E |

## Дополнительные canonical planes

| Component | Formal object / mathematical basis | Academic basis | Required property / quantitative obligation | Verification path | Design status |
|---|---|---|---|---|---|
| Data Catalog / Multimodal Plane | versioned typed asset/binding relation with virtual capability contract | data independence; schema evolution; stream semantics | local/virtual binding preserves identity; missing/schema drift explicit | DATA-01..DATA-02, SRC-01 | ACADEMICALLY_SPECIFIED F/E |
| Evidence Assurance | dependency DAG, coverage set and typed uncertainty family | provenance/dependence graphs; survey missingness; statistical estimation | derived copies do not inflate support; no inference outside coverage | MAT-01..MAT-04 | ACADEMICALLY_SPECIFIED F/S |
| Privacy/Data-use Control | purpose-bound authorization relation plus disclosure/deletion state | contextual integrity; access control; statistical disclosure control | entitlement never grants data use; mosaic/export/deletion coverage enforced | PRIV-01..PRIV-04 | ACADEMICALLY_SPECIFIED F/N/E |
| Ontology Engine | versioned typed transactional interpretation with CDC/history | model theory; transaction/isolation and incremental-view theory | one semantic interpretation per version; historical/query consistency | ONT-01..ONT-03, QRY-01 | ACADEMICALLY_SPECIFIED F |
| Compute Control Plane | admitted workload transition system plus placement/resource constraints | scheduling/admission control; capability security; fault tolerance | no execution without runtime capability, identity and atomic reservation | CMP-01, BUD-01, SUP-01 | ACADEMICALLY_SPECIFIED F/E |
| Resource Budget Ledger | conserved hierarchical reservation ledger | resource algebra; serializable accounting | committed plus reserved never exceeds ancestor ceiling | BUD-01 | ACADEMICALLY_SPECIFIED F |
| Automation Runtime | Trigger/Condition/proposed Effect transition system | event systems; temporal logic; control safety | authenticated dedup; bounded recursion; Effect passes Action protocol | AUTO-01 | ACADEMICALLY_SPECIFIED F |
| World Branch Registry | immutable commit DAG with reviewed semantic merge | version-control DAGs; optimistic concurrency; semantic diff | approval bound to exact head; merge preserves protected roots | BR-01..BR-02 | ACADEMICALLY_SPECIFIED F |
| Scenario Runtime | isolated alternative-state transition system | simulation methodology; causal/counterfactual separation | simulated effect cannot become production Action or Observation | SCN-01 | ACADEMICALLY_SPECIFIED F/S |
| Schema Compiler / SDK | deterministic artifact generation from canonical type system | compiler correctness; schema compatibility | generated clients preserve identity/time/policy semantics | APP-01, PKG-01 | ACADEMICALLY_SPECIFIED F/E |
| Application Runtime | scope-constrained view/query/action composition | capability/access-control models; HCI disclosure | no cross-scope access; uncertainty and effect state remain visible | APP-01, UX-01..UX-02 | ACADEMICALLY_SPECIFIED F/N/E |
| Package Registry | signed dependency graph plus semantic three-way migration | software supply-chain security; dependency resolution | no mutable tag/dependency confusion; overlay conflicts visible | PKG-01..PKG-02 | ACADEMICALLY_SPECIFIED F/N |
| Product/Metering/SLO | offering and usage relation separate from authority/knowledge | service measurement; accounting; SRE | entitlement cannot grant authority; claims require measured population/window | COM-01..COM-04 | ACADEMICALLY_SPECIFIED E/N |
| Independent Audit Ledger | append-only sequenced hash/witness relation | tamper-evident logs; cryptographic integrity | edit/delete/reorder/backdate detectable; action gate on sink loss | AUD-01..AUD-02 | ACADEMICALLY_SPECIFIED F/N/E |
| Memory Write Gate | taint/purpose/provenance constrained promotion relation | information-flow security; learning evaluation | hostile content cannot gain durable instructional authority | MEM-01..MEM-02, LEARN-01 | ACADEMICALLY_SPECIFIED F/S/N |
| Federation Transfer Gateway | bilateral sequenced package/receipt state | distributed systems; trust management; information flow | replay/loop/gap/revocation handled without authority import | FED-01..FED-02 | ACADEMICALLY_SPECIFIED F/N/E |

## Scientific specialization matrix

The 2025–2026 frontier audit identified scientific profiles that refine existing components rather than creating competing state owners.

| Profile | Parent semantic/component scope | Academic basis | Required obligation | Verification path | Status |
|---|---|---|---|---|---|
| `statistical-risk-control.md` | Calibration/Prediction/abstention | conformal prediction, conformal risk control, selective prediction, anytime-valid inference | guarantee scoped to declared population/assumptions; selected-population risk controlled; shift invalidates unsupported guarantee | finite-sample simulation, leakage/shift tests, selected-risk audit | ACADEMICALLY_SPECIFIED S/F |
| `causal-policy-evaluation.md` | Outcome Ledger, Procedure/Evolution evaluation | partial identification, sensitivity analysis, OPE, doubly-robust estimation | preserve `PARTIALLY_IDENTIFIED`; expose support/positivity; no unsupported counterfactual promotion | SCM truth tests, OPE coverage/bias, overlap/sensitivity stress tests | ACADEMICALLY_SPECIFIED S/F |
| `runtime-assurance.md` | State machines/Action enforcement | runtime verification, temporal logic, Simplex/runtime-assurance patterns | unsafe temporal prefix cannot commit protected transition; agent cannot disable monitor | trace/property tests, fallback/restart tests, adversarial bypass tests | ACADEMICALLY_SPECIFIED F/E |
| `process-conformance.md` | Workflow/Event/Trace assurance | process mining, object-centric logs, conformance checking | derived process projection does not become state owner; deviations qualified by data/model quality | synthetic conformance, corruption tests, projection equivalence | ACADEMICALLY_SPECIFIED F/E |
| `system-safety-case.md` | high-impact assurance | STAMP/STPA, GSN/assurance cases, continuous assurance | hazard→constraint→evidence traceability; assumptions/defeaters explicit; version changes invalidate dependents | traceability/mutation/change-impact review | ACADEMICALLY_SPECIFIED F/N/E |
| `context-decision-fidelity.md` | Context Compiler/compression | decision-sufficient representation, information theory, differential evaluation | compression preserves declared decision/policy/epistemic properties or falls back | full-vs-compressed differential tests, protected behavior regression | ACADEMICALLY_SPECIFIED F/S/E |
| `human-ai-delegation.md` | Operator/evaluation routing | learning-to-defer, human-AI teaming, signal detection/decision theory | evaluate team routes, reviewer heterogeneity/load and adversarial routing | centaur experiments, defer regret, reviewer/error/load studies | ACADEMICALLY_SPECIFIED S/E |
| `privacy-accounting.md` | data lifecycle/security where formal privacy applies | differential privacy, composition/accounting | privacy contract scoped by adjacency/mechanism/population; cumulative releases accounted | accountant tests + empirical privacy audits | OPTIONAL ACADEMICALLY_SPECIFIED F/S/N |
| `resource-scheduling.md` | Adaptive Compute/shared infrastructure | queueing theory, stochastic scheduling/admission control | shared overload handled without bypassing hard safety; model assumptions explicit | queue/load replay, tail-SLO, starvation/overload tests | OPTIONAL ACADEMICALLY_SPECIFIED S/E |
| `robust-decision-profile.md` | decision/planning under misspecification | DRO, robust optimization, minimax regret, coherent tail risk | ambiguity set construction justified; robust objective never replaces hard constraints | sensitivity/worst-case/regret benchmarking | OPTIONAL ACADEMICALLY_SPECIFIED S/F |

## Cross-component proof obligations

Component-level correctness is insufficient. The following composition properties are mandatory:

1. **Authority conservation**: every path through Agent -> Tool -> RemoteTask -> Action preserves or reduces effective authority.
2. **Budget conservation**: hierarchical decomposition cannot create hard resource budget.
3. **Epistemic preservation**: Evidence/Claim/Hypothesis/Prediction classes cannot be collapsed by Context Compiler, Agent Runtime or Federation.
4. **Temporal non-leakage**: historical queries cannot depend on future system knowledge through caches, projections or model memory.
5. **Provenance continuity**: every derived canonical belief/action rationale has a path to immutable/versioned inputs and transformation versions.
6. **No implicit causal promotion**: Outcome Ledger, Calibration Service, Procedure Registry and Evolution Governor cannot transform association into causal claim without identification or explicit partial-identification bounds.
7. **No optimization around safety**: VOC, EVSI, planner utility and evolution utility operate only inside mandatory authority/safety constraints.
8. **Projection non-sovereignty**: Materializer, Context Compiler, Process Conformance and Model Gateway cannot become alternative systems of record.
9. **Recovery closure**: after recovery, resumption is allowed only in a state satisfying required invariants and reconciled effect status.
10. **Research isolation**: Foresight or other research-gated components cannot become production dependencies by configuration accident.
11. **Semantic-owner uniqueness**: no integration path or new document may create a second normative owner for an existing material concept; cross-plane change must preserve or explicitly version the registered thin-waist contract.
12. **Statistical-guarantee scoping**: conformal/sequential/privacy/OPE guarantees do not survive outside their stated population, support and assumptions by default.
13. **Compression fidelity**: a context/memory compression path cannot silently alter a protected decision, policy, authority or epistemic property.
14. **Temporal runtime containment**: a protected sequence-level safety monitor cannot be bypassed by individually admissible local transitions.
15. **Assurance change propagation**: a changed dependency invalidates/reopens affected system-safety assurance claims unless equivalence/refinement evidence preserves them.

## Quantitative parameter rule

Architecture-wide academic justification does not imply universal numeric constants. Every numeric threshold belongs to one of:
- mathematically derived from explicit assumptions;
- externally normative by policy/standard;
- statistically estimated with uncertainty;
- empirically calibrated against an objective/loss;
- heuristic and therefore versioned/labeled/ablation-tested.

Unclassified magic numbers are prohibited.

## Implementation handoff requirement

Before implementation of a component begins, its engineering task must instantiate this matrix into a component-specific verification sheet containing:

`semantic_owner -> document_role -> thin_waist_inputs/outputs -> variables -> assumptions -> invariants -> algorithms -> complexity -> parameters -> estimators -> tests -> acceptance thresholds -> evidence artifacts`.

A component may be coded experimentally before this sheet is complete, but it may not be declared canonical/qualified until the sheet is complete and reviewed.
