# PALPATINE: Evidence-Weighted Temporal Architectural Reconstruction of Publicly Documented Software Systems

**Unpublished research manuscript, version 1.15 — no external peer review or submission asserted.**  
**Revision:** Stage 14 candidate, 29 December 2026. Prepared with AI-assisted drafting, analysis and verification. **Author attribution for approval:** public repository maintainer `alfareroelfarero`; ownership and publication metadata must be checked before release.  
**Historical hypothesis cutoff:** 23 August 2026. **Documentary observation dates:** 27 December 2026, with selected separate checks on 29 December 2026. **Editorial baseline:** local PALPATINE 1.14 snapshot; public main revision consulted during the programme: `417b90586fbae7a7ae41c461e974e2668f7adbdf`. Repository: https://github.com/alfareroelfarero/palpatin.

## Abstract

Public documentation of complex software usually specifies visible capabilities and interfaces rather than the implementation responsible for them. Reconstructing the latter is an inverse problem: multiple mechanisms may explain the same documented observation. PALPATINE investigates externally visible contracts of Foundry, AIP and Apollo as a civilian software case, and separately develops an independent research reference architecture. We specify Evidence-Weighted Temporal Architectural Reconstruction (EWTAR), a review procedure that records the assertion target, observation provenance, temporal scope, alternatives and discriminators before deciding whether a claim is warranted. The preserved register contains 129 public source pointers, 112 observations (five reviewed and 107 proposed), 24 registered claims (22 hypotheses and two unknown-status claims), and 12 separate canonical open questions. A typed provenance projection has 519 nodes and 526 edges; none is a reviewed relation proving a hidden vendor mechanism. In an exploratory, packet-constrained, non-blind comparison of two reading procedures on one pinned Marquez control, both arms correctly classified 14 of 20 known-key items and abstained on six; both issued 14 warranted assertions and seven warranted UNKNOWN decisions over all 21 items. No improvement was measured. Four separate synthetic units illustrate identifiability limits without being merged into that result. An independently authored positive-unary-rule graph model yields a conditional characterization of stale cyclic support after seed retraction; 196,608 finite oracle comparisons agree with cold recomputation, while a deliberately weakened warm procedure yields 17,668 unsupported results among 131,072 retractions. The result is a reproducible research record and bounded engineering specification, not a reconstruction of proprietary source code, a deployed platform, method-superiority evidence, or proof of scientific novelty.

**Keywords:** software architecture; provenance; abduction; temporal scope; identifiability; abstention; reproducibility; reference architecture.

## 1. Research questions and scope

The central question is not whether a plausible architecture can be drawn, but which parts of such a drawing are justified, which are merely compatible with observations, and what would change that assessment. The investigation separates three questions:

- **Q1 (evidentiary):** What specific contracts or facts about public artifacts can be established under lawful public access, and which architectural inferences remain undetermined?
- **Q2 (methodological):** How can evidence admission, source dependence, time, alternative explanations and revisability be made explicit and machine-checkable? Does the proposed workflow improve classification or warrant decisions in the limited control available?
- **Q3 (engineering):** Which separately authored mechanisms can be specified, reasoned about and exercised on a bounded synthetic operational case without implying that the vendor uses those mechanisms?

A public interface statement may identify input, output or contractual behavior but ordinarily does not identify service placement, storage structure, concurrency semantics, hidden algorithm, deployment interval or actual call sequence. The scope is a civilian static/public-artifact investigation; there was no private implementation access, external production experimentation, active probing or operational application. Previously withheld research archives are not republished. The corpus is selective, not a proof of archival or vendor completeness. The 23 August 2026 cutoff belongs to the original hypothesis context; later reviews add distinct observations, not evidence that the later behavior occurred at the earlier date.

