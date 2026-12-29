<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE — sculptural decision throne, a visual metaphor for control and relationships, not a technical diagram.">
</picture>

<p align="center">
  <a href="README.ru.md">Русский</a> · <a href="docs/visual-atlas/README.md">Scientific atlas</a> · <a href="docs/EVIDENCE_MAP.md">Evidence</a>
</p>

<a id="b01"></a>

# PALPATINE — architecture research

**An independent research project on turning data into accountable decisions.** We investigate the documented architecture of Foundry, AIP and Apollo, then build our own explicit reference design for a system that connects data, reasoning, authorization, execution and feedback.

It delivers three things: a source-linked reconstruction, a mathematical method for testing explanations (EWTAR), and executable local models. It is not a Palantir clone or production platform.

**129 public pointers · 28 logical capabilities · 17 replayable models · 18 agent steps**

Explore: [Release and scope](RELEASE.md) · [Repository map](docs/REPOSITORY_MAP.md)

**Explore:** [Quickstart](#reproduce) · [Architecture](#architecture) · [Example](#one-example-a-workshop-running-out-of-cardboard) · [Agent](#the-complete-agent-lifecycle) · [EWTAR](#ewtar-an-evidence-aware-reconstruction-method) · [Math](#experiment) · [Evidence](#research-scope)

<a id="b19"></a>

## Reproduce

**Try it locally:** clone the repository and run the local demo with Python 3. No API key, account, model download or database is required. The HTML exhibition works offline after downloading; GitHub may show HTML as source. Full validation additionally needs the documented Node and Python dependency versions.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
python3 scripts/quickstart.py
```

**Output:**

```text
WAIT  | h72:   0 | h96: 960 | unmet: 240
SPLIT | h72: 480 | h96: 720 | unmet: 0
```

[Open the offline exhibition (download HTML)](docs/exhibition/index.html) · [Full verification](docs/repo-engineering/README.md)

<details>
<summary>Full reproducibility commands</summary>

```sh
python3 scripts/validate_all.py --log /tmp/palpatine-test-log.json
node research/unified-core-run-suite.mjs
```

</details>

Explore: [Repository validation guide](docs/repo-engineering/README.md) · [Reproduction instructions](research/REPRODUCTION.md)

<a id="b03"></a>

## What system are we studying?

| Public capability | What it does |
|---|---|
| Foundry + Ontology | Connects data to operational objects, relations and action contracts. |
| AIP | Describes configured agents and tools acting on scoped context. |
| Apollo | Describes software delivery through plans, constraints and reported state. |

These are public interface descriptions. Their private implementations remain inaccessible.

Explore: [Reviewed public observations](docs/EVIDENCE_MAP.md#public-observations) · [Publicly grounded system map](docs/ATLAS.md#01--system-map)

<a id="b05"></a>

## Architecture

The proposed system has four views over shared information: **ownership → objects/actions → dependencies → execution/outcomes**. Each view answers a different question: who controls the record, what it means, what depends on it, and whether an action changed anything.

The research catalogue describes 28 logical capabilities, 36 typed interfaces, 6 groups and 13 opaque boundaries. Those are analytical components, not deployed services.

| Recovered functional group | What it covers |
|---|---|
| G01 · Connectivity & computation | Connectors, datasets, pipelines, streams, resource allocation, transport interfaces |
| G02 · Ontology | Metadata, index coordination, objects/queries, actions, backend generation, identity mapping |
| G03 · AI & workflows | Configured assistants, retrieval/context, tools, automation, evaluation, model development |
| G04 · Governance | Federation, authorization, lineage, retention/recovery, resource catalog |
| G05 · Delivery | Release workflow, Apollo Hub/Spoke, developer tooling |
| G06 · Sharing | Ontology peering and embedded/offline views |

**What we actually authored:** a technology-neutral reference design and contracts, executable finite models, a deterministic agent simulator and evidence-validation tools. The complete system is a design, not an installed service.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/architecture-dark.svg">
  <img src="docs/editorial/figures/architecture.svg" width="100%" alt="Six phases of the 18-step synthetic architecture, separate software delivery loop.">
</picture>

<details>
<summary>Historical maintenance illustration — not the current case</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/map-dark.svg">
  <img src="docs/plates/map.svg" width="100%" alt="Historic illustrative maintenance schematic; not an actual Palantir workflow.">
</picture>

</details>

Explore: [Logical system decomposition](reconstruction/system/README.md) · [Independent reference architecture](ARCHITECTURE.md) · [Scientific visual atlas](docs/visual-atlas/README.md)

<a id="b04"></a>

## One example: a workshop running out of cardboard

**Question:** Can a workshop keep running for 72 hours? It starts with 720 sheets, uses 10 per hour, and an order of 960 moves from h48 to h96.

| Conditional schedule | Stock at h72 | Stock after h96 | Cumulative unmet demand |
|---|---:|---:|---:|
| WAIT | 0 | 960 | **240** |
| SPLIT (two receipts of 480) | 480 | 720 | **0** |

These are two hypothetical schedules of the same order, not actual purchasing or proof of supplier feasibility.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/decision-dark.svg">
  <img src="docs/editorial/figures/decision.svg" width="100%" alt="Stock curves for WAIT and SPLIT; 240 unmet versus zero at h96.">
</picture>

Explore: [Entire fictional case](docs/reader-paths/scenario.md) · [Synthetic input data](docs/reader-paths/scenario_fixtures.json)

<a id="b06"></a>

## The complete agent lifecycle

The entire local chain has 18 steps. Each entry below is a real state in the **fictional simulator**, not a traced Palantir call.

| Phase | From input to result |
|---|---|
| Read | T01 Receive intent → T02 check purpose/access → T03 read fixtures → T04 retain versions → T05 validate units and completeness. |
| Understand | T06 link objects → T07 derive a view → T08 query → T09 compile scoped context. |
| Decide | T10 forecast → T11 enumerate options → T12 simulate → T13 propose. |
| Authorize | T14 separate simulated review → T15 record mock intent. |
| Verify | T16 confirm matching mock receipt or stop with unknown → T17 evaluate → T18 retain a synthetic branch-local conclusion only. |

No real supplier, LLM invocation or canonical memory write.

Explore: [Full local agent lifecycle](docs/agent-lifecycle/agent_lifecycle.md) · [T01–T18 machine-readable trace](docs/reader-paths/scenario_trace.json)

## Inside the proposed system

<a id="b07"></a>

### Memory and context

**Session ≠ execution log ≠ knowledge.** Separate current task state, versioned context, receipts and durable admission. Private general agent memory remains unknown.

Explore: [What memory remains unknown](docs/visual-atlas/memory.md#m01) · [Own procedural-memory design](architecture/data/execution-procedural-memory.md)

<a id="b08"></a>

### Ontology: giving data meaning

A stock item, supplier and order become related objects with actions. The query view is not the source of truth; private storage and global transaction guarantees remain unestablished.

Explore: [Own ontology engine design](architecture/semantic/ontology-engine.md) · [Reviewed ontology observation](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>

### Intelligence: from context to options

A permitted context becomes a conditional plan: forecast, simulate alternatives, compare and propose. The local demo uses deterministic arithmetic, not an actual LLM or private routing algorithm.

Explore: [Own agent runtime design](architecture/intelligence/agent-runtime.md) · [Own planner design](architecture/intelligence/active-intelligence-planner.md)

<a id="b10"></a>

### Execution: from proposal to receipt

Proposal, permission, mock intent and receipt are separate records. An unresolved receipt stops the local chain without repeating a possibly completed effect; no external exactly-once guarantee.

Explore: [Unknown receipt is not failure](docs/visual-atlas/agent.md#a05) · [Local mock tool contracts](docs/agent-lifecycle/tool_contracts.json)

<a id="b11"></a>

### Feedback: outcomes become bounded knowledge

Compare the verified synthetic receipt with the prediction. Keep the conclusion scoped to its branch; missing or revoked evidence cannot become durable knowledge.

Explore: [Own feedback-loop design](architecture/assurance/feedback-loops.md) · [Memory admission boundary](docs/visual-atlas/memory.md#m03)

<a id="b12"></a>

### Infrastructure: a separate delivery loop

Software delivery is a separate loop. The documented Apollo contract covers plans, constraints and reported state, not the private rollback algorithm.

Explore: [Software delivery versus business action](docs/visual-atlas/infrastructure.md#i01) · [Reviewed Apollo observation](docs/EVIDENCE_MAP.md#o-004)

<a id="b13"></a>

### Safety and authority

The agent cannot authorize itself. Denial, stale approval and uncertain receipt stop the chain. **31/31 local mock cases passed**; this is not production security certification.

Explore: [Security and policy boundaries](docs/visual-atlas/security.md) · [Own trust boundaries](architecture/core/trust-boundaries.md)

<a id="b14"></a>

## EWTAR: an evidence-aware reconstruction method

EWTAR starts with a public record and its scope, separates correlated sources, constructs competing explanations and asks which observation could distinguish them. Its graph contains 519 records and 526 directed provenance relations, not runtime network calls.

**Measured control:** a packet-constrained, non-blind Marquez experiment scored 14/20 correct in each arm, 6 known-key abstentions per arm and 1 unresolved key outside correctness scoring. No measured advantage, statistical equivalence or hidden-system validation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/evidence-dark.svg">
  <img src="docs/editorial/figures/evidence.svg" width="100%" alt="Public contract, alternatives, unconfirmed hypothesis, separate own design.">
</picture>

Explore: [Formal EWTAR specification](methodology/EWTAR_SPEC.md) · [Exploratory external control](methodology/benchmark-control/README.md)

<a id="b02"></a>

## Research scope

**129 source pointers · 112 scoped observations · 5 reviewed · 107 proposed.** The original index contained 126 pointers. The historical cutoff is 2026-08-23; the later public review is dated 2026-12-27. A publication date is not a deployment date.

Five kinds of knowledge: **fact / indirect trace / reconstruction / hypothesis / unknown**. Source origin, review status and independent design are recorded separately. The deep documentation offers 7 reader levels.

Explore: [Research protocol](methodology/PROTOCOL.md) · [Provenance and timeline](reconstruction/provenance/README.md) · [Reading guide](docs/READING_GUIDE.md)

<a id="b15"></a>

### What is established

Reviewed public contracts: ontology integration (O-001), index coordination (O-002), scoped configured agents (O-003), software delivery plans (O-004), ontology peering (O-005). Proposed observations are available but not automatically admitted.

Explore: [Reviewed observations](docs/EVIDENCE_MAP.md#public-observations) · [Canonical public source register](evidence/source-index.json) · [Observation register with review status](evidence/observations.json)

<a id="b16"></a>

### Where the evidence ends

24 registered entries: 22 hypotheses and 2 unknown claims. For index replacement, an atomic switch, scoped dual routing and phased cutover are competing possible mechanisms, not established internals. What observation would rule each out?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas/11-worked-hypothesis-dark.svg">
  <img src="docs/atlas/11-worked-hypothesis.svg" width="100%" alt="Three candidate index cutovers; none established as the private implementation.">
</picture>

Explore: [Canonical claim registry](reconstruction/CLAIMS.json) · [Worked hypothesis C-009](reconstruction/falsification/hypothesis_cards/C-009.md)

<a id="b17"></a>

### What remains unknown

12 canonical open questions include index cutover, crash recovery, private context and agent memory, routing and conflict handling. Unknown does not mean absent or zero.

Explore: [Open questions](reconstruction/UNKNOWNS.md) · [Unknowns register and investigation leads](reconstruction/falsification/unknowns_workbook.json)

<a id="b18"></a>

## Experiment

17 replayable finite mathematical models; 40 new scientific exhibits and 13 historical figures. One original result concerns cycles of logical support after a seed is removed.

| Finite enumeration | Result |
|---|---:|
| Directed graphs | 4096 |
| Fresh + retraction comparisons | 196608 |
| Base cases | 65536 |
| Single-seed retractions | 131072 |
| Unsupported results of deliberately weakened warm restart | 17668 |

Fresh recomputation matched independent graph traversal in every enumerated comparison. These are bounded model counts, not vendor incident rates.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/retraction-dark.svg">
  <img src="docs/plates/retraction.svg" width="100%" alt="Finite seed-retraction experiment; unsupported warm results apply only to the enumerated domain.">
</picture>

Explore: [Independent model audit](research/formal-audit/README.md) · [Finite-model research results](docs/RESEARCH_RESULTS.md)

<a id="b20"></a>

## Authorship and citation

PALPATINE is independent and unaffiliated with Palantir. Cite the public handle alfareroelfarero, project title and exact Git revision consulted. No open-source licence, independent peer review or DOI is claimed.

Explore: [Release and attribution boundary](RELEASE.md) · [Public evidence and source use](evidence/README.md) · [Scientific manuscript and replication appendix](docs/monograph/README.md) · [Offline interactive research exhibition](docs/exhibition/README.md)
