<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/cover-dark.svg">
  <img src="docs/plates/cover.svg" width="100%" alt="PALPATINE — independent research into public descriptions of Foundry, AIP and Apollo.">
</picture>

<p align="center">
  <a href="README.ru.md">Русский</a> · <a href="docs/visual-atlas/README.md">Scientific atlas</a> · <a href="docs/EVIDENCE_MAP.md">Evidence</a>
</p>

<a id="b01"></a>

## PALPATINE — architecture research

PALPATINE is an independent investigation of the publicly documented interfaces and reported behavior of Palantir Foundry, AIP and Apollo. It asks how data becomes operational knowledge, how a decision becomes a controlled action, and how the outcome informs later knowledge. It is neither a clone of Palantir nor a representation of its closed implementation, nor is it a deployed alternative platform.

Explore: [Release and scope](RELEASE.md) · [Repository map](docs/REPOSITORY_MAP.md) · [General architecture and knowledge status](docs/visual-atlas/general.md#g01)

**Reading route:** [Research](#research-scope) · [Example](#one-example-a-workshop-running-out-of-cardboard) · [Architecture](#architecture) · [Agent](#the-complete-agent-lifecycle) · [EWTAR](#ewtar-an-evidence-aware-reconstruction-method) · [Math](#experiment) · [Reproduce](#reproduce) · [Citation](#authorship-and-citation)

<a id="b02"></a>

## Research scope

The investigation tracks 129 public source pointers (126 from the original index) and 112 scoped observations: 5 reviewed and 107 proposed. Each claim retains its source context, scope, date, alternative explanations and limitations. The historical hypothesis cutoff is 2026-08-23; documentation observed on 2026-12-27 is later evidence, not proof of what ran at the cutoff.

We distinguish five epistemic kinds: fact, indirect trace, logical reconstruction, hypothesis and unknown. Retrieval and review status are separate from these kinds. Our independent designs and model results have separate provenance and cannot establish a vendor mechanism.

Choose any of 7 reading levels. No previous level is required; the durations are design targets, not measured reading times.

Explore: [Research protocol](methodology/PROTOCOL.md) · [Provenance and timeline](reconstruction/provenance/README.md) · [Reading guide](docs/READING_GUIDE.md) · [Ordinary visitor](docs/reader-paths/reader_journeys.md#l0) · [Entrepreneur](docs/reader-paths/reader_journeys.md#l1) · [Junior developer](docs/reader-paths/reader_journeys.md#l2) · [AI engineer](docs/reader-paths/reader_journeys.md#l3) · [System architect](docs/reader-paths/reader_journeys.md#l4) · [Scientist](docs/reader-paths/reader_journeys.md#l5) · [Palantir specialist](docs/reader-paths/reader_journeys.md#l6)

<a id="b03"></a>

## What system are we studying?

Public Foundry documentation describes how data connects with operational objects, relationships and actions. Public AIP contracts describe configured agents, tools and scoped access. Public Apollo contracts describe software delivery using plans, constraints and reported state. These descriptions establish documented capabilities, not a complete private topology or universal internal call sequence.

Explore: [Reviewed public observations](docs/EVIDENCE_MAP.md#public-observations) · [Publicly grounded system map](docs/ATLAS.md#01--system-map) · [Historical cutoff and current audit](docs/visual-atlas/general.md#g02)

<a id="b04"></a>

## One example: a workshop running out of cardboard

CARTON-DEMO is a wholly fictional workshop. It starts with 720 sheets, has a modeled demand of 10 sheets per hour, and has an outstanding order for 960 sheets. A simulated delay shifts the expected receipt from hour 48 to hour 96, while stock reaches zero at hour 72. Waiting leaves 240 sheets of modeled demand unmet before the simulated delayed receipt.

Splitting the same order into two simulated receipts of 480 sheets each, one at the originally promised time and one at the revised time, leaves 480 sheets at hour 72 and 720 after the second simulated receipt; unmet modeled demand is 0. This arithmetic neither establishes delivery feasibility nor estimates costs. No actual workshop, supplier or order is involved.

Explore: [Entire fictional case](docs/reader-paths/scenario.md) · [Synthetic input data](docs/reader-paths/scenario_fixtures.json) · [Two modeled supply schedules](docs/visual-atlas/planning.md#p02)

<a id="b05"></a>

## Architecture

Our reconstruction organizes the publicly visible contracts into four complementary views: resources and ownership; operational objects and actions; data and software dependencies; and execution with recorded outcomes. Together these views help the reader ask what exists, how it relates to other elements, what depends on it and who may act. The system map comprises 28 logical capability cards, 36 typed interfaces, 6 conceptual groups and 13 opaque boundaries. These are analytical elements, not counts of deployed services or observed internal network routes.

<details>
<summary>Historical maintenance illustration — not the current case</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/map-dark.svg">
  <img src="docs/plates/map.svg" width="100%" alt="Historic illustrative maintenance schematic; not an actual Palantir workflow.">
</picture>

</details>

Explore: [Logical system decomposition](reconstruction/system/README.md) · [Independent reference architecture](ARCHITECTURE.md) · [Scientific visual atlas](docs/visual-atlas/README.md)

<a id="b06"></a>

## The complete agent lifecycle

The fictional chain contains 18 steps. T01 receives an intent; T02 checks purpose and access scope; T03 reads fixtures; T04 records current and superseded observations; T05 validates completeness, units and versions; T06 links objects; T07 derives a projection; T08 queries a scoped snapshot; T09 compiles bounded context without invoking a language model.

T10 forecasts the shortage; T11 enumerates options; T12 simulates WAIT and SPLIT; T13 produces a conditional decision proposal; T14 obtains independent simulated review of the exact proposal and inputs; T15 records a scoped mock intent; T16 checks for a matching simulated receipt or records its status as unknown; T17 evaluates the result against the prediction when warranted; T18 appends only a branch-local synthetic conclusion when warranted. This is our local engineering illustration, not a traced Palantir runtime.

Explore: [Full local agent lifecycle](docs/agent-lifecycle/agent_lifecycle.md) · [T01–T18 machine-readable trace](docs/reader-paths/scenario_trace.json) · [From intent to conclusion](docs/visual-atlas/agent.md#a01)

<a id="b07"></a>

## Memory and context

Our independent design distinguishes several forms of memory rather than treating memory as one database. Session state holds the current task; execution records retain checkpoints and receipts; compiled context is a bounded, versioned view of permitted information. Potential durable knowledge would require its own admission decision with provenance and scope. The demo appends only a local synthetic conclusion, never actual evidence or durable memory. Palantir's private general memory and context-building mechanisms remain unknown.

Explore: [What memory remains unknown](docs/visual-atlas/memory.md#m01) · [Own procedural-memory design](architecture/data/execution-procedural-memory.md) · [Independent interface contracts](specs/README.md)

<a id="b08"></a>

## Ontology: giving data meaning

An ontology describes objects, properties, relationships and action contracts. In the demo, stock, demand, delivery promises and proposed actions become linked fictional objects rather than disconnected records. A queryable projection represents a particular version of these objects, not a replacement for their source records. Public Ontology documentation supports this distinction at the interface level; it does not establish a particular private storage design or global transaction guarantee.

Explore: [Objects and relationships in CARTON-DEMO](docs/visual-atlas/ontology.md#o01) · [Own ontology engine design](architecture/semantic/ontology-engine.md) · [Reviewed ontology observation](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>

## Intelligence: from context to options

Public AIP contracts describe how a configured model and tools can support decisions over operational context. Our independent design illustrates a reasoning boundary using deterministic calculations instead: validate the snapshot, forecast a baseline, simulate alternatives and express a proposal with assumptions and uncertainty. No LLM is invoked in the local case. The public contracts do not establish a general private model-routing or context-building algorithm.

Explore: [Planning and bounded models](docs/visual-atlas/planning.md) · [Own agent runtime design](architecture/intelligence/agent-runtime.md) · [Own planner design](architecture/intelligence/active-intelligence-planner.md)

<a id="b10"></a>

## Execution: from proposal to receipt

An agent proposal is not permission, and review is not an effect. The local demo separates a version-bound proposal, independent simulated authorization, mock intent, simulated receipt and modeled outcome. Repeated identical keys return the original local result; conflicting payloads are rejected. When receipt visibility is uncertain, bounded status checks may reconcile it. An unknown receipt is not a confirmed failure, and the demo never reapplies a possibly completed effect. These are local mock invariants, not an external exactly-once guarantee.

Explore: [Unknown receipt is not failure](docs/visual-atlas/agent.md#a05) · [Local mock tool contracts](docs/agent-lifecycle/tool_contracts.json) · [Executable subset boundary](docs/agent-lifecycle/executable_subset.json)

<a id="b11"></a>

## Feedback: outcomes become bounded knowledge

The demo compares a visible simulated receipt and its modeled outcome with the prediction. It can append a conditional conclusion only within the synthetic branch, retaining the original context and assumptions. Missing, stale, revoked or unverified outcomes do not justify a success statement or canonical knowledge. This illustrates how feedback could inform later reasoning without turning an inference into evidence.

Explore: [Own feedback-loop design](architecture/assurance/feedback-loops.md) · [Knowledge stays local](docs/visual-atlas/agent.md#a07) · [Memory admission boundary](docs/visual-atlas/memory.md#m03)

<a id="b12"></a>

## Infrastructure: a separate delivery loop

Operational actions and software delivery have different effects and authorization requirements. Public Apollo contracts describe plans, constraints and reported deployment state; they do not prove an exact private rollback algorithm or a single globally desired version. The broader public indexing and synchronization contracts likewise leave recovery, cutover and cross-system consistency details open. Our infrastructure models represent these boundaries rather than a deployed topology.

Explore: [Software delivery versus business action](docs/visual-atlas/infrastructure.md#i01) · [Own deployment topology design](architecture/control/deployment-topology.md) · [Reviewed Apollo observation](docs/EVIDENCE_MAP.md#o-004)

<a id="b13"></a>

## Safety and authority

Our demonstration checks read scope, purpose, input versions and separate review before recording a mock action. Denial, expiry, revocation, stale input and unresolved receipt states can stop the chain without inventing success. The agent cannot grant itself approval. These checks are a local engineering proposal: the mock ledger is not a production security boundary, and the repository does not certify vendor or external-system security. The local mock acceptance checks passed 31/31 cases; this is not production security qualification.

Explore: [Security and policy boundaries](docs/visual-atlas/security.md) · [Own trust boundaries](architecture/core/trust-boundaries.md) · [Responsible security reporting](SECURITY.md)

<a id="b14"></a>

## EWTAR: an evidence-aware reconstruction method

EWTAR (Evidence-Weighted Temporal Architectural Reconstruction) records scoped observations, source origins and time, then proposes candidate explanations and derives predictions that could distinguish them. It treats shared-origin accounts as correlated, separates compatibility from confirmation and retains unresolved variables. Negative searches do not establish nonexistence; evidence compatible with several mechanisms does not uniquely identify one.

An exploratory comparison using a pinned open-source Marquez control obtained 14/20 correct answers among known-key items in each comparison arm, with 6 known-key abstentions per arm and 1 unresolved key outside correctness scoring. The comparison was packet-constrained, not fully blind; no live OSS runtime test was executed. This bounded result does not establish EWTAR superiority, statistical equivalence or validity for hidden vendor internals.

The local provenance graph contains 519 nodes and 526 typed relations. These track evidence, context, assumptions and unresolved boundaries, not runtime network calls.

Explore: [Formal EWTAR specification](methodology/EWTAR_SPEC.md) · [EWTAR and evidence boundaries](docs/visual-atlas/ewtar.md) · [Exploratory external control](methodology/benchmark-control/README.md)

<a id="b15"></a>

## What is established

The reviewed observations describe public contracts for Ontology integration of data, logic, actions and security (O-001); OSv2 indexing and Funnel coordination (O-002); configured agent/function bindings and scoped authentication (O-003); Apollo planning with constraints and reported state (O-004); and cross-enrollment Ontology peering (O-005). Each observation is limited to its documented scope. Proposed observations are available for scrutiny, but inclusion alone neither promotes them to reviewed status nor proves a hidden mechanism.

Explore: [Reviewed observations](docs/EVIDENCE_MAP.md#public-observations) · [Canonical public source register](evidence/source-index.json) · [Observation register with review status](evidence/observations.json) · [O-001](docs/EVIDENCE_MAP.md#o-001) · [O-002](docs/EVIDENCE_MAP.md#o-002) · [O-003](docs/EVIDENCE_MAP.md#o-003) · [O-004](docs/EVIDENCE_MAP.md#o-004) · [O-005](docs/EVIDENCE_MAP.md#o-005)

<a id="b16"></a>

## Where the evidence ends

The register retains 24 entries: 22 architectural hypotheses and 2 claim entries marked unknown. For example, public evidence that Funnel coordinates indexing leaves several candidate index-replacement mechanisms: an atomic switch, scoped dual routing or phased cutover. These alternatives are not exhaustive. A hypothesis gains strength from discriminating evidence and remains revisable; a plausible diagram is not confirmation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas/11-worked-hypothesis-dark.svg">
  <img src="docs/atlas/11-worked-hypothesis.svg" width="100%" alt="Three candidate index cutovers; none established as the private implementation.">
</picture>

Explore: [Canonical claim registry](reconstruction/CLAIMS.json) · [Falsification procedure and results](reconstruction/falsification/README.md) · [Worked hypothesis C-009](reconstruction/falsification/hypothesis_cards/C-009.md) · [C-009 evidence context](docs/EVIDENCE_MAP.md#c-009)

<a id="b17"></a>

## What remains unknown

The separate register contains 12 canonical open questions. These include the underlying index cutover and crash-recovery mechanism, private context and memory management, model routing, conflict handling and other inaccessible implementation details. Unknown does not mean absent or zero, nor does it mean failure. Public product descriptions, source artifacts and local models cannot close these questions without evidence that distinguishes the candidate mechanisms.

Explore: [Open questions](reconstruction/UNKNOWNS.md) · [Unknowns register and investigation leads](reconstruction/falsification/unknowns_workbook.json) · [Competing index alternatives](docs/visual-atlas/ontology.md#o02)

<a id="b18"></a>

## Experiment

The repository preserves 17 independently authored mathematical models and 40 new scientific exhibits alongside 13 preserved historic figures. Each model has its own assumptions, domain and replayable result. For example, cyclic logical support can remain falsely active after removal of its only eligible seed if computation starts from stale previous support. Recomputing from empty support agrees with independent graph traversal across 196608 comparisons in the enumerated finite space of 4096 directed graphs, including 65536 base cases and 131072 single-seed retractions. A deliberately weakened warm restart retained false support in 17668 cases. These counts describe the finite test space, not a generalized error rate. This is a result about an authored graph model, not an experiment on a vendor system.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/retraction-dark.svg">
  <img src="docs/plates/retraction.svg" width="100%" alt="Finite seed-retraction experiment; unsupported warm results apply only to the enumerated domain.">
</picture>

Explore: [Independent model audit](research/formal-audit/README.md) · [Finite-model research results](docs/RESEARCH_RESULTS.md) · [Warm support after retraction](docs/visual-atlas/mathematics.md#q01)

<a id="b19"></a>

## Reproduce

The repository provides local Node.js model replays, deterministic scenario fixtures and tests, schemas, provenance checks, and an aggregate validation entry point. Run these on the exact revision with the documented runtime versions and retain the generated report outside the checkout. The tests verify specified local artifacts and invariants; they do not reproduce Palantir services, live delivery, production performance or historical system behavior. The external source inventory is evidence for review, not a dependency that must be contacted by the local replay.

```sh
python3 scripts/validate_all.py --log /tmp/palpatine-test-log.json
node research/unified-core-run-suite.mjs
```

Explore: [Repository validation guide](docs/repo-engineering/README.md) · [Reproduction instructions](research/REPRODUCTION.md) · [How to contribute evidence](CONTRIBUTING.md)

<a id="b20"></a>

## Authorship and citation

Cite PALPATINE using the public repository handle alfareroelfarero, the title and the exact published Git revision used. At the time this editorial draft was prepared, the last verified public commit was 417b90586fbae7a7ae41c461e974e2668f7adbdf (1.11). This draft does not claim that later local work is already public. The investigation, the cited public materials and the independently authored designs are distinct; public availability does not itself imply a reuse license. No open-source license has been assigned. Suggested citation: alfareroelfarero, PALPATINE — architecture research, repository revision actually consulted.

Explore: [Release and attribution boundary](RELEASE.md) · [Glossary](docs/GLOSSARY.md) · [Public evidence and source use](evidence/README.md) · [Preserved previous edition](docs/editorial/archive/README.md) · [Bilingual editorial method and parity](docs/editorial/editorial_review.md) · [Scientific manuscript and replication appendix](docs/monograph/README.md) · [Offline interactive research exhibition](docs/exhibition/README.md)