Locators: [RELEASE.md](../../RELEASE.md); [evidence/README.md](../../evidence/README.md); [methodology/EWTAR_SPEC.md](../../methodology/EWTAR_SPEC.md) §§1–3; [reconstruction/provenance/timeline.md](../../reconstruction/provenance/timeline.md), especially “Time layers”; [reconstruction/CLAIMS.json](../../reconstruction/CLAIMS.json); [reconstruction/UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

## 2. Related work and methodological position

EWTAR is a proposed integration and operational specification, not a claim that its ingredients are new.

| Established area | Conceptual overlap | EWTAR scope and distinction |
|---|---|---|
| Software reverse engineering and architectural reconstruction [@ChikofskyCross1990; @KazmanOBrienVerhoef2003] | Inferring abstractions and architectural relationships from observable artifacts | While architecture-reconstruction approaches can use system-extracted information to recover as-built views, EWTAR here restricts inference to admissible public observations and retains explicit unknowns when implementation artifacts are unavailable. |
| Evidence-based architecture evaluation [@KazmanKleinClements2000] | Decisions supported by documented evidence, quality attributes and assumptions | Where ATAM evaluates architectural quality tradeoffs, EWTAR instead focuses on warrant and traceability of assertions about publicly visible contracts. A documented quality claim does not prove deployment performance. |
| Abductive reasoning [@Harman1965] | Comparing explanations of observations rather than deducing a unique mechanism from compatibility | Freezes scope, competitors, predictions and disconfirmation criteria; keeps viable alternatives, including undecidability under the available evidence. |
| Digital forensics and provenance [@KentEtAl2006; @MoreauMissier2013] | Preservation of artifacts and traceability of observations; separation of acquisition and interpretation | Uses typed source and observation records, digests and audit histories; does not claim forensic custody, forensic certification, or access to nonpublic artifacts. |
| Temporal databases and data lineage | Distinguishing valid and system/review time; documenting derivation dependencies | Treats a publication, revision, retrieval and deployment applicability as distinct times; roots of correlated derivative sources are not independent confirmations. |
| Formal specification and verification | Explicit assumptions, state transitions, invariants and counterexamples | Applies bounded independent models to an authored reference design; model results are not external system observations. |

The distinctions above are functional comparisons, not a systematic literature survey or novelty assessment. The comparison sources establish established areas of practice, not precedence over all related methods. Additional mathematical background references are retained in the source documents; they were not individually rechecked as bibliography entries in this targeted review. No formal reduction or priority claim is made. Bibliographic metadata and precise primary-source citations are maintained in the accompanying bibliography; source lineage for the authored architecture is separately recorded in [architecture/core/academic-foundations.md](../../architecture/core/academic-foundations.md) §24 and [research/FOUNDATIONS.md](../../research/FOUNDATIONS.md).

## 3. EWTAR: an evidence-aware reconstruction procedure

### 3.1 Record axes

For proposition C, let a context K specify product, version, actor or boundary, interval, assertion target, modality and quantifier. Keep the proposition as an immutable versioned record rather than replacing it when the question changes. A source S identifies an artifact, its access and retrieval status, and a dependency root. An observation O is an exact scoped statement derived from S and has a distinct admission/review state.

Five epistemic kinds are used:

1. FACT — a narrow assertion directly established by an admitted, scoped primary artifact;
2. INDIRECT_TRACE — an observed artifact related only indirectly to a candidate mechanism;
3. RECONSTRUCTION — an explanatory synthesis with explicit assumptions, alternatives, a discriminating prediction and unresolved scope;
4. HYPOTHESIS — a candidate proposition with a scope-matched falsifier, not evidence of itself;
5. UNKNOWN — an identified information gap, not an assertion that the mechanism is absent.

Origin (including OWN_DESIGN, MODEL_RESULT and ILLUSTRATIVE) is independent of kind. Review status of an observation, access status of a source, and verification state of a proposition are independent axes. A patent can establish what was disclosed, not that it was implemented; a local experiment can establish its result under its inputs and assumptions, not external operation. Digests identify content, not truth.

The review states are UNKNOWN, HYPOTHESIS, INFERRED, CORROBORATED, CONFIRMED, CONTESTED and REFUTED. These are not an ordinal probability scale. Promotions require appropriate witnesses: direct entailment for a bounded CONFIRMED proposition; explicitly reviewed independence and compatible support for CORROBORATED. Material unresolved conflict takes precedence over confirmation. Withdrawal, revised scope or failed assumptions triggers reconsideration. The record of a previous review is preserved rather than rewritten.

### 3.2 Source admission and time

An eligible supporting observation requires lawful primary-content access, an exact locator, review admission, a traceable origin, and scope/time compatibility. Excerpt-only, restricted or unreviewed content may be leads but cannot support promotion. Shared originating observations, document copies and patent-family repeats do not automatically add independent witnesses. Different organizations or documents do not by themselves establish independence.

Distinguish artifact publication, immutable revision, retrieval, valid applicability and review times. Missing applicability bounds remain unknown. A document read on 27 December is evidence of what it stated then; an archived dated artifact can establish a narrower earlier disclosure, not that a mechanism ran at the historical cutoff. A dated patent demonstrates publication of a design. A reported rollout describes reported availability within its scope, not the precise deployment date of all internal components.

### 3.3 Abductive search and decision rule

Freeze the question and K. Register a baseline H0 (no uniquely required additional mechanism), competitors H1…Hn, assumptions, discriminating predictions and falsifiers before searching. Log lawful query scope, exclusions, source status and positive, negative, contradictory and inconclusive results. Evaluate a necessary prediction only if its prerequisites and scope are satisfied. If no eligible observation contradicts a necessary prediction, retain that hypothesis as an admissible possibility, not as confirmed:

```text
H_adm(K,t) = { h in H : no eligible e contradicts a necessary
                         prediction of h under A_h in K at t }
```

Where assumptions are not established or the relevant observation would not necessarily have been visible, a failed search is inconclusive. Alternatives can overlap; H0 does not assert a mechanism is absent. Rank descriptively by predictive discrimination, explanation coverage, provenance, scope agreement and assumptions. Do not equate root counts or this qualitative partial order with calibrated probabilities. Stop at a declared budget, scope boundary or predefined criterion; reopen on changed material evidence or scope.

### 3.4 Formal representations and limitations

Typed relations distinguish support and contradiction from context, derivation, assumptions, alternatives and supersession. A context-only relation cannot become a proof edge. Grounded positive-rule inference must be recomputed after eligible support is withdrawn; cycles alone cannot ground conclusions. The schema and validator in the repository check representations and selected transition guards; they do not prove truth, legal access, human reviewer independence, semantic entailment or deployment. The conditional graph model in §7 isolates only one rule profile.

Locators: [methodology/EWTAR_SPEC.md](../../methodology/EWTAR_SPEC.md) §§1–8; [methodology/source_admission.md](../../methodology/source_admission.md); [methodology/epistemic_schema.json](../../methodology/epistemic_schema.json); [methodology/claim_transition_rules.json](../../methodology/claim_transition_rules.json). These are proposed method specifications, not vendor evidence.

## 4. Public-contract corpus and identifiability

### 4.1 Admission and source dependence

Of 126 original pointers, 109 were relevant full primary/public connector reads, nine relevant indexed excerpts, four non-relevant in inspected scope, and four restricted or not lawfully admissible. Eleven original pointers were inspected only as indexed excerpts overall (including two contextual). Three additional primary-source pointers bring the register to 129. The observation register has five reviewed and 107 proposed records; a proposed record does not confirm the linked candidate mechanism. Sixteen patent publications represent 14 displayed families.

The conservative origin grouping assigns 120 of 129 registered sources to one vendor root, with all 24 claim source sets dependent on that root. This is a dependency classification, not a probability sample. Thirty-five artifacts have publication/revision pins (19 Git records; 16 patent publications); verified deployment validity intervals exist for none of the 129 source records. The graph contains 519 typed nodes and 526 directed edges, 36 explicit missing-assumption markers, and 16 graph-isolated source leads. No reviewed support edge establishing a hidden vendor mechanism exists. The original 24 claim statuses (22 HYPOTHESIS, two UNKNOWN) remain unchanged, and 12 separate canonical questions remain open. Five reviewed observation statements share the vendor publisher.

Locators: [evidence/README.md](../../evidence/README.md) “Audit coverage”; [evidence/AUDIT-2026-12-27.md](../../evidence/AUDIT-2026-12-27.md); [evidence/source-index.json](../../evidence/source-index.json); [evidence/observations.json](../../evidence/observations.json); [reconstruction/provenance/README.md](../../reconstruction/provenance/README.md) and `evidence_graph.json`; [reconstruction/provenance/version_timeline.json](../../reconstruction/provenance/version_timeline.json); [reconstruction/falsification/README.md](../../reconstruction/falsification/README.md).

### 4.2 Five bounded reviewed observations

| Reviewed observation / source | Publicly documented scope | What does not follow |
|---|---|---|
| O-001 / S-061 | Ontology description connects data, logic, actions and security; distinguishes language, engine and tooling. | Private component topology, universal transaction guarantees. |
| O-002 / S-103 | Object Data Funnel coordinates indexing pipelines; direct data sources are an option for low-latency writes. | Exact index replacement, internal storage engine or crash recovery. |
| O-003 / S-054 | Pro-code agents can be published as functions, use Ontology binding, configured tools and scoped authentication. | General private model-routing, memory or context-building algorithms. |
| O-004 / S-052 | Apollo's documented hub/spoke control uses observed state, releases and constraints to derive plans. | A single desired global version, exact private rollback or atomicity. |
| O-005 / S-113 | Ontology peering documentation describes cross-enrollment object/link synchronization and mapping. | Complete conflict-resolution, offline-store or convergence algorithms; global ACID. |

Sources, section names and limits: [docs/EVIDENCE_MAP.md](../../docs/EVIDENCE_MAP.md) anchors O-001–O-005; [evidence/README.md](../../evidence/README.md). These five records state what public artifacts describe; published descriptions are not independently observed deployed mechanisms.

### 4.3 Logical decomposition and competing explanations

The system decomposition describes 28 logical capability cards, six conceptual groups, 36 typed interface entries and 13 opaque boundaries. Twelve boundaries derive from the canonical unknowns; the additional X13 gap concerns audit-coverage knowledge. The 36 interfaces are 18 documentary descriptions, 12 bounded reconstructions, five illustrations and one unknown bridge (I22); 27 of 28 cards are proposed descriptions, and V19 is document-description-only. The map is an analytical organization of contract descriptions, bounded reconstructions and illustrations, not a count of physical services or a verified call graph. Stage 14 independently checked 175/175 observation–source–provenance joins (72 distinct observation and source IDs, 146 proposed and 29 reviewed appearances; all one vendor root), and 100/100 claim references retained canonical status and CONTEXT_ONLY association. All 87 architecture records retained unknown physical/vendor implementation and unspecified deployment validity/version. These are structural checks, not measured architecture-recovery accuracy. Ownership and deployment intervals remain unknown. Business action and software-delivery loops have different meanings; their co-occurrence does not imply a cross-system transaction.

For C-009, public indexing and replacement information (S-103/O-002 [@S103] and S-101/O-087 [@S101]) is compatible with independently versioned representations. Candidate alternatives include an atomic publication boundary (C-009-A) and phased or reader-dependent publication (C-009-B). They can overlap across distinct profiles. The coexistence of live/replacement structures does not discriminate visibility guarantees. A scope-specific failure and reader-version contract would help distinguish them. Original C-009 remains HYPOTHESIS, H0 is INSUFFICIENT and the relevant underlying question remains open. For C-011, S-036 [@S036] discloses a sample-based candidate design, which does not establish a deployed optimizer. For C-016, current session/context described in S-129 / O-112 [@S129] does not determine general long-term memory or prove historical behavior. C-016 remains UNKNOWN. Public typed-RPC libraries S-127/S-128 [@S127; @S128] can establish their documented artifact semantics, not production adoption (C-014).

Fresh scoped documentary rereads (29 December 2026) include S-101/O-087 [@S101]: preparation may proceed without stopping live serving (N06-01); S-052/O-004 [@S052]: plans may satisfy multiple admissible targets rather than one mandatory version (N06-02); and S-113/O-005 [@S113]: source-data peering is described as one-way, action-data peering can be bidirectional/eventually consistent and retried to acknowledgement (N06-03). These constrain stronger claims only: no atomic cutover, proprietary scheduler, universal global consistency or private conflict-resolution algorithm follows. The independent falsification workbook contains 37 subjects (24 claims, 12 unknowns, X13), 74 additional alternatives and 111 matrix rows including H0. Eleven documentary counterexamples to stronger interpretations are recorded, not refutations of the canonical historical propositions. Seven provisional leads remain separate from admission. No real runtime was tested by these documentary checks.

Locators: [reconstruction/system/README.md](../../reconstruction/system/README.md), `component_catalog.md`, `interface_matrix.json`; [reconstruction/falsification/README.md](../../reconstruction/falsification/README.md), `hypothesis_cards/C-009.md`, `negative_findings.md`, `falsification_matrix.csv`; [methodology/EWTAR_SPEC.md](../../methodology/EWTAR_SPEC.md) §7.

### 4.4 Historical scope

A timeline of public disclosures preserves uncertainty rather than merging dates into a single inferred history. The cited retrospective filing places the named Foundry release in 2016 and early customer activity in 2013; that does not distinguish predecessor, retrospective labeling or early deployment. A 2020 document describing existing Apollo delivery infrastructure and a later filing identifying 2021 commercialization refer to potentially distinct milestones. AIP notices from 2023 have enrollment/beta/GA qualifiers; an older mutable announcement with a later naming note cannot establish its historical wording. The timeline includes 17 milestone/disclosure records and eight proposed source records; these are not automatic support for a registered claim.

Locators: [reconstruction/provenance/timeline.md](../../reconstruction/provenance/timeline.md) “Competing timelines and gaps”; `timeline.json`; `historical_timeline.json`; `version_timeline.json`.

## 5. Separate independent reference architecture

The project uses the public-contract map as context for questions about data and operational knowledge, but the authored architecture is explicitly a separate proposal. A versioned observation can inform a projection; a projection is not the authoritative source. A bounded contextual read can inform a proposal; a proposal is not permission. Authority is granted independently of proposal quality. A recorded intent and matching receipt can support a local outcome assessment; an unavailable receipt is UNKNOWN, not permission to reapply a possibly completed effect. The potential promotion of an outcome to durable knowledge has its own admission boundary.

### 5.1 Civilian synthetic illustration

CARTON-DEMO is a fictional workshop model with 720 sheets at h0, constant demand of 10 sheets/hour, and a 960-sheet order delayed from h48 to h96. Let B_t be stock after receipts at hour t, U_t cumulative unmet demand, R_{t+1} the receipt after consuming the next hour's demand d=10. Define

```text
B_(t+1) = max(B_t - d, 0) + R_(t+1)
U_(t+1) = U_t + max(d - B_t, 0)
```

The WAIT schedule delays all 960 sheets until h96; stock reaches zero at h72 and unmet demand totals 240 at h96. Stock 960 after receipt does not retroactively close unmet demand. SPLIT conditionally receives 480 at h48 and 480 at h96; h72 stock is 480, h96 stock after receipt 720 and cumulative unmet demand zero. This deterministic arithmetic assumes both receipts occur as specified, and lacks price, supplier feasibility and uncertainty estimates; it does not establish real-world economic optimality.

An 18-step illustrative agent lifecycle runs from intent, scope check, fixture ingestion, version and validation to links, projection, query and bounded context (T01–T09); then forecasts, options, simulation and proposal (T10–T13); and independent simulated review, mock intent, receipt/unknown, modeled evaluation and branch-local synthetic conclusion (T14–T18). No LLM is invoked. No actual facility, order, supplier or external effect exists. Local in-process mock acceptance executed 31/31 cases, including bounded negative cases for unavailable receipt and rejected or stale review, not production qualification. The mock ledger is not real IAM, cryptographic proof, durable recovery, real action execution or exactly-once effect evidence. Its final step does not admit real canonical knowledge or durable memory.

Locators: [docs/reader-paths/scenario.md](../../docs/reader-paths/scenario.md), `scenario_fixtures.json`, `scenario_trace.json`; [docs/agent-lifecycle/agent_lifecycle.md](../../docs/agent-lifecycle/agent_lifecycle.md), `agent_states.json`, `tool_contracts.json`, `executable_subset.json`, `scenario_tests/`; [architecture/core/canonical-state-ownership.md](../../architecture/core/canonical-state-ownership.md); [architecture/data/execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).

## 6. Exploratory controlled comparison (08-RC1 with lead prefreeze choices)

The question is whether a proposed evidence-aware procedure improves valid conclusions relative to ordinary reading. The single static OSS control was Marquez 0.50.0, commit `4984ca939b3a6f59e1092c6397702eb1e53ff1cc`. [@Marquez0500]. It serves as a known-public comparison fixture, not a Foundry analogue. Both arms received the same 15 paraphrased public-facing observations, anonymized; the questions and packet-based warrant rubric were fixed before forecasts. The selected 21 OSS units comprise 12 explicit, two inferable and seven underdetermined units. The code/static-contract keeper resolved 20 keys independently and assigned one KEY_UNRESOLVED (P18). Forecasts were frozen before reveal; actual key hash was finalized after forecast freeze. Technical isolation, pretraining naivety and equal actual token/time budgets were not verified. No OSS runtime tests were executed. The protocol is therefore EXECUTED_EXPLORATORY / PACKET_CONSTRAINED_NOT_BLIND, not a technically isolated blinded evaluation.

Two scoring targets must not be conflated. Mechanism correctness compares committed answers against the scoped known reference key; warrant compares decisions with the visible packet and its prespecified rubric. A lucky unsupported answer should not become warranted and an unknown may be warranted despite a known implementation key. Use separate denominators.

| Outcome | Ordinary reading | EWTAR |
|---|---:|---:|
| Known-key units | 20 | 20 |
| Correct issued (7 TP + 7 TN) | 14 | 14 |
| Wrong issued (0 FP + 0 FN) | 0 | 0 |
| Known-key abstentions (2 positive, 4 negative) | 6 | 6 |
| Unresolved key, excluded from correctness only | 1 | 1 |
| Known-key coverage | 70% | 70% |
| Correct/all known keys | 14/20 = 70% | 14/20 = 70% |
| Correct/issued known keys | 100% (14/14) | 100% (14/14) |
| Warranted explicit/inferable assertions | 14/14 | 14/14 |
| Warranted unknown decisions | 7/7 | 7/7 |
| Unsupported assertions | 0 | 0 |

All 21 packet decisions were identical in the two arms. Zero measured paired gain is neither proof of equivalence nor superiority. Conditional precision is undefined for the underdetermined stratum that had no asserted answers. The units are hand selected, correlated, nonrandom and documentation-heavy; ceiling effects are plausible. No inference to general populations, confidence interval, p-value or comparative causal claim is attempted.

### 6.1 Separate executed synthetic discriminator

Two byte-identical opaque observation descriptions with differing toy storage implementations, plus two explicitly disclosed controls, illustrate the inverse problem. Both arms warranted UNKNOWN on two opaque units and correctly answered both disclosed units. Thus each has 2/4 all-item exact and 2/2 issued correctness, separately from OSS scores. These tests do not establish conditions in the vendor system. The alternative preregistered restart fixture was only proposed; the executed fixture is the catalogue-storage pair.

Locators: [methodology/benchmark-control/blind_protocol.json](../../methodology/benchmark-control/blind_protocol.json), `preregistration.md`, `questions_frozen.json`, `reader_packet_frozen.json`, `predictions_frozen.json`, `ground_truth.json`, `warrant_key_frozen.json`, `scoring.json`, `scored_rows.json`, `independent_scores.json`, `benchmark_report.md`, `synthetic_fixture.py`. The two scoring targets and protocol deviations are explicit there.

## 7. Formal models (OWN_DESIGN and MODEL_RESULT only)

### 7.1 Conditional theorem on grounded support (T07-01)

A finite directed graph G=(V,E) represents positive unary rules i→j. Eligibility and E remain fixed. Let S be active grounded seeds and R(A) the forward-reachable set including A. Define F_S(X)=S union the immediate successors of X. The least fixed point is R(S), by induction on path length from the empty set. When S' is a subset of S, let B=R(S) and Z be the vertices on directed cycles in G induced on B. Descending warm iteration of F_{S'} from B converges to the greatest fixed point within B, equal to R(S' union Z).

Proof of the equality: R(S' union Z) lies within B, which is forward closed; all cycle vertices have a predecessor in their cycle, and each other reached non-seed vertex has a reached predecessor. The set is therefore fixed. Conversely, in any fixed subset of B, each non-seed has a predecessor in that subset. Following predecessors backward must reach a remaining seed or revisit a vertex in a finite graph. Consequently each vertex is reachable from S' or from a cycle in B. This proves inclusion in R(S' union Z). The excess unsupported set is R(Z) minus R(S'). Cold and warm agree if and only if all cycle descendants remain grounded by S'. Acyclic graphs satisfy this condition.

The finite replay enumerates 4,096 loop-free directed graphs on four signed literals, with 65,536 initial seed-mask cases and 131,072 single-seed retractions. Cold least-fixed-point recomputation agreed with independently computed reachability in all 196,608 comparisons. The weakened warm negative control retained unsupported literals in 17,668 of the 131,072 retractions (approximately 13.48% of this enumerated domain). The fraction is not a measured frequency in operating systems or a sampling estimate. Two-, three- and four-vertex independent enumerators and fixed-subset characterizations are archived. The proof concerns finite positive unary graphs with unchanged rules and eligibility, not arbitrary conjunction, negation, probabilistic rules or changing databases.

Locators: [research/formal-audit/theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md) T07-01; [research/formal-audit/supplemental/lead_cycle_characterization.py](../../research/formal-audit/supplemental/lead_cycle_characterization.py); [research/formal-audit/supplemental/palp_07_06_independent.py](../../research/formal-audit/supplemental/palp_07_06_independent.py); [research/unified-core-epistemic-model.mjs](../../research/unified-core-epistemic-model.mjs); [docs/RESEARCH_RESULTS.md](../../docs/RESEARCH_RESULTS.md).

### 7.2 Conditional value transfer (T07-02)

For sufficient information states x~y at equal remaining finite horizon and governed resources, exact optimal-policy transfer requires equal admissible terminal actions and their conditional expected losses; equal admissible acquisitions and immediate costs; equal induced conditional observation and successor-equivalence-class laws; equivalent feasibility and protected guards; and separately preserved provenance, scope and replay. Backward induction gives equality of class-optimal values because the base terminal minimum agrees and each continuation cost and conditional law agrees at the inductive step. Without these constraints, same current recommended action or representational similarity is insufficient.

The fair-bit counterexample has both states with the same current optimal action set and perfect observation cost 1, but wrong-terminal loss 1 versus 10. Stop risks are 0.5 and 5 respectively; acquisition risk is 1 in both states. Thus optimal acquisition differs despite identical current action sets. Approximate transfer requires its own bound. Locators: [research/formal-audit/theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md) T07-02; [research/formal-audit/supplemental/lead_context_counterexample.py](../../research/formal-audit/supplemental/lead_context_counterexample.py).

### 7.3 Selected other finite models

The inherited 17-model suite and independently invoked individual scripts were replayed in Stage 07 with matching original output; nineteen source/runner/replay hashes matched. In Stage 14, direct finite iteration independently reproduced the warm-negative counts for n=2 (2/16), n=3 (129/768), and n=4 (17,668/131,072). A separate exact recount partitioned the 296,352 allocation cases: 3,525 both improvements, 702 exact-only, 34,734 sharing-only, 257,391 neither. These are finite enumerations, not measured deployment events. See the [recount script](stats_recount.py) and [output](stats_recount.json). The domains differ and cannot be summed as independent events.

| Independent model | Bounded results reported |
|---|---|
| Typed dependency updates | 131,072 revoke/restore updates on finite typed DAGs; 0 mismatches with full recomputation under shared semantics. |
| Scoped command replay | 4,096 length-three sequences per variant; strict model 0 reference mismatches. |
| Joint safety | Guarded variant 3,408 reachable states, 14,168 transitions; no monitored violation, weakened guards have counterexamples. |
| Dependency-aware allocation | 296,352 finite configurations; 0 oracle mismatch; combined shared exact method better in 38,961 and equal in 257,391 vs isolated local greedy. Finite synthetic allocation, not costs or throughput. |
| Adaptive acquisition | 32,928 finite configurations; 0 oracle mismatch; greedy worse in 432 configurations. |
| Observational privacy | 14,043 defined secret-world/trace pairs per variant; strict model 0 monitored violations in specified observable boundary only. |

These reports characterize particular finite constructions and invariants; absence of a modeled violation is neither production security certification nor proof that unmodeled properties hold. Sharing and optimization effects are separately analyzed in the model audit rather than ascribed to one mechanism. Timing of model replays is not a benchmark.

Locators: [docs/RESEARCH_RESULTS.md](../../docs/RESEARCH_RESULTS.md) “Other selected experiments”; [research/formal-audit/README.md](../../research/formal-audit/README.md), `model_inventory.json`, `replay_manifest.json`; [research/unified-core-run-suite.mjs](../../research/unified-core-run-suite.mjs); [research/REPRODUCTION.md](../../research/REPRODUCTION.md).

## 8. Discussion

The key distinction is between **accountability of an explanation** and **verification of its target**. Public vendor interfaces make a decomposition possible but do not determine a private topology. A provenance graph with complete links for registered claims makes the boundaries of that corpus inspectable; its node counts do not measure recovery of the underlying system. The root grouping reveals the difference between many records and diverse generating evidence. Keeping epistemic types and temporal layers separately reduces the temptation to infer deployment from publication or compatible behavior.

The controlled comparison is a negative methodological result in its tested domain: ordinary reading and EWTAR were equally successful on the packet. One defensible interpretation is that the protocol supplies structured records and reproducibility even where classification does not improve. That is a design property of the workflow, not measured improvement in reviewer effort, calibration or correctness. A new performance study must test both accuracy and warrant against stronger controls, and measure costs of using the workflow. The finite theorem offers a narrower formal lesson: removing a factual ground is not enough if derived cycles are allowed to sustain previous support. This result informs the independent design's retraction requirements. It does not show that the studied vendor has the same implementation or defect.

The synthetic workshop also separates operational decision, authorization and effect. The reference architecture proposes explicit boundaries for these transitions and retains uncertainty rather than inventing a confirmed outcome. Its local models are valuable as executable requirements and examples of failure cases, not as a completed platform.

## 9. Limitations, ethics and future research

This manuscript is derived from a selectively preserved, vendor-root-heavy public corpus. Proposed observations require further independent review; historical applicability often lacks a time-specific source. Archival completeness, publication rights for arbitrary third-party materials, and closed implementation correctness are not established. The review does not certify external system security, performance, regulatory compliance, commercialization or general architecture equivalence. There is no actual production service, actual LLM invocation in CARTON-DEMO, external action or durable system qualification demonstrated here. The pilot has only one known OSS reference, no verified technical blinding, no OSS runtime execution and no measured parity in resource budgets. No human usability or calibration program, scientific novelty claim, accepted journal publication or peer review is represented.

Priority next steps:

1. Review the proposed observations against exact scoped primary artifacts and diversify independent provenance roots, preserving restricted sources as non-admitted leads.
2. Seek version-specific documentary discriminators for the retained alternatives; historical disclosures and live observations remain separate.
3. Pre-register multiple lawful, civilian OSS controls and harder inferable questions; isolate roles, externally authenticate prediction/key chronology, meter input and computational budgets, blind warrant adjudication and publish per-stratum negative cases.
4. Extend finite model assumptions only through explicit proof, independent oracles and falsifiers; separately validate an implemented reference system through fault, recovery and consistency tests rather than extrapolate from finite models.
5. Seek independent review of the method, bibliography, hypotheses and mathematical statements; conduct a real systematic novelty assessment before any novelty assertion. Obtain author confirmation, publishing permissions and a separate release decision before depositing elsewhere.

No access to closed implementation or withheld raw archive content is claimed. All illustrative operational data are fictional. Any formal ethics approval, funding, affiliation, conflicts declaration, author identity and repository license require actual disclosure/verification rather than inference. See the [citation metadata](citation_metadata.json), [publication ethics declaration](publication_ethics.md), [claim review](scientific_claim_review.md) and [reproducibility appendix](reproducibility_appendix.md). This stage prepares a local version only; it is not a publication or external submission.

## 10. Reproducibility and citation

The research package provides its source registry, evidence lineage, alternative mechanism cards, frozen exploratory-control artifacts, deterministic mathematical models and a reproducible local reference scenario. Use the exact tagged or committed revision once published; during candidate review, use the supplied local SHA-256 manifest. The documented reproduction commands execute local fixtures, not the vendor's services. See the [reproducibility appendix](reproducibility_appendix.md), [bibliography](bibliography.bib) and [citation metadata](citation_metadata.json). Version IDs and cited artifact hashes should refer to a genuine recorded snapshot. See [research/REPRODUCTION.md](../../research/REPRODUCTION.md), [docs/repo-engineering/README.md](../../docs/repo-engineering/README.md), [scripts/validate_all.py](../../scripts/validate_all.py) and the accompanying reproducibility appendix.

Suggested draft citation pending verification of final metadata: alfareroelfarero (public repository maintainer), *PALPATINE: Evidence-Weighted Temporal Architectural Reconstruction of Publicly Documented Software Systems*, unpublished research manuscript candidate 1.15 (29 December 2026), repository https://github.com/alfareroelfarero/palpatin. No DOI or publication license is assigned by this manuscript. This is a draft citation, not evidence of publication or peer review.
