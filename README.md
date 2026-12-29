<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE — sculptural decision throne, a visual metaphor for control and relationships, not a technical diagram.">
</picture>

<p align="center">
  <a href="README.ru.md">Русский</a> · <a href="docs/visual-atlas/README.md">Scientific atlas</a> · <a href="docs/EVIDENCE_MAP.md">Evidence</a>
</p>

<a id="b01"></a>

# PALPATINE — architecture research

**What can we legitimately learn about a closed architecture from public contracts?** PALPATINE is an independent investigation of Foundry, AIP and Apollo, with a separate technology-neutral reference design and bounded executable models.

- **Investigated:** 129 public-source references; 28 described logical capabilities.
- **Designed:** our own five-block reference architecture and proposed contracts.
- **Executed:** 17 bounded mathematical models and an 18-transition normal local simulation.

The three maps below separate these results. No proprietary implementation, production platform, or vendor performance is claimed.

Explore: [Edition & scope](RELEASE.md) · [Scientific manuscript](docs/monograph/README.md)

**Explore:** [Public map](#what-system-are-we-studying) · [Own design](#architecture) · [EWTAR](#ewtar-an-evidence-aware-reconstruction-method) · [Math](#experiment) · [Example](#one-example-a-workshop-running-out-of-cardboard) · [Run](#reproduce) · [Trace](#the-complete-agent-lifecycle)

<a id="b03"></a>

## What system are we studying?

### Public capability reconstruction, not physical topology

Foundry documents data, transformation, Ontology objects and actions; AIP describes configured agents and tools; Apollo documents software delivery with plans, constraints and reported state. The map shows a possible composition of **selected exact catalogue relations**, not an observed internal sequence. The next plate shows every capability in the six reconstructed groups.

**28 logical capability cards · 36 typed relations · 6 groups · 13 opaque boundaries.** Blue D = documented description only; amber H = bounded reconstruction/hypothesis; green I = illustrative; U = unknown. Public descriptions do not establish deployment or hidden implementation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-flow-dark.svg">
  <img src="docs/editorial/architecture/public-flow.svg" width="100%" alt="Selected typed public relations, not observed runtime.">
</picture>

[Full-size diagram](docs/editorial/architecture/public-flow.svg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-landscape-dark.svg">
  <img src="docs/editorial/architecture/public-landscape.svg" width="100%" alt="All 28 capabilities in six reconstructed functional groups.">
</picture>

[Full-size diagram](docs/editorial/architecture/public-landscape.svg)

<details>
<summary>All 36 typed relations (full visual register)</summary>

<picture>
 <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/interface-index-dark.svg">
 <img src="docs/editorial/architecture/interface-index.svg" width="100%" alt="Complete register of 36 relations with IDs, statuses and payload descriptions">
</picture>

[Full-size register](docs/editorial/architecture/interface-index.svg)

</details>

Explore: [All 28 capability cards](reconstruction/system/component_catalog.md) · [Payload and scope of all 36 interfaces](reconstruction/system/interface_matrix.md) · [Boundary of own design](reconstruction/system/reference_design_boundary.md)

<a id="b05"></a>

## Architecture

**Our design is separate from the public reconstruction.** Five logical blocks (Interface/Product, Knowledge, Intelligence, Execution, Control/Assurance) organize 14 design planes. A model provider receives scoped context and returns a candidate; it cannot grant authority or write canonical state. Control, evidence and ownership apply across the blocks.

Four logical read perspectives over related information are **parallel**, not four databases: resources/ownership, objects/actions, dependencies/lineage, execution/outcomes.

| Status | What exists |
|---|---|
| SPECIFIED | Independent reference design, logical APIs, 67 proposed subject contracts and seven obligation families. |
| EXECUTED LOCALLY | Finite model checks and a fixed synthetic scenario with arithmetic and a mock ledger. |
| NOT IMPLEMENTED | Full platform, LLM runtime, production storage/security, proposed V0 advisory slice. |

The five-block map is a normative design, not the physical topology of Palantir or a deployed service.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/reference-design-dark.svg">
  <img src="docs/editorial/architecture/reference-design.svg" width="100%" alt="Independent reference architecture: five blocks, control and external boundaries.">
</picture>

[Full-size diagram](docs/editorial/architecture/reference-design.svg)

Explore: [Five blocks and 14 planes](ARCHITECTURE.md) · [Proposed contracts](specs/README.md) · [V0 profile (not implemented)](architecture/implementation/v0-profile.md)

<a id="b14"></a>

## EWTAR: an evidence-aware reconstruction method

**EWTAR — Evidence-Weighted Temporal Architectural Reconstruction.** A proposed formal protocol: record the public statement, scope, source root and time; distinguish competing explanations; ask which observation would discriminate between them. Weight is qualitative and scoped, not a probability or a percentage of confidence.

519 provenance records and 526 directed relations track the research, not a runtime network. A model result is an independent artefact, not evidence of a vendor mechanism.

| Exploratory Marquez control | Ordinary reading | EWTAR |
|---|---:|---:|
| Correct on 20 known-key items | 14 | 14 |
| Wrong | 0 | 0 |
| Abstained on known keys | 6 | 6 |
| Unresolved key outside correctness | 1 | 1 |

The two approaches gave identical answers. The test was packet-constrained and not blind, no live OSS runtime trial, no measured advantage or statistical equivalence.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/evidence-dark.svg">
  <img src="docs/editorial/figures/evidence.svg" width="100%" alt="Separate evidence and own-design model tracks, five epistemic kinds.">
</picture>

Explore: [Formal specification](methodology/EWTAR_SPEC.md) · [Control report](methodology/benchmark-control/benchmark_report.md)

<a id="b02"></a>

## Research scope

**129 source pointers · 112 scoped observations · 5 reviewed · 107 proposed.** The original index contained 126 pointers. 120 of 129 share a conservative vendor root; reviewed descriptions are not independent confirmations of mechanisms.

The historical cutoff is 2026-08-23; the later public review is dated 2026-12-27, not proof of deployment at the cutoff. Five epistemic kinds are distinct from origin and review status. The deep documentation offers 7 reader levels.

Explore: [Research protocol](methodology/PROTOCOL.md) · [Provenance and timeline](reconstruction/provenance/README.md) · [Reading guide](docs/READING_GUIDE.md)

<a id="b15"></a>

### What is established

Reviewed public contracts: ontology integration (O-001), index coordination (O-002), scoped configured agents (O-003), software delivery plans (O-004), ontology peering (O-005). Proposed observations are available but not automatically admitted.

Explore: [Reviewed observations](docs/EVIDENCE_MAP.md#public-observations) · [Canonical public source register](evidence/source-index.json) · [Observation register with review status](evidence/observations.json)

<a id="b16"></a>

### Where the evidence ends

24 registered entries: 22 hypotheses and 2 unknown claims. Example C-009: S-103 / O-002 describes coordination of indexing; atomic visibility, reader-dependent dual routing and phased cutover are possible overlapping explanations. Coexistence alone does not distinguish them. A version-scoped reader-visibility and failure contract could discriminate. The current hypothesis remains unconfirmed.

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

<a id="b06"></a>

## The complete agent lifecycle

This is the **normal 18-transition trace of the fixed local simulation**, not an implemented general agent lifecycle. Transitions 6–9 are trace labels; no ontology engine/context compiler is running.

| Phase | From input to result |
|---|---|
| Read | T01 Receive intent → T02 check purpose/access → T03 read fixtures → T04 retain versions → T05 validate units and completeness. |
| Trace | T06 link objects (label) → T07 view label → T08 query label → T09 local context label. |
| Compare | T10 calculate → T11 fixed alternatives → T12 simulate → T13 propose a conditional variant. |
| Authorize | T14 separate fictional reviewer → T15 record mock intent. |
| Verify | T16 mock matching receipt or bounded authorized reconciliation; unresolved UNKNOWN stops → T17 evaluation trace label → T18 branch-local synthetic conclusion only. |

No real supplier, LLM invocation or canonical memory write. Missing or denied receipts may stop a run before the normal 18 transitions.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/architecture-dark.svg">
  <img src="docs/editorial/figures/architecture.svg" width="100%" alt="Six phases of the normal 18-transition synthetic trace, separate software delivery loop.">
</picture>

<details>
<summary>Historical maintenance illustration — not the current case</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/map-dark.svg">
  <img src="docs/plates/map.svg" width="100%" alt="Historic illustrative maintenance schematic; not an actual Palantir workflow.">
</picture>

</details>

Explore: [Exact executable subset](docs/agent-lifecycle/executable_subset.json) · [Full trace and negative paths](docs/agent-lifecycle/agent_lifecycle.md) · [Recorded mock acceptance cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json)

## Own-design contracts (specifications)

<a id="b07"></a>

### Memory and context

**Session ≠ execution log ≠ knowledge.** Separate current task state, versioned context, receipts and durable admission. Private general agent memory remains unknown.

Explore: [What memory remains unknown](docs/visual-atlas/memory.md#m01) · [Own procedural-memory design](architecture/data/execution-procedural-memory.md)

<a id="b08"></a>

### Ontology: giving data meaning

In the synthetic fixture the plant, stock, order, demand and branch are related objects. Their links in the local trace illustrate the proposed ontology. The query view is not the source of truth; private storage and global transaction guarantees remain unestablished.

Explore: [Own ontology engine design](architecture/semantic/ontology-engine.md) · [Reviewed ontology observation](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>

### Intelligence: from context to options

A permitted context becomes a conditional plan: forecast, simulate alternatives, compare and propose. The local demo uses deterministic arithmetic, not an actual LLM or private routing algorithm.

Explore: [Own agent runtime design](architecture/intelligence/agent-runtime.md) · [Own planner design](architecture/intelligence/active-intelligence-planner.md)

<a id="b10"></a>

### Execution: from proposal to receipt

Proposal, permission, mock intent and receipt are separate records. Missing receipts allow at most two scoped local status probes, not a repeat dispatch. If unresolved, stop; no external exactly-once guarantee.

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

In the proposed design the agent cannot authorize itself; the mock uses a separate fictional reviewer. Denial, stale approval and uncertain receipt stop the chain. **31/31 local mock cases passed**; this is not production security certification.

Explore: [Security and policy boundaries](docs/visual-atlas/security.md) · [Own trust boundaries](architecture/core/trust-boundaries.md)

<a id="b20"></a>

## Authorship and citation

PALPATINE is independent and unaffiliated with Palantir. Cite the public handle alfareroelfarero, project title and exact Git revision consulted. No open-source licence, independent peer review or DOI is claimed.

Explore: [Release and attribution boundary](RELEASE.md) · [Public evidence and source use](evidence/README.md) · [Scientific manuscript and replication appendix](docs/monograph/README.md) · [Offline interactive research exhibition](docs/exhibition/README.md)
