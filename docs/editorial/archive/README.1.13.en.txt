<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/cover-dark.svg">
  <img src="docs/plates/cover.svg" width="100%" alt="Palpatine. Reconstructing the architecture of Palantir Foundry, AIP and Apollo.">
</picture>

<p align="center">
  <a href="README.ru.md">Русский</a> · <a href="docs/ATLAS.md">Architecture atlas</a> · <a href="docs/EVIDENCE_MAP.md">Evidence map</a> · <a href="#experiment">Experiment</a> · <a href="#reproduce">Reproduce</a>
</p>

**PALPATINE** studies Palantir's public descriptions of Foundry, AIP and Apollo, then separates what we found, what we infer, and what we designed independently. It is not a clone or proof of private internals.

**One fictional case:** a packaging workshop may run out of cardboard after 72 hours. [Follow the entire 18-step story](docs/reader-paths/scenario.md) or [choose your reading level](docs/reader-paths/reader_journeys.md). All case records and outcomes are synthetic.

[**Follow the agent lifecycle**](docs/agent-lifecycle/agent_lifecycle.md): intent → scoped access → validated context → options → separate simulated review → mock receipt or unknown → conditional knowledge. The local example exercises a synthetic chain, not a working vendor system. A request, approval and receipt are distinct; an unknown receipt is never silently treated as failure or re-applied.

