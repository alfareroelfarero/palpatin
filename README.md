<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE. A sculptural throne framed by radial passages.">
</picture>

<p align="center">
  <a href="README.ru.md">Русский</a> · <a href="#reproduce">Run demo</a> · <a href="#what-the-palantir-documentation-establishes">Palantir map</a> · <a href="#architecture">Architecture</a> · <a href="#experiment">Experiment</a> · <a href="#research-scope">Evidence</a>
</p>

<a id="b01"></a>
<a id="palpatine--architecture-research"></a>

# From proposal to confirmed action

**PALPATINE is an independent study of how AI agents turn data into authorized actions.** We mapped 28 capabilities and 36 relationships in the public documentation for Palantir Foundry, AIP and Apollo.

Our reference design separates what an agent proposes, what a reviewer approves and what a tool confirms. **What happens when the tool acts but its reply never arrives?** Reproduce this failure in the local simulator. You can also run 17 mathematical models. The full architecture remains a specification.

[Research manuscript](docs/monograph/README.md) · [Visual atlas](docs/visual-atlas/README.md) · [Source register](docs/EVIDENCE_MAP.md)

<a id="b19"></a>

## Reproduce

In this demo, a workshop compares two delivery schedules for a single order of cardboard. You need Python 3.12 and the standard library. After cloning, the demo runs offline without an API key, database or language model.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
python3 scripts/quickstart.py
```

```text
WAIT  | h72:   0 | h96: 960 | unmet: 240
SPLIT | h72: 480 | h96: 720 | unmet: 0
```

The two result rows show stock at hours 72 and 96 and cumulative unmet demand. For an interactive walkthrough, open `docs/exhibition/index.html` locally.

[Demo source](scripts/quickstart.py) · [Offline HTML](docs/exhibition/index.html)

<a id="b04"></a>
<a id="one-example-a-workshop-running-out-of-cardboard"></a>

### How can a full warehouse hide a shortage?

A workshop has 720 sheets and uses 10 per hour. A delivery of 960 sheets slips from hour 48 to hour 96. Should the workshop wait or ask for half on time?

**WAIT** leaves the workshop without cardboard at hour 72. The late delivery leaves 960 sheets on hand, yet 240 sheets of demand went unmet during the gap. A delivery cannot undo lost production time.

**SPLIT** assumes 480 sheets arrive at each of the two dates. That covers all demand with the same order quantity. The simulator makes no prediction about supplier availability or cost.

<details>
<summary>Compare inventory over time</summary>

<a href="docs/editorial/figures/decision.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/decision-dark.svg">
  <img src="docs/editorial/figures/decision.svg" width="100%" alt="WAIT runs out at hour 72. SPLIT has 480 sheets left at that point.">
</picture></a>

[Scenario](docs/reader-paths/scenario.md) · [Inputs and checkpoints](docs/reader-paths/scenario_fixtures.json)

</details>

<a id="b06"></a>
<a id="the-complete-agent-lifecycle"></a>

### What if the receipt gets lost?

The simulator proposes SPLIT. The tool updates only an in-memory simulation. A fictional reviewer can reject it before the tool runs. Once the tool has acted, losing its receipt leaves two possibilities. A status check can recover the receipt, or the run can end with the outcome still unknown. **The simulator never sends the action again to recover a missing receipt.**

<a href="docs/editorial/figures/receipts.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/receipts-dark.svg">
  <img src="docs/editorial/figures/receipts.svg" width="100%" alt="Review denied, zero calls. Lost receipt, one call and one lookup. Interrupted after commit, one call and no confirmed outcome.">
</picture></a>

<details>
<summary>Replay the normal run and three failure cases</summary>

```sh
python3 scripts/quickstart.py --json
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault deny_review
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault lost_receipt
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault abort_after_commit
```

Compare `state`, `mock_tool_attempts` and `reconcile_probes`. With `lost_receipt` the run ends in `COMPLETED` after one lookup. With `abort_after_commit` the mock records one effect, but the caller sees `UNKNOWN_RECEIPT` and `local_knowledge` stays empty.

</details>

<details>
<summary>Follow all 18 steps of the normal run</summary>

| Phase | Normal path through the simulator |
|---|---|
| Input | T01 Ask about supply → T02 check access → T03 read five records → T04 retain both delivery dates → T05 validate quantities and units. |
| Context | T06 link objects → T07 derive a view → T08 read the snapshot → T09 prepare context. These four labels illustrate the design. There is no live ontology engine or model call. |
| Proposal | T10 calculate time to depletion → T11 select the two schedules → T12 compare them → T13 propose SPLIT conditionally. |
| Approval | T14 bind approval to this snapshot and proposal → T15 record intent in memory. |
| Outcome | T16 verify the mock receipt → T17 compare it with the forecast → T18 keep the conclusion in this run only. |

<a href="docs/editorial/figures/architecture.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/architecture-dark.svg">
  <img src="docs/editorial/figures/architecture.svg" width="100%" alt="The normal simulated path from request to verified local result.">
</picture></a>

[Simulator](docs/agent-lifecycle/scenario_simulator/simulate.py) · [Implemented limits](docs/agent-lifecycle/executable_subset.json) · [All transitions](docs/agent-lifecycle/agent_lifecycle.md) · [Recorded cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json)

</details>

<a id="b03"></a>
<a id="what-system-are-we-studying"></a>

## What the Palantir documentation establishes

Foundry connects datasets to business objects and actions. AIP lets an assistant use configured tools. Apollo manages software delivery on a separate path. The map shows how these capabilities **could** fit together.

Follow the second row from right to left. **I08** links an object query to the assistant. That route is a hypothesis. **I10** links the assistant to a configured tool. The documentation describes that interface. Knowing how the tool is called leaves the source of its context open.

<a href="docs/editorial/architecture/public-flow.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-flow-dark.svg">
  <img src="docs/editorial/architecture/public-flow.svg" width="100%" alt="A possible path from data ingestion through object queries to tools and actions. Apollo delivery is separate.">
</picture></a>

[Capability catalogue](reconstruction/system/component_catalog.md) · [Interface matrix](reconstruction/system/interface_matrix.md) · [Design boundary](reconstruction/system/reference_design_boundary.md)

<details>
<summary>Explore all capabilities and relationships</summary>

<a href="docs/editorial/architecture/public-landscape.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-landscape-dark.svg">
  <img src="docs/editorial/architecture/public-landscape.svg" width="100%" alt="All 28 capabilities grouped by function.">
</picture></a>

<a href="docs/editorial/architecture/interface-index.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/interface-index-dark.svg">
  <img src="docs/editorial/architecture/interface-index.svg" width="100%" alt="The 36 relationships with identifiers, status and payload.">
</picture></a>

</details>

<a id="b05"></a>

## Architecture

Five logical blocks share responsibility for a decision in our design. **Interface** receives the question. **Knowledge** supplies a versioned view of the order. **Intelligence** compares schedules. **Execution** records the intent and checks the receipt. **Control** enforces permissions and audit rules throughout.

An external model can suggest a schedule. It cannot grant itself permission or change the order directly. The full platform, including the proposed V0 advisory service, remains unimplemented.

<a href="docs/editorial/architecture/reference-design.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/reference-design-dark.svg">
  <img src="docs/editorial/architecture/reference-design.svg" width="100%" alt="Control spans interface, knowledge, intelligence and execution. Only verified outcomes feed back into knowledge.">
</picture></a>

[Design specification (RU)](ARCHITECTURE.md) · [Contracts](specs/README.md) · [Proposed V0](architecture/implementation/v0-profile.md)

<details>
<summary>Seven design decisions, from memory to permissions</summary>

<a id="b07"></a>
<a id="memory-and-context"></a>

### Memory

A session holds the current question. A log records attempts. A separate admission rule determines which verified outcomes may inform future decisions.

[What memory remains unknown](docs/visual-atlas/memory.md#m01) · [Own procedural-memory design](architecture/data/execution-procedural-memory.md)

<a id="b08"></a>
<a id="ontology-giving-data-meaning"></a>

### Ontology

The original promise and the delay notice refer to the same order. Keeping both versions explains why a plan changed without counting the order twice.

[Own ontology engine design](architecture/semantic/ontology-engine.md) · [Reviewed ontology observation](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>
<a id="intelligence-from-context-to-options"></a>

### Planning

The planner compares options using only permitted context. In the demo both schedules are fixed and arithmetic determines the forecast.

[Own agent runtime design](architecture/intelligence/agent-runtime.md) · [Own planner design](architecture/intelligence/active-intelligence-planner.md)

<a id="b10"></a>
<a id="execution-from-proposal-to-receipt"></a>

### Execution

The demo allows at most two authorized status queries after a lost receipt. An unresolved result stops the run. This local rule cannot guarantee exactly-once delivery to an external system.

[Unknown receipt is not failure](docs/visual-atlas/agent.md#a05) · [Local mock tool contracts](docs/agent-lifecycle/tool_contracts.json)

<a id="b11"></a>
<a id="feedback-outcomes-become-bounded-knowledge"></a>

### Feedback

Only a verified, visible receipt permits the simulated conclusion. Revoking visibility blocks the append. No run updates a persistent knowledge base.

[Own feedback-loop design](architecture/assurance/feedback-loops.md) · [Memory admission boundary](docs/visual-atlas/memory.md#m03)

<a id="b12"></a>
<a id="infrastructure-a-separate-delivery-loop"></a>

### Software delivery

A software deployment and a change to an order have different owners and receipts. Apollo documentation describes rollout plans and constraints. The private rollback algorithm remains unknown.

[Software delivery versus business action](docs/visual-atlas/infrastructure.md#i01) · [Reviewed Apollo observation](docs/EVIDENCE_MAP.md#o-004)

<a id="b13"></a>
<a id="safety-and-authority"></a>

### Authority

The mock reviewer approves one proposal against a specific snapshot. Revocation or stale approval blocks dispatch. The local acceptance suite passed 31 of 31 cases within the simulator.

[Security and policy boundaries](docs/visual-atlas/security.md) · [Own trust boundaries](architecture/core/trust-boundaries.md)

</details>

<a id="b18"></a>

## Experiment

**Can a system keep believing something after its only source disappears?** Suppose A supports B and B supports A. Remove the only external reason to believe A. Starting from the previous result can keep both alive. Recomputing from the remaining sources drops both.

We enumerated 4096 directed graphs on four vertices without self-loops. After 131072 single-source removals, the deliberately weakened restart retained unsupported conclusions in **17668 cases**. Fresh computation agreed with independent graph traversal in all 196608 checks, including 65536 initial cases.

These counts describe the finite model. They do not estimate how often a deployed system fails.

```sh
node research/unified-core-epistemic-model.mjs
```

[Model source](research/unified-core-epistemic-model.mjs) · [Independent recount](research/formal-audit/README.md) · [All model results](docs/RESEARCH_RESULTS.md)

<details>
<summary>Inspect the graph and reproduce all checks</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/retraction-dark.svg">
  <img src="docs/plates/retraction.svg" width="100%" alt="Finite experiment on circular support after removing a seed.">
</picture>

Tested with Python 3.12.16 and Node.js 24.24.0. The suite uses Node alone. The full audit also needs jsonschema 4.26.0. In a virtual environment, choose a new log path outside the repository for each run.

```sh
node research/unified-core-run-suite.mjs
python3 -m pip install -r methodology/validator_tests/requirements.txt
python3 scripts/validate_all.py --log ../palpatine-check.json
```

[Verification guide](docs/repo-engineering/README.md) · [Reproduction notes](research/REPRODUCTION.md)

</details>

<a id="b02"></a>

## Research scope

The register links 129 sources to 112 observations. Reviewers checked 5 against the published material. The other 107 await review. Palantir accounts for 120 references, so counting links overstates the number of independent sources.

The hypotheses cover the period through 2026-08-23. The later document review on 2026-12-27 cannot establish what was deployed at the earlier date.

[Research protocol](methodology/PROTOCOL.md) · [Provenance and dates](reconstruction/provenance/README.md)

<a id="b16"></a>

### Where the evidence ends

**Do all readers see a replacement index at the same instant?** Source S-103 describes indexing coordination (O-002). Both an atomic switch and a phased rollout could explain the public description. To distinguish them, we need a guarantee about which version each reader sees during a switch or a failure. Claim C-009 remains a hypothesis.

[Read O-002](docs/EVIDENCE_MAP.md#o-002) · [Test C-009](reconstruction/falsification/hypothesis_cards/C-009.md)

<details>
<summary>Reviewed observations, open questions and the EWTAR comparison</summary>

<a id="b15"></a>

### What is established

The five reviewed descriptions cover ontology integration (O-001), index coordination (O-002), configured agents (O-003), software delivery plans (O-004) and ontology peering (O-005).

[Reviewed sources](docs/EVIDENCE_MAP.md#public-observations) · [Source index](evidence/source-index.json) · [Observation status](evidence/observations.json)

<a id="b17"></a>

### What remains unknown

The 24 registered claims comprise 22 hypotheses and 2 entries marked UNKNOWN. A separate list tracks 12 open questions, including crash recovery and private agent memory.

[Claim register](reconstruction/CLAIMS.json) · [Open questions](reconstruction/UNKNOWNS.md)

<a id="b14"></a>
<a id="ewtar-an-evidence-aware-reconstruction-method"></a>

### How EWTAR evaluates evidence

**Evidence-Weighted Temporal Architectural Reconstruction** records who described a capability, when it applied, which competing explanations remain possible and what evidence would distinguish them. Weights express qualitative judgments.

In the exploratory Marquez control, ordinary reading and EWTAR gave identical answers. Each got 14 of 20 known items right, abstained on 6 and made no errors. The remaining item had no resolved answer. The comparison used a fixed document set and was unblinded. It establishes neither an advantage nor statistical equivalence.

[Method](methodology/EWTAR_SPEC.md) · [Marquez control](methodology/benchmark-control/benchmark_report.md)

<a href="docs/editorial/figures/evidence.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/evidence-dark.svg">
  <img src="docs/editorial/figures/evidence.svg" width="100%" alt="Public evidence and independent models answer different questions.">
</picture></a>

</details>

Earlier maintenance example · [Light](docs/plates/map.svg) · [Dark](docs/plates/map-dark.svg)

<a id="b20"></a>

## Authorship and citation

PALPATINE is independent of Palantir Technologies. To cite this work, use **alfareroelfarero, PALPATINE**, the Git commit you consulted and a link to the relevant artifact. The repository has no assigned open-source license. The manuscript has no assigned DOI or confirmed independent peer review.

[Edition](RELEASE.md) · [Reading guide](docs/READING_GUIDE.md) · [Glossary](docs/GLOSSARY.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