[**13 diagrams**](docs/ATLAS.md) · [**5 reviewed + 107 proposed observations**](docs/EVIDENCE_MAP.md#public-observations) · [**22 hypotheses**](docs/EVIDENCE_MAP.md#hypotheses) · [**12 open questions**](reconstruction/UNKNOWNS.md)

[**Provenance graph and timeline**](reconstruction/provenance/README.md)

[**System decomposition and interface matrix**](reconstruction/system/README.md)

[**Hypothesis cards and scoped falsification results**](reconstruction/falsification/README.md)

[**EWTAR external control comparison — exploratory results**](methodology/benchmark-control/README.md)


[**Scientific atlas · 40 figures / 10 categories**](docs/visual-atlas/README.md) · [General architecture and evidence labels](docs/visual-atlas/general.md#g01)

## Architecture

Read the [seven levels](docs/reader-paths/reader_journeys.md): evidence → reconstruction → independent design. [CARTON-DEMO](docs/reader-paths/scenario.md) shows the whole illustrative chain: inputs, forecast, separate review, simulated receipt, updated conditional knowledge.

<details>
<summary>Historical illustrative example: maintenance (not the current reading route)</summary>

A pump starts running hot. Which sensor reported the change? Which pump does it belong to? Who can open a work order? Each question calls for a different view of the same event.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/map-dark.svg">
  <img src="docs/plates/map.svg" width="100%" alt="Illustrative workflow from a rising pump temperature to a reviewed maintenance order. Apollo coordinates software delivery separately.">
</picture>

This fictional example separates the operational loop from the software delivery loop. The diagram combines [documented Ontology concepts](docs/EVIDENCE_MAP.md#o-001), [agent permissions](docs/EVIDENCE_MAP.md#o-003) and [Apollo’s Hub and Spoke model](docs/EVIDENCE_MAP.md#o-004). The sequence is our proposed explanation.

| View | What it tells you | Explore |
|---|---|---|
| Resources | Who owns the asset and who can use it | [Four graphs](docs/ATLAS.md#02--four-graphs) |
| Operations | How equipment, readings and work orders relate | [Ontology](docs/ATLAS.md#04--ontology) |
| Dependencies | How the reading reached the object | [OSv2 and Funnel](docs/ATLAS.md#05--osv2-and-funnel) |
| Execution | Who proposed, approved and recorded the action | [Agents](docs/ATLAS.md#06--agent-and-decision) · [Authority](docs/ATLAS.md#09--authority) |

</details>

## Where the evidence ends

**How does an index switch versions while readers still use it?** Palantir [documents the role of Funnel](https://www.palantir.com/docs/foundry/object-indexing/overview) in coordinating indexing pipelines. That leaves several ways to move readers to a replacement index.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas/11-worked-hypothesis-dark.svg">
  <img src="docs/atlas/11-worked-hypothesis.svg" width="100%" alt="Three candidate cutovers and the public evidence needed to distinguish them.">
</picture>

[Inspect C-009](docs/EVIDENCE_MAP.md#c-009) to see the prediction, competing explanations and evidence that would rule the hypothesis out. The [EWTAR method](methodology/README.md) ([formal specification](methodology/EWTAR_SPEC.md)) uses this sequence throughout the investigation. It records source dates and shared origins so that multiple retellings of one observation count only once.

## Experiment

**What if grounded support disappears?** In a toy example, one eligible seed supports A, A supports B and B supports A. Starting from the previous answer can keep both conclusions alive after their only seed is removed. This illustrates a support-cycle problem; the experiment removes literals, not source documents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/retraction-dark.svg">
  <img src="docs/plates/retraction.svg" width="100%" alt="Warm restart retained false support in 13.48 percent of the finite retraction cases. Recomputing from scratch matched traversal.">
</picture>

The [four-literal model](research/unified-core-epistemic-model.mjs) enumerates 4,096 directed graphs. The deliberately weakened warm restart retained false support in **17,668 of 131,072** single-seed retractions (one eligible literal removed). Recomputing from empty support matched independent graph traversal in all 196,608 comparisons, including 65,536 baseline cases. The rate applies only to this finite test space.

[Recorded output](evidence/model-replay-local.json) · [Mathematical assumptions](research/FOUNDATIONS.md) · [All 17 models](research/README.md)

[**17-model mathematical audit and independent checks**](research/formal-audit/README.md)

## Reproduce

Run the experiment locally with Node.js. The recorded environment used Node 24.24.0. No third-party packages or platform credentials are required.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
node research/unified-core-epistemic-model.mjs
```

Look for `cyclicFalseSupport` and the first counterexample under `witness`. The two relevant bitmasks are `correct = 0` and `warm = 3`.

<details>
<summary>Run the full suite and check the publication</summary>

The validated local environment used Python 3.12.16 and Node 24.24.0, with jsonschema 4.26.0 for schema checks. See [the repository engineering guide](docs/repo-engineering/README.md) for the full local validation command, prerequisites and release lock. No GitHub CI execution is implied.

```sh
node research/unified-core-run-suite.mjs
python3 scripts/validate-investigation.py
python3 scripts/test-investigation-guards.py
python3 scripts/validate-atlas.py
python3 scripts/validate_all.py --log /tmp/palpatine-test-log.json
```

[Reproduction notes](research/REPRODUCTION.md) · [Figure sources](scripts/plates.mjs) · [Method protocol](methodology/PROTOCOL.md)

</details>

## Research scope

The historical reconstruction covers **23 August 2026**. All [126 original public pointers](evidence/source-index.json) were classified on **27 December 2026**: 109 relevant direct/connector reads, 9 relevant indexed excerpts, 4 contextual and 4 restricted records. Three new public sources and 107 proposed observations complement the five reviewed observations; none establishes a private implementation. The [claim register](docs/EVIDENCE_MAP.md#hypotheses) contains 22 hypotheses and two entries marked unknown. The [open questions](reconstruction/UNKNOWNS.md) track 12 broader gaps.

Palpatine is independent of Palantir Technologies. Its [reference architecture](ARCHITECTURE.md), [contracts](specs/README.md) and mathematical results describe our own design. Private materials and vendor source code are outside this publication. No open-source license has been assigned.

[Reading guide](docs/READING_GUIDE.md) · [Glossary](docs/GLOSSARY.md) · [Repository map](docs/REPOSITORY_MAP.md) · [Contribute evidence](CONTRIBUTING.md) · [Release notes](RELEASE.md)
