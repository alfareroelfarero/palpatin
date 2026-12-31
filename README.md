<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="docs/plates/palpatine-banner-light.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE. A sculptural throne in a radial gallery.">
</picture>

<a id="b01"></a>
<a id="palpatine--architecture-research"></a>
<a id="how-does-an-ai-agent-know-what-actually-happened"></a>
<a id="palpatine"></a>
<a id="inside-palantirs-public-architecture"></a>
<a id="how-does-an-agent-verify-an-outcome"></a>

# PALPATINE — Architecture Atlas

**PALPATINE** studies documented public capabilities of Palantir Foundry, AIP and Apollo. It separates evidence, an independent reference design, and local executable models.

**[Run the example](#b19) · [Explore 8 sections](#repository-navigation) · [Русский](README.ru.md)**

[Public evidence](#chapter-01) · [Reader guide (7 routes)](docs/READING_GUIDE.md) · [Offline exhibition](docs/exhibition/README.md)

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/results-map-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/results-map-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/results-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/results-map.svg">
  <img src="docs/editorial/guide/en/results-map.svg" width="100%" alt="Three separate results: 28 public capabilities and 36 logical relationships; 67 proposed contracts; 17 finite models and a new local simulator. Editorial composition; not a dependency or deployment diagram.">
</picture>

SVG: [light](docs/editorial/guide/en/results-map.svg) · [dark](docs/editorial/guide/en/results-map-dark.svg).

[Public map](#b03) · [Proposed contracts](specs/README.md) · [Finite experiments](#b18)

![Edition 2.9; Python 3.12.16; Node.js 24.24.0](docs/editorial/guide/atlas-badges.svg) · [![Main branch CI](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml) · Public main status; not a candidate test.

> [!IMPORTANT]
> This is a public-document investigation and an independent civilian design with executable finite models. It is not Palantir's source code, a deployed platform or proof of its closed architecture. No open-source license is assigned. [Rights and provenance](docs/repo-engineering/release_checklist.md#rights-and-provenance-boundary--права-на-материалы).

<a id="repository-navigation"></a>

**Repository navigation · 8 sections**

- **Find your way through the atlas** — [00 · `docs/`](docs/README.md)  
  Reader routes, figures and the complete documentation hub.
- **Study the public evidence** — [01 · `evidence/`](evidence/README.md) · [02 · `reconstruction/`](reconstruction/README.md) · [03 · `methodology/`](methodology/README.md)  
  Source records, bounded public map, evidence rules.
- **Inspect the proposed design** — [04 · `architecture/`](architecture/README.md) · [05 · `specs/`](specs/README.md)  
  Architecture and its normative contracts.
- **Run and verify** — [06 · `research/`](research/README.md) · [07 · `scripts/`](scripts/README.md)  
  Finite models, simulator and checks.

[Complete file map](docs/REPOSITORY_MAP.md) · [Choose a reader path](docs/READING_GUIDE.md)

**Reading order**

1. [Public research](#chapter-01) — What the documents establish, what remains an inference.
2. [Evidence and method](#chapter-02) — How EWTAR evaluates alternatives, uncertainty and withdrawal.
3. [Independent architecture](#chapter-03) — Responsibilities, ownership, contracts and technology boundaries.
4. [Executable example](#chapter-04) — Run a local decision from alternatives through authorization to receipt.
5. [Experimental results](#chapter-05) — Seventeen finite models, their exact outcomes and limits.
6. [Reproduce and review](#chapter-06) — Verify claims, rerun checks, inspect sources and cite the exact edition.

<a id="chapter-01"></a>

## 01 / Public research

What the documents establish, what remains an inference.

<a id="b02"></a>

### Research scope

The [source register](evidence/source-index.json) links **129 source pointers** to [112 observations](evidence/observations.json): 5 reviewed, 107 awaiting review. 120 pointers have one publisher root (Palantir), so a link count is not a count of independent sources. The [provenance graph](reconstruction/provenance/evidence_graph.json) contains 519 records and 526 relations. A separate later overlay has 13 documentary observations from 12 public pages.

The hypotheses cover the period through 2026-08-23. The later document review on 2026-12-27 cannot establish what was deployed at the earlier date.

[Research protocol](methodology/PROTOCOL.md) · [Provenance and dates](reconstruction/provenance/README.md)

The public map covers **28 capabilities and 36 relationships**. We also built **17 executable models** to study timing, permissions and memory in our own design.

<a id="b15"></a>

#### What is established

The five reviewed descriptions cover ontology integration (O-001), index coordination (O-002), configured agents (O-003), software delivery plans (O-004) and ontology peering (O-005).

[Reviewed sources](docs/EVIDENCE_MAP.md#public-observations) · [Source index](evidence/source-index.json) · [Observation status](evidence/observations.json)

<a id="b16"></a>

#### Where the evidence ends

**Do all readers see a replacement index at the same instant?** Source S-103 describes indexing coordination (O-002). Both an atomic switch and a phased rollout could explain the public description. To distinguish them, we need a guarantee about which version each reader sees during a switch or a failure. Claim C-009 remains a hypothesis.

[Read O-002](docs/EVIDENCE_MAP.md#o-002) · [Test C-009](reconstruction/falsification/hypothesis_cards/C-009.md)

<a id="b17"></a>

#### What remains unknown

The 24 registered claims comprise 22 hypotheses and 2 entries marked UNKNOWN. A separate list tracks 12 open questions, including crash recovery and private agent memory.

[Claim register](reconstruction/CLAIMS.json) · [Open questions](reconstruction/UNKNOWNS.md)

#### The five epistemic levels

Levels identify **the kind of knowledge**, not points on a confidence scale. Evidence access, review status, scope and origin are separate; an observation about a document is not a fact about deployed code.

| Kind | What it establishes |
|---|---|
| `FACT` · fact | The exact bounded statement directly established by an admitted primary artifact. |
| `INDIRECT_TRACE` · indirect evidence | An observed trace whose connection to a mechanism remains uncertain. |
| `RECONSTRUCTION` · logical reconstruction | One explanation consistent with the evidence under explicit assumptions. |
| `HYPOTHESIS` · hypothesis | A testable candidate, not itself evidence. |
| `UNKNOWN` · unknown | A missing discriminator; not evidence of absence. |

Own design (`OWN_DESIGN`) and finite model results (`MODEL_RESULT`) have separate origins. [Full epistemic specification](methodology/EWTAR_SPEC.md).

<a id="b03"></a>
<a id="what-system-are-we-studying"></a>
<a id="what-the-palantir-documentation-establishes"></a>
<a id="how-to-read-the-map"></a>

### How Foundry, AIP and Apollo fit together

**Foundry** gives records business meaning. A spreadsheet row and a late delivery notice may describe one order. An ontology defines the object, its properties, relationships and available actions. **AIP** can expose configured tools to an assistant working with those objects. **Apollo** manages software delivery across environments.

Think about two different changes. Moving a delivery from hour 48 to hour 96 changes the business plan. Deploying a new version of the scheduling application changes the software. Each has a different owner, approval and outcome.

Follow the numbered connections from the connector to the action. A dashed line marks a hypothesis. Use the connection number to find the corresponding row in the interface matrix.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/public-flow-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/public-flow-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/public-flow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/public-flow.svg">
  <img src="docs/editorial/guide/en/public-flow.svg" width="100%" alt="One possible path from records through queries to actions. Software delivery is separate.">
</picture>

SVG: [light](docs/editorial/guide/en/public-flow.svg) · [dark](docs/editorial/guide/en/public-flow-dark.svg).

[Capability catalogue](reconstruction/system/component_catalog.md) · [Interface matrix](reconstruction/system/interface_matrix.md) · [Design boundary](reconstruction/system/reference_design_boundary.md)

#### Where does the assistant get its context?

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/interfaces-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/interfaces-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/interfaces-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/interfaces.svg">
  <img src="docs/editorial/guide/en/interfaces.svg" width="100%" alt="An object query feeding the assistant is hypothetical. Tool configuration is described.">
</picture>

SVG: [light](docs/editorial/guide/en/interfaces.svg) · [dark](docs/editorial/guide/en/interfaces-dark.svg).

**I08 is a hypothesis.** Object query results could supply the assistant’s context. **I10 is a description.** The assistant can use a configured tool. Both cite O-003 (reviewed) and O-063 (pending). Only the second relationship follows from the documented tool configuration.

| Relationship | Total | At least one observation reviewed | All pending |
|---|---:|---:|---:|
| Description | 18 | 6 | 12 |
| Hypothesis | 12 | 7 | 5 |
| Illustration | 5 | 2 | 3 |
| Unknown | 1 | 1 | 0 |

A review can establish background alone. For instance, **I22** remains open because the Apollo documentation leaves a direct interface between the release workflow and Hub–Spoke unverified.

**[Trace all 36 relationships to sources](docs/atlas-v2/relations.md)** · [O-003](docs/EVIDENCE_MAP.md#o-003) · [O-063](docs/EVIDENCE_MAP.md#o-063) · [Apollo](docs/EVIDENCE_MAP.md#o-004)

#### 28 capabilities in six groups

Start with a question. Each link opens a component card with inputs, outputs, a possible failure and evidence that could change the interpretation. A card names a logical capability. Several may share an implementation.

**Data & computation** — How do records enter the system?

[Connectors](reconstruction/system/component_catalog.md#v01--data-connectivity) · [Datasets](reconstruction/system/component_catalog.md#v02--dataset-abstraction) · [Pipelines](reconstruction/system/component_catalog.md#v03--pipeline-computation) · [Stream contracts](reconstruction/system/component_catalog.md#v08--stream-data-contract) · [Compute allocation](reconstruction/system/component_catalog.md#v09--compute-resource-allocation) · [Transport interfaces](reconstruction/system/component_catalog.md#v24--public-transport-librariesinterfaces)

**Ontology** — How do two dates refer to one order?

[Schema & metadata](reconstruction/system/component_catalog.md#v04--ontology-language-and-metadata) · [Index coordination](reconstruction/system/component_catalog.md#v05--object-data-indexing-orchestration) · [Object queries](reconstruction/system/component_catalog.md#v06--object-query-interface) · [Object actions](reconstruction/system/component_catalog.md#v07--ontology-actions-interface) · [Backend generation](reconstruction/system/component_catalog.md#v22--object-backend-generation) · [Object identity](reconstruction/system/component_catalog.md#v25--object-identity-and-reference-mapping)

**AI & workflows** — Which tools can the assistant use?

[Configured assistant](reconstruction/system/component_catalog.md#v10--aip-configured-assistant) · [Retrieval & context](reconstruction/system/component_catalog.md#v11--retrieval-and-session-context) · [Tools & functions](reconstruction/system/component_catalog.md#v12--configured-tools-and-functions) · [Automation effects](reconstruction/system/component_catalog.md#v13--automation-effects) · [Evaluation surfaces](reconstruction/system/component_catalog.md#v23--evaluation-and-scenario-surfaces) · [Model development](reconstruction/system/component_catalog.md#v26--model-development)

**Governance** — Who may see a record and trace its origin?

[Identity federation](reconstruction/system/component_catalog.md#v14--identity-federation) · [Authorization](reconstruction/system/component_catalog.md#v15--project-authorization) · [Lineage & telemetry](reconstruction/system/component_catalog.md#v16--lineage-and-observability) · [Retention & recovery](reconstruction/system/component_catalog.md#v17--retention-and-recovery) · [Resource catalog](reconstruction/system/component_catalog.md#v28--resource-catalog-and-project-boundary)

**Software delivery** — How does a new software version reach an environment?

[Release workflow](reconstruction/system/component_catalog.md#v18--resource-release-workflow) · [Apollo Hub–Spoke](reconstruction/system/component_catalog.md#v19--apollo-hub-and-spoke-contracts) · [Developer tooling](reconstruction/system/component_catalog.md#v27--developer-and-product-tooling)

**Sharing & offline** — What crosses environment boundaries?

[Ontology peering](reconstruction/system/component_catalog.md#v20--ontology-peering) · [Embedded/offline](reconstruction/system/component_catalog.md#v21--embeddedoffline-interaction)

#### An inventory, not a deployment diagram

The arrows below mean **belongs to the catalogue**, not a service call or dependency. The six groups are research classifications of public capabilities. The four illustrative participants in the relation register (A01–A04) are not additional product capabilities.

```mermaid
flowchart TB
    accTitle: Public capability groups
    accDescr: 28 capabilities in six research groups, no deployment edges.
    Atlas["28 capabilities"]
    Atlas --> G01["G01 · 6<br/>Data and compute"]
    Atlas --> G02["G02 · 6<br/>Ontology and objects"]
    Atlas --> G03["G03 · 6<br/>AI and workflows"]
    Atlas --> G04["G04 · 5<br/>Identity and governance"]
    Atlas --> G05["G05 · 3<br/>Software delivery"]
    Atlas --> G06["G06 · 2<br/>Sharing and offline"]
```

<details>
<summary>Catalogue IDs and product scope</summary>

| Group | Product scope | Catalogue IDs |
| --- | --- | --- |
| G01 · Data & compute | Foundry | V01, V02, V03, V08, V09, V24 |
| G02 · Ontology & objects | Foundry | V04, V05, V06, V07, V22, V25 |
| G03 · AI & workflows | AIP/Foundry | V10, V11, V12, V13, V23, V26 |
| G04 · Identity & governance | Cross-cutting | V14, V15, V16, V17, V28 |
| G05 · Software delivery | Foundry/Apollo | V18, V19, V27 |
| G06 · Sharing & offline | Foundry | V20, V21 |

</details>

The relation type describes its scope and evidentiary kind, not a scalar confidence rating, independently of whether documents were reviewed. In particular, even a reviewed contextual observation cannot establish an unknown bridge or hidden mechanism.

Legend: **D** documented description · **H** bounded hypothesis · **I** illustration · **U** unknown. The reviewed/pending totals are in the earlier relationship table.

Full-size vectors: [capabilities / light](docs/editorial/architecture/public-landscape.svg) · [dark](docs/editorial/architecture/public-landscape-dark.svg) · [relation index / light](docs/editorial/architecture/interface-index.svg) · [dark](docs/editorial/architecture/interface-index-dark.svg) · [text transcript](docs/atlas-v2/relations.md)

Inspect six smaller maps. Each relation belongs to its source group; actor sources use the target group. Repeated endpoint nodes are context, not duplicates or extra capabilities. The exact table below covers all 36 relations.

<details>
<summary>G01 · Data & compute · 9 links</summary>

```mermaid
flowchart TB
    accTitle: G01 · Data & compute
    accDescr: 9 logical links belonging to this source group. External endpoints provide context only.
    A01["A01<br/>Inventory reader"]
    V01["V01<br/>Connectors"]
    V02["V02<br/>Datasets"]
    V03["V03<br/>Pipelines"]
    V05["V05<br/>Indexing"]
    V06["V06<br/>Object queries"]
    V08["V08<br/>Streams"]
    V09["V09<br/>Compute"]
    V16["V16<br/>Lineage"]
    V17["V17<br/>Retention"]
    V24["V24<br/>Transport APIs"]
    A01 -.->|I01 I| V01
    V01 -.->|I02 H| V02
    V02 -->|I03 D| V03
    V03 -.->|I04 H| V05
    V08 -->|I13 D| V05
    V09 -->|I14 D| V03
    V03 -->|I19 D| V16
    V02 -->|I20 D| V17
    V24 -->|I28 D| V06
```

</details>

<details>
<summary>G02 · Ontology & objects · 8 links</summary>

```mermaid
flowchart TB
    accTitle: G02 · Ontology & objects
    accDescr: 8 logical links belonging to this source group. External endpoints provide context only.
    A01["A01<br/>Inventory reader"]
    V04["V04<br/>Metadata"]
    V05["V05<br/>Indexing"]
    V06["V06<br/>Object queries"]
    V07["V07<br/>Object actions"]
    V10["V10<br/>Assistant"]
    V22["V22<br/>Backend generation"]
    V25["V25<br/>Object identity"]
    V04 -.->|I05 H| V05
    V05 -->|I06 D| V22
    V22 -->|I07 D| V06
    V06 -.->|I08 H| V10
    V07 -->|I12 D| V05
    V06 -.->|I30 I| A01
    A01 -.->|I31 I| V07
    V25 -.->|I33 H| V04
```

</details>

<details>
<summary>G03 · AI & workflows · 6 links</summary>

```mermaid
flowchart TB
    accTitle: G03 · AI & workflows
    accDescr: 6 logical links belonging to this source group. External endpoints provide context only.
    V07["V07<br/>Object actions"]
    V10["V10<br/>Assistant"]
    V11["V11<br/>Context"]
    V12["V12<br/>Tools"]
    V13["V13<br/>Automation"]
    V23["V23<br/>Evaluation"]
    V26["V26<br/>Model assets"]
    V10 -.->|I09 H| V11
    V10 -->|I10 D| V12
    V12 -->|I11 D| V07
    V13 -->|I18 D| V07
    V23 -.->|I29 H| V10
    V26 -.->|I34 H| V10
```

</details>

<details>
<summary>G04 · Identity & governance · 4 links</summary>

```mermaid
flowchart TB
    accTitle: G04 · Identity & governance
    accDescr: 4 logical links belonging to this source group. External endpoints provide context only.
    V06["V06<br/>Object queries"]
    V07["V07<br/>Object actions"]
    V14["V14<br/>Federated identity"]
    V15["V15<br/>Authorization"]
    V16["V16<br/>Lineage"]
    V17["V17<br/>Retention"]
    V28["V28<br/>Resource catalogue"]
    V14 -->|I15 D| V15
    V15 -.->|I16 H| V06
    V15 -.->|I17 H| V07
    V28 -->|I36 D| V15
```

</details>

<details>
<summary>G05 · Software delivery · 4 links</summary>

```mermaid
flowchart TB
    accTitle: G05 · Software delivery
    accDescr: 4 logical links belonging to this source group. External endpoints provide context only.
    A02["A02<br/>Maintainer"]
    A03["A03<br/>Environment"]
    V18["V18<br/>Release"]
    V19["V19<br/>Apollo"]
    V27["V27<br/>Dev tooling"]
    A02 -.->|I21 I| V18
    V18 -.->|I22 U| V19
    V19 -.->|I23 I| A03
    V27 -->|I35 D| V18
```

</details>

<details>
<summary>G06 · Sharing & offline · 5 links</summary>

```mermaid
flowchart TB
    accTitle: G06 · Sharing & offline
    accDescr: 5 logical links belonging to this source group. External endpoints provide context only.
    A04["A04<br/>Peer"]
    V04["V04<br/>Metadata"]
    V13["V13<br/>Automation"]
    V20["V20<br/>Peering"]
    V21["V21<br/>Offline"]
    V20 -->|I24 D| A04
    V20 -->|I25 D| A04
    A04 -->|I26 D| V20
    V21 -.->|I27 H| V04
    V20 -.->|I32 H| V13
```

</details>

<details>
<summary>Full native map · 28 capabilities, 4 actors, 36 relations</summary>

Node abbreviations resolve against the [component catalogue](reconstruction/system/component_catalog.md); A01–A04 are illustrative endpoints outside the six product-capability groups. Solid arrows denote D; dotted arrows carry H, I or U labels, as on the register below. Direction is logical, not an observed physical call. I24 is one-way source data. I25 is configured outgoing action data, I26 is incoming action data only if bidirectional action peering is configured. For the dense graph use the six smaller maps, full-size vectors or exact-text register.

```mermaid
flowchart TB
    accTitle: Complete public relation catalogue
    accDescr: 28 capabilities, 4 illustrative endpoints and 36 typed logical relationships. Text transcript is linked above.
    subgraph G01["G01 · Data and compute"]
        V01["V01<br/>Connectors"]
        V02["V02<br/>Datasets"]
        V03["V03<br/>Pipelines"]
        V08["V08<br/>Streams"]
        V09["V09<br/>Compute"]
        V24["V24<br/>Transport APIs"]
    end
    subgraph G02["G02 · Ontology and objects"]
        V04["V04<br/>Metadata"]
        V05["V05<br/>Indexing"]
        V06["V06<br/>Object queries"]
        V07["V07<br/>Object actions"]
        V22["V22<br/>Backend generation"]
        V25["V25<br/>Object identity"]
    end
    subgraph G03["G03 · AI and workflows"]
        V10["V10<br/>Assistant"]
        V11["V11<br/>Context"]
        V12["V12<br/>Tools"]
        V13["V13<br/>Automation"]
        V23["V23<br/>Evaluation"]
        V26["V26<br/>Model assets"]
    end
    subgraph G04["G04 · Identity and governance"]
        V14["V14<br/>Federated identity"]
        V15["V15<br/>Authorization"]
        V16["V16<br/>Lineage"]
        V17["V17<br/>Retention"]
        V28["V28<br/>Resource catalogue"]
    end
    subgraph G05["G05 · Software delivery"]
        V18["V18<br/>Release"]
        V19["V19<br/>Apollo"]
        V27["V27<br/>Dev tooling"]
    end
    subgraph G06["G06 · Sharing and offline"]
        V20["V20<br/>Peering"]
        V21["V21<br/>Offline"]
    end
    A01(["A01<br/>Inventory reader"])
    A02(["A02<br/>Maintainer"])
    A03(["A03<br/>Environment"])
    A04(["A04<br/>Peer"])
    A01 -.->|I01 I| V01
    V01 -.->|I02 H| V02
    V02 -->|I03 D| V03
    V03 -.->|I04 H| V05
    V04 -.->|I05 H| V05
    V05 -->|I06 D| V22
    V22 -->|I07 D| V06
    V06 -.->|I08 H| V10
    V10 -.->|I09 H| V11
    V10 -->|I10 D| V12
    V12 -->|I11 D| V07
    V07 -->|I12 D| V05
    V08 -->|I13 D| V05
    V09 -->|I14 D| V03
    V14 -->|I15 D| V15
    V15 -.->|I16 H| V06
    V15 -.->|I17 H| V07
    V13 -->|I18 D| V07
    V03 -->|I19 D| V16
    V02 -->|I20 D| V17
    A02 -.->|I21 I| V18
    V18 -.->|I22 U| V19
    V19 -.->|I23 I| A03
    V20 -->|I24 D| A04
    V20 -->|I25 D| A04
    A04 -->|I26 D| V20
    V21 -.->|I27 H| V04
    V24 -->|I28 D| V06
    V23 -.->|I29 H| V10
    V06 -.->|I30 I| A01
    A01 -.->|I31 I| V07
    V20 -.->|I32 H| V13
    V25 -.->|I33 H| V04
    V26 -.->|I34 H| V10
    V27 -->|I35 D| V18
    V28 -->|I36 D| V15
```

</details>

<details>
<summary>All 36 logical relations: endpoints and evidence status</summary>

D/H/I/U match the classification above. Review counts refer only to the observations referenced by each relation (reviewed/total), not independent sources or implementation guarantees. A01–A04 are fictional or illustrative external participants; I24 and I25 intentionally share endpoints but describe different scopes. The scope column explicitly distinguishes all three peering rows; eventual consistency applies to action-data synchronization, not global transactions.

| ID | Logical direction | Type | Reviewed/total | Distinct scope |
| --- | --- | --- | ---: | --- |
| I01 | A01 → V01 | I | 0/1 | — |
| I02 | V01 → V02 | H | 0/2 | — |
| I03 | V02 → V03 | D | 0/2 | — |
| I04 | V03 → V05 | H | 1/2 | — |
| I05 | V04 → V05 | H | 1/3 | — |
| I06 | V05 → V22 | D | 1/3 | — |
| I07 | V22 → V06 | D | 0/2 | — |
| I08 | V06 → V10 | H | 1/2 | — |
| I09 | V10 → V11 | H | 0/2 | — |
| I10 | V10 → V12 | D | 1/2 | — |
| I11 | V12 → V07 | D | 0/2 | — |
| I12 | V07 → V05 | D | 0/2 | — |
| I13 | V08 → V05 | D | 1/2 | — |
| I14 | V09 → V03 | D | 0/2 | — |
| I15 | V14 → V15 | D | 0/3 | — |
| I16 | V15 → V06 | H | 1/2 | — |
| I17 | V15 → V07 | H | 1/2 | — |
| I18 | V13 → V07 | D | 0/3 | — |
| I19 | V03 → V16 | D | 0/3 | — |
| I20 | V02 → V17 | D | 0/2 | — |
| I21 | A02 → V18 | I | 0/1 | — |
| I22 | V18 → V19 | U | 1/2 | — |
| I23 | V19 → A03 | I | 1/1 | — |
| I24 | V20 → A04 | D | 1/2 | Source data, one-way under support conditions |
| I25 | V20 → A04 | D | 1/2 | Outgoing action data, configured; eventual consistency |
| I26 | A04 → V20 | D | 1/1 | Incoming action data only if bidirectional configured |
| I27 | V21 → V04 | H | 0/1 | — |
| I28 | V24 → V06 | D | 0/1 | — |
| I29 | V23 → V10 | H | 0/2 | — |
| I30 | V06 → A01 | I | 0/1 | — |
| I31 | A01 → V07 | I | 1/2 | — |
| I32 | V20 → V13 | H | 1/2 | — |
| I33 | V25 → V04 | H | 1/2 | — |
| I34 | V26 → V10 | H | 0/2 | — |
| I35 | V27 → V18 | D | 0/2 | — |
| I36 | V28 → V15 | D | 0/2 | — |

See the full [relation atlas](docs/atlas-v2/relations.md) for scope, observations and source links.

</details>

Source: [28-capability registry](reconstruction/system/system_map.json) · [Component catalogue](reconstruction/system/component_catalog.md) · [Interface data](reconstruction/system/interface_matrix.json) · [Reconstruction boundary](reconstruction/system/reference_design_boundary.md).

<a id="chapter-02"></a>

## 02 / Evidence and method

How EWTAR evaluates alternatives, uncertainty and withdrawal.

<a id="b14"></a>
<a id="ewtar-an-evidence-aware-reconstruction-method"></a>

### How EWTAR evaluates evidence

**Evidence-Weighted Temporal Architectural Reconstruction** records who described a capability, when it applied, which competing explanations remain possible and what evidence would distinguish them. Weights express qualitative judgments.

In the exploratory Marquez control, ordinary reading and EWTAR gave identical answers. Each got 14 of 20 known items right, abstained on 6 and made no errors. The remaining item had no resolved answer. The comparison used a fixed document set and was unblinded. It establishes neither an advantage nor statistical equivalence.

**EWTAR 2.0 experimental kernel:** executable admissible-world filtering, grounded inference, source-root withdrawal sensitivity and budgeted minimax acquisition. Synthetic controls show a trade-off: fewer worst-case surviving alternatives need not imply more resolved answers. This is a finite-model pilot, not evidence of superior real-world reconstruction. In a separate exact-version open-source observable-contract pilot, the cautious baseline and manually encoded grounded solver each produced 9 correct answers out of 12, three abstentions and zero wrong. Shared author, not blind; no measured gain. Applied to the existing public research, a separate current-document overlay rechecks 12 primary pages, records 13 narrow document statements and preserves all historical claim statuses. The application distinguishes decision records, state history, metrics, previews, compensation and visibility time. It does not identify private implementation.

[Method](methodology/EWTAR_SPEC.md) · [Marquez control](methodology/benchmark-control/benchmark_report.md) · [EWTAR 2.0 kernel and experiments](methodology/ewtar2/README.md) · [Applied EWTAR 2.0 public-document study](reconstruction/ewtar2-application/README.md)

#### EWTAR 2.0 · mathematical kernel

**1. Admit only relevant evidence.** The temporal guard requires exact scope, an independently witnessed immutable revision, publication and public availability by the cutoff, review within the selected horizon, and applicability covering the queried point or interval. Withdrawal takes effect at its recorded time. The guard verifies record compatibility—not genuine source truth. [Bitemporal guard](methodology/ewtar2/temporal.py).

**2. Filter candidate worlds.** Let $W$ be a declared finite catalogue, $q$ a check, $P(q,w)$ the allowed outcomes for world $w$, and $E$ the active admitted nonconflicting observations in the exact context. Then

```math
W(E)=\{w\in W:\;\forall(q,y)\in E,\ y\in P(q,w)\}.
```

An unconstrained OTHER world is retained by default. Missing predictions permit all declared outcomes; denied or unavailable reads supply no negative fact. Contradictory reports quarantine the query; the overall assessment is UNKNOWN.

For a requested Boolean property $f$, the kernel admits a determinate conditional answer only on a consistent, nonempty closed catalogue of survivors with unanimous explicit values:

```math
A_f(E)=\begin{cases}
v,&W(E)\ne\varnothing,\;\forall w\in W(E):f(w)=v,\\
\mathrm{UNKNOWN},&\text{otherwise.}
\end{cases}
```

Here the first branch additionally requires no conflict and no surviving OTHER; even unanimity does not prove that the declared catalogue describes reality. [Finite kernel](methodology/ewtar2/core.py).

**3. Recompute grounded signed logic.** Let $G$ be admitted active signed grounds, $R$ be conjunctive Horn rules, and $X$ a set of signed literals. The separate solver computes the least closure:

```math
\begin{aligned}
F(X)&=G\cup X\cup\{h:\ (B\to h)\in R,\ B\subseteq X\},\\
X^*&=\mathrm{lfp}_{\varnothing}F.
\end{aligned}
```

For a literal, retain only subset-minimal sets of declared supporting roots. Independent evidence is not inferred from different labels. Positive and negative derivability are separate: BOTH means conflicting grounds; it does not license arbitrary inference. Cycles without active grounds derive nothing. Removing a ground triggers cold recomputation, not recycling old conclusions. The guards return no partial closure when limits are exceeded. [Signed Horn solver](methodology/ewtar2/grounded.py).

**4. Measure sensitivity to withdrawal.** For an initially determinate answer $a=A_f(E)$ and active root labels $L$, revoke all ledger observations from a chosen subset of roots and reassess:

```math
k=\min_{U\subseteq L}\{|U|:\ A_f(E\setminus U)\ne a\}.
```

$E\setminus U$ denotes root revocation, not subtraction of individual observation IDs. UNKNOWN counts as change; no finite cut is reported when none exists, the initial answer is indeterminate, or bounds prevent evaluation. $k$ is a perturbation metric, not a probability. [Root sensitivity](methodology/ewtar2/root_sensitivity.py).

**5. Choose the next check with a finite budget.** For survivors $S$, unused queries $Q$, budget $b$, cost $c_q$, and residual $D(S)$ (world count, or differing-label pairs in the standalone planner), define $S_{q,y}=\{w\in S:y\in P(q,w)\}$. The first optimization pass is

```math
\begin{aligned}
Q_b &= \{q\in Q:\ c_q\le b\},\\
M_q &= \max_{y:S_{q,y}\ne\varnothing}V(S_{q,y},Q\setminus\{q\},b-c_q),\\
V(S,Q,b)&=\min\bigl(D(S),\min_{q\in Q_b} M_q\bigr).
\end{aligned}
```

STOP leaves $D(S)$ (if no query is affordable, only STOP is available); each chosen query is consumed once. The second pass minimizes worst total cost under the **same global optimal residual bound** at every branch. A capped search returns an explicitly nonoptimal fallback. The exact CLI defaults to `target_gated_world_count`: when the Boolean target is already determinate it can stop. Explicit opt-in `survey_world_count` optimizes the surviving-world count even when the Boolean target is fixed. Exact bounds concern execution of the **returned policy tree (`policy.branches`)**, not repeated calls to `select()`: replanning may terminate earlier by target or spend more within the original budget. Inspect `goal`, `bounds_scope` and `replan_inherits_bounds=false` in JSON. [Planner](methodology/ewtar2/planner.py) · [Frozen matrices and results](methodology/ewtar2/benchmark_results.json).

```mermaid
flowchart TD
    accTitle: EWTAR evidence review loop
    accDescr: Human review and scoped evidence feed a conditional conclusion or unknown.
    A["Scoped question and alternatives"] --> B["Manual public-source review"]
    B --> C{"Scope and time eligible?"}
    C -->|No| U["UNKNOWN or new review"]
    C -->|Yes| D["Active scoped ledger"]
    D --> E["World filter / signed closure"]
    E --> F{"Target determinate?"}
    F -->|Yes| G["Conditional conclusion"]
    F -->|No| H["Choose next check or stop"]
    H -->|Within budget| B
    H -->|Stop| U
    D -->|Withdrawal| E
```

This is an explanatory composite of separate modules and a human review step, not an automatically connected runtime or source crawler.

#### Evidence in action · one reviewable chain

The 31 December 2026 overlay inspected **12 public pages / 13 document statements** (5 yes, 8 no). One example traces a narrow negative document answer without turning it into a negative assertion about a deployed system:

| Step | Evidence / result |
|---|---|
| Source | P2-S03 · [Action reverts, Caveats](https://www.palantir.com/docs/foundry/action-types/action-reverts), retrieved HTTP 200 on the review date; publisher root ROOT-PALANTIR. |
| Question | P2-O04 · Does the described revert automatically undo external consequences? |
| Document-level result | `FALSE` within `CURRENT_PUBLIC_DOCUMENT_STATEMENT_ONLY`: object-edit reversal does not itself compensate earlier external effects. |
| Sensitivity | Root cut = 1; duplicate same-root records do not change the answer; revocation reopens UNKNOWN. |
| Hidden mechanism / historical deployment | Both UNKNOWN, with no automatic canonical promotion. A separate compensating workflow may exist. |
| Design consequence | Proposed independent design: maintain separate external-effect and compensation records. Not a tested vendor mechanism. |

The manual observations share one publisher root. In the baseline, 120/129 source pointers share that root; the overlay does not independently confirm the historical cut-off of 23 August 2026. All 37 illustrative historical case replays abstain on a unique mechanism with no admitted historical discriminators. [Versioned packet](reconstruction/ewtar2-application/packet.json) · [Stored results](reconstruction/ewtar2-application/results.json) · [Baseline and limitations](reconstruction/ewtar2-application/README.md).

<a id="how-much-better-is-the-method"></a>

#### Comparative experimental results and limits

| Control | Result | Boundary |
|---|---|---|
| Synthetic 8-world identity, budget 20 | Worst residual 3 → 2; exact identities 2/8 → 0/8; worst cost 18 → 20 | Fixed/greedy/static vs exact robust policy: smaller worst residual need not mean more answers. |
| Separate Boolean target in same fixture | Correctly resolved 8/8 exact-policy branches under declared readable outcomes | Not identification of hidden architecture. |
| Marquez documented/code control | Both 14/20 correct, 6 abstentions, 0 wrong | Exploratory, fixed packet, not blind. |
| CPython Queue / SQLite / Git exact-version contract pilot | Both 9/12 correct, 3 abstentions, 0 wrong | Shared author, manual encoding, not blind; no measured gain. |

The controls have different meanings and denominators; there is no aggregate accuracy. [Finite comparison](methodology/ewtar2/benchmark_results.json) · [CLI integration control](methodology/ewtar2/integration_check.py) · [Marquez](methodology/benchmark-control/benchmark_report.md) · [Exact-version OSS pilot](methodology/ewtar2/oss_pilot.md). Independent blind calibration and superiority have not been established.

#### Run the method on a toy packet

The closed two-world example encodes one synthetic reviewed positive statement. It makes no claim about Palantir. Run from the repository root:

```sh
python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json
python3 -B methodology/ewtar2/validate.py
python3 -B reconstruction/ewtar2-application/replay.py --check
```

The first command returns the following projection of its actual JSON assessment:

```json
{
  "answer": "TRUE",
  "conditional": true,
  "reason": "UNANIMOUS_CLOSED_MODEL"
}
```

[Minimal input packet](methodology/ewtar2/demo_packet.json) · [Method and guard details](methodology/ewtar2/README.md). The last command checks the stored document overlay offline, not live sources.

<a id="chapter-03"></a>

## 03 / Independent architecture

Responsibilities, ownership, contracts and technology boundaries.

<a id="b05"></a>

### Architecture

**What should an agent do if a tool acts but its reply never arrives?** In our independent design, permission to act and evidence of an outcome are separate. Before retrying, the agent checks the status of the original operation. If the outcome stays unknown, it stops and keeps success out of memory.

The ten stages below span five responsibilities. The interface receives a request, the knowledge layer retrieves a versioned record, the planner compares options and the execution layer checks the receipt. Access controls and an audit trail apply throughout. The complete architecture and V0 advisory service are specifications. You can run the local simulator and 17 finite models.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/decision-map-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/decision-map-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/decision-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/decision-map.svg">
  <img src="docs/editorial/guide/en/decision-map.svg" width="100%" alt="Ten stages from intent to memory, including a stop when a receipt is missing.">
</picture>

SVG: [light](docs/editorial/guide/en/decision-map.svg) · [dark](docs/editorial/guide/en/decision-map-dark.svg).

**[Follow the ten stages and choose an outcome](docs/atlas-v2/walk.md)** · [Design specification (RU)](ARCHITECTURE.md) · [Contracts](specs/README.md) · [Proposed V0](architecture/implementation/v0-profile.md)

The ten stages explain the design. The 18 labels in the executable chapter describe the historical normal trace and the same normal-path IDs remain in v2. Failure branches are not identical. For example, authorization and execution span proposal review, a record of intent and a mock tool call.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/reference-design-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/reference-design-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/reference-design-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/reference-design.svg">
  <img src="docs/editorial/guide/en/reference-design.svg" width="100%" alt="Five responsibilities, shared controls and feedback after verification.">
</picture>

SVG: [light](docs/editorial/guide/en/reference-design.svg) · [dark](docs/editorial/guide/en/reference-design-dark.svg).

<details>
<summary>Explore the proposed decision loop (Mermaid)</summary>

#### Proposed PALPATINE decision and evidence loop

**OWN_DESIGN — normative proposal, not a production runtime.** The functional blocks are responsibilities, not processes or physical services. Dashed edges here are optional reasoning, reconciliation or future read paths; they never grant authority. The model proposes, but only the designated owner can commit a consequential change. A verified outcome still needs policy-bound admission before reuse.

```mermaid
flowchart TB
    accTitle: Proposed decision loop
    accDescr: Normative proposal: observe, propose, authorize, establish outcome, evaluate and admit scoped knowledge.
    O["Observe · evidence and versions"]
    C["Scoped context snapshot"]
    L["External model · reasoning only"]
    P["Propose · candidate options"]
    G{"Authority and resource gates"}
    S["Stop or clarify"]
    I["Owner commits intent"]
    X["Authorized dispatch"]
    V{"Outcome established?"}
    U["Reconcile or preserve unknown"]
    E["Independent evaluation"]
    A["Scoped admissible knowledge"]
    O --> C
    C --> P
    C -.-> L
    L -.-> P
    P --> G
    G -->|Denied| S
    G -->|Allowed| I
    I --> X
    X --> V
    V -->|Unknown| U
    U -.->|Matching observation| V
    V -->|Established| E
    E -->|Policy admits| A
    A -.->|Future scoped read| C
```

Design basis: [Architecture](ARCHITECTURE.md) · [Canonical ownership](architecture/core/canonical-state-ownership.md) · [Trust boundaries](architecture/core/trust-boundaries.md) · [Resource budget ledger](architecture/control/resource-budget-ledger.md) · [Functions and Actions](architecture/execution/functions-actions.md) · [Evaluation and feedback](architecture/assurance/feedback-loops.md). See the [normative separation](reconstruction/system/reference_design_boundary.md) and [historical local executable boundary](docs/agent-lifecycle/executable_subset.json) and [active v2 guards](docs/agent-lifecycle/scenario_simulator/v2_guards.json).

</details>

<a id="b08"></a>
<a id="ontology-giving-data-meaning"></a>

#### Ontology

The original promise and the delay notice refer to the same order. Keeping both versions explains why a plan changed without counting the order twice.

A useful identity test is to count the expected sheets. Adding the old promise and the delay notice would give 1,920 sheets. Matching both to the same order leaves 960. The change concerns timing, so the earlier promise remains useful for explaining the delay.

[Own ontology engine design](architecture/semantic/ontology-engine.md) · [Reviewed ontology observation](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>
<a id="intelligence-from-context-to-options"></a>

#### Planning

The planner compares options using only permitted context. In the demo both schedules are fixed and arithmetic determines the forecast.

The choice depends on the objective. Minimizing unmet demand favors an early partial delivery. Adding a second delivery fee or an uncertain supplier response would require new input and a different objective. The current fixture has neither.

[Own agent runtime design](architecture/intelligence/agent-runtime.md) · [Own planner design](architecture/intelligence/active-intelligence-planner.md)

<a id="b13"></a>
<a id="safety-and-authority"></a>

#### Authority

The mock reviewer approves one proposal against a specific snapshot. Revocation or stale approval blocks dispatch. The local acceptance suite passed 31 of 31 cases within the simulator.

The approval includes a snapshot, the proposed payload, the tool description and the current policy version. If any of these changes, old consent may refer to a different decision. The demo also checks access before admitting the outcome.

[Security and policy boundaries](docs/visual-atlas/security.md) · [Own trust boundaries](architecture/core/trust-boundaries.md)

<a id="b10"></a>
<a id="execution-from-proposal-to-receipt"></a>

#### Execution

The demo allows at most two authorized status queries after a lost receipt. An unresolved result stops the run. This local rule cannot guarantee exactly-once delivery to an external system.

The mock ledger binds a request key to its payload. The same key and matching contents return an existing receipt. Reusing the key for a changed schedule creates a conflict. The ledger exists only inside one Python process.

[Unknown receipt is not failure](docs/visual-atlas/agent.md#a05) · [Local mock tool contracts](docs/agent-lifecycle/tool_contracts.json)

<a id="b11"></a>
<a id="feedback-outcomes-become-bounded-knowledge"></a>

#### Feedback

Only a verified, visible receipt permits the simulated conclusion. Revoking visibility blocks the append. No run updates a persistent knowledge base.

At hour 96, the waiting plan actually ends with more stock. Training a planner to maximize only the final balance would reward the schedule that left the workshop idle. The two counters to retain together are final stock and cumulative unmet demand.

[Own feedback-loop design](architecture/assurance/feedback-loops.md) · [Memory admission boundary](docs/visual-atlas/memory.md#m03)

<a id="b07"></a>
<a id="memory-and-context"></a>

#### Memory

A session holds the current question. A log records attempts. A separate admission rule determines which verified outcomes may inform future decisions.

Imagine a later shift asking whether the supplier agreed. A proposed schedule answers what we wanted. A receipt answers what a particular tool recorded. The next shift should also know where that record came from, when it was valid and whether access is still permitted.

[What memory remains unknown](docs/visual-atlas/memory.md#m01) · [Own procedural-memory design](architecture/data/execution-procedural-memory.md)

<a id="b12"></a>
<a id="infrastructure-a-separate-delivery-loop"></a>

#### Software delivery

A software deployment and a change to an order have different owners and receipts. Apollo documentation describes rollout plans and constraints. The private rollback algorithm remains unknown.

A successful application deployment can establish which software version is available. Whether a particular order changed requires a separate business record. This distinction also limits what can be inferred from Apollo documentation.

[Software delivery versus business action](docs/visual-atlas/infrastructure.md#i01) · [Reviewed Apollo observation](docs/EVIDENCE_MAP.md#o-004)

<a id="technology-map"></a>

### Technology and implementation map

| Technology | Status and purpose | Entry point |
| --- | --- | --- |
| Python 3.12 | Executed: finite logic, planning, synthetic simulator and verification | [EWTAR](methodology/ewtar2/core.py) · [Simulator v2](docs/agent-lifecycle/scenario_simulator/simulate_v2.py) |
| Node.js 24.24.0 / JavaScript | Executed: finite formal model replay; browser-local exhibition | [Model suite](research/unified-core-run-suite.mjs) · [Exhibition](docs/exhibition/README.md) |
| JSON / JSON Schema / jsonschema | Executed: input contracts, structured evidence, validation | [Schema tests](methodology/validator_tests/README.md) · [Source index](evidence/source-index.json) |
| SHA-256 / deterministic serialization | Executed: integrity lock and reproducible projection; not cryptographic source authentication | [Release lock](repo_manifest.json) · [Verifier](scripts/release_manifest.py) |
| SVG / WebP, Markdown, Mermaid and LaTeX | Documentation, diagrams and mathematical notation | [Atlas](docs/visual-atlas/README.md) · [Reader guide](docs/READING_GUIDE.md) |
| GitHub Actions | Public main branch automated validation | [Workflow](.github/workflows/validate.yml) |

**Proposed, not deployed:** a single-node-first modular monolith, a transactional PostgreSQL-class store (engine/version undecided), durable queue and isolated parser. No production database, LLM, microservices, vector cluster, vendor deployment or real external action is running in this repository. [V0 profile](architecture/implementation/v0-profile.md).

<details>
<summary>Inspect the historical synthetic tool boundary (JSON)</summary>

These constants are from the frozen historical receipt subset. They do not describe the active receipt-binding validator. The linked v2 guard overlay sets the active constraints; proposed contracts remain distinct.

```json
{
  "scope": "ILLUSTRATIVE_SYNTHETIC_ONLY",
  "production_write": false,
  "canonical_observation": false,
  "registry_admission": false,
  "external_effect_status": "NOT_APPLICABLE"
}
```

[Historical subset](docs/agent-lifecycle/executable_subset.json) · [Active v2 guards](docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Spec catalog](specs/README.md)

</details>

### How eight related projects approach the problem

Suppose the delivery date changes. Different projects help with different parts of that decision. The first link in each row opens the project’s current GitHub homepage. The last opens the corresponding question in PALPATINE. [Pinned README snapshots from the 31 December 2026 reread](docs/editorial/repository_comparison.md) provide the comparison record. These are architectural comparisons drawn from documentation. We did not benchmark the products or connect them to the simulator.

The comparison covers eight projects: SDK, metadata, lineage, orchestration, agent workflows and deployment. The exact mapping is below; it is not a competitive benchmark.

<details>
<summary>Related projects · eight documented comparisons</summary>

| Repository | Relevant mechanism | Question in PALPATINE |
| --- | --- | --- |
| [Palantir OSDK](https://github.com/palantir/osdk-ts) | TypeScript access to Ontology objects and actions | [Which order does a changed date belong to?](architecture/semantic/ontology-engine.md) |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata) | A graph of assets, relationships and governed context | [Which version could the planner see?](architecture/data/temporal-consistency.md) |
| [DataHub](https://github.com/datahub-project/datahub) | Metadata and downstream dependencies for agents | [What else depends on the changed fact?](research/unified-core-epistemic-model.mjs) |
| [OpenLineage](https://github.com/OpenLineage/OpenLineage) | Events linking jobs, runs and datasets | [Can a simulated event enter the observation history?](research/unified-core-composition-model.mjs) |
| [Dagster](https://github.com/dagster-io/dagster) | Orchestration of data assets and pipelines | [Does a snapshot contain all prerequisites?](research/unified-core-geometry-model.mjs) |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful workflows with human intervention | [What happens if approval expires?](docs/agent-lifecycle/scenario_simulator/simulate_v2.py) |
| [Temporal](https://github.com/temporalio/temporal) | Durable workflows and retries after failure | [Is this the same request or a new one?](research/unified-core-contract-model.mjs) |
| [Argo CD](https://github.com/argoproj/argo-cd) | Declarative software delivery to Kubernetes | [Which evidence concerns software deployment?](docs/EVIDENCE_MAP.md#o-004) |

</details>

**A checkpoint and a receipt answer different questions.** A workflow may resume at the correct step while an external effect is still unknown. The next check is whether the original operation has a matching receipt. The local example lets you inspect both sides of that boundary.

[Compare approval, retries and provenance](docs/atlas-v2/comparison.md) · [Compare the eight READMEs](docs/editorial/repository_comparison.md)

<a id="chapter-04"></a>

## 04 / Executable example

Run a local decision from alternatives through authorization to receipt.

The following fictional workshop decision is runnable offline. Its data and effects are synthetic. Download the [interactive exhibition](docs/exhibition/README.md) to inspect the evidence graph and walkthrough without external services.

A workshop is running out of cardboard. The dispatcher approves a split delivery. The tool changes the order, but its reply never arrives. **Should the agent send the command again?**

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/outcome-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/outcome-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/outcome-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/outcome.svg">
  <img src="docs/editorial/guide/en/outcome.svg" width="100%" alt="One change. R13 recovers a receipt, R11 stops with the result unknown.">
</picture>

SVG: [light](docs/editorial/guide/en/outcome.svg) · [dark](docs/editorial/guide/en/outcome-dark.svg).

In this simulation the agent checks the receipt first. If the outcome remains uncertain, the agent stops and keeps success out of memory. Everything runs locally on synthetic data.

**Historical acceptance baseline:** [31/31 cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json). [Active v2 tests](docs/agent-lifecycle/scenario_tests/test_simulator_v2.py) are separate.

<a id="b19"></a>

### Reproduce

Clone the repository and run the workshop example with Python 3.12. The demo needs only the standard library. Once downloaded it works offline, without API keys, a database or a language model.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
git rev-parse HEAD
python3 scripts/quickstart.py
```

For a citation or exact replay, retain the printed commit SHA; if replaying a different pinned result, check out its exact commit first. Previous editions: [2.7](https://github.com/alfareroelfarero/palpatin/tree/75d4b4ae0b9a67fea6c4791dccd77b5a8a412f69), [2.6](https://github.com/alfareroelfarero/palpatin/tree/f2eb68423c1f3d011ef97d454293342fa2a839e2) and historically frozen [2.5](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843).

```text
WAIT  | h72:   0 | h96: 960 | unmet: 240
SPLIT | h72: 480 | h96: 720 | unmet: 0
```

The two result rows show stock at hours 72 and 96 and cumulative unmet demand.

[Demo source](scripts/quickstart.py) · [Historical expected outcomes](docs/agent-lifecycle/scenario_tests/acceptance_result.json) · [Active regression tests](docs/agent-lifecycle/scenario_tests/test_simulator_v2.py)

<a id="b04"></a>
<a id="one-example-a-workshop-running-out-of-cardboard"></a>

### How can a full warehouse hide a shortage?

A workshop has 720 sheets and uses 10 per hour. A delivery of 960 sheets slips from hour 48 to hour 96. Should the workshop wait or ask for half on time?

**WAIT** leaves the workshop without cardboard at hour 72. The late delivery leaves 960 sheets on hand, yet 240 sheets of demand went unmet during the gap. A delivery cannot undo lost production time.

**SPLIT** assumes 480 sheets arrive at each of the two dates. That covers all demand with the same order quantity. The simulator makes no prediction about supplier availability or cost.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/decision-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/decision-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/decision-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/decision.svg">
  <img src="docs/editorial/guide/en/decision.svg" width="100%" alt="The wait plan runs dry at hour 72. The split plan still has 480 sheets.">
</picture>

SVG: [light](docs/editorial/guide/en/decision.svg) · [dark](docs/editorial/guide/en/decision-dark.svg).

[Scenario](docs/reader-paths/scenario.md) · [Inputs and checkpoints](docs/reader-paths/scenario_fixtures.json)

#### Try changing the first delivery date

The warehouse can cover **720 ÷ 10 = 72 hours**. Over 96 hours the workshop needs 960 sheets. A first batch of at least 240 sheets by hour 72 covers the gap under constant demand. The proposed batch of 480 leaves a margin of 240. The simulator compares two fixed plans. It does not optimize batch size.

Run this Python snippet from the repository root. Only the first arrival time changes. Each hour consumes stock before deliveries are added.

```python
from runpy import run_path

demo = run_path("docs/agent-lifecycle/scenario_simulator/simulate_v2.py")
data = demo["fixture"]()
for hour in (48, 72, 73, 84):
    plan = {"receipts": [{"hour": hour, "quantity": 480},
                         {"hour": 96, "quantity": 480}]}
    last = demo["calculate"](data, plan)[-1]
    print(hour, last["unmet_demand_cumulative"])
```

| First arrival, h | Unmet demand by hour 96, sheets |
| --- | --- |
| 48 | 0 |
| 72 | 0 |
| 73 | 10 |
| 84 | 120 |

The one-hour slip from 72 to 73 costs ten sheets of unserved demand. Looking only at the final stock hides the interruption. This experiment calls the inventory calculator directly. It never dispatches a change.

<a id="b06"></a>
<a id="the-complete-agent-lifecycle"></a>

### How the simulator handles a missing receipt

The simulator proposes SPLIT. The tool updates only an in-memory simulation. A fictional reviewer can reject it before the tool runs. Once the tool has acted, losing its receipt leaves two possibilities. A status check can recover the receipt, or the run can end with the outcome still unknown. **The simulator never sends the action again to recover a missing receipt.**

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/receipts-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/receipts-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/receipts-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/receipts.svg">
  <img src="docs/editorial/guide/en/receipts.svg" width="100%" alt="Denial stops dispatch. A lost reply prompts a lookup. An interruption can leave the outcome unknown.">
</picture>

SVG: [light](docs/editorial/guide/en/receipts.svg) · [dark](docs/editorial/guide/en/receipts-dark.svg).

```sh
python3 scripts/quickstart.py --json
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate_v2.py --fault deny_review
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate_v2.py --fault lost_receipt
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate_v2.py --fault abort_after_commit
```

Compare the JSON fields for tool calls, effects, status checks and memory. The simulator can count effects even when the caller cannot see the receipt.

**Active v2 checks:** the local synthetic confirmation must match the committed intent, request key, scope and payload; a mismatched receipt cannot establish success. [Guard overlay](docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Active test suite](docs/agent-lifecycle/scenario_tests/test_simulator_v2.py). The archived R-numbered results below are retained separately; the v2 code is not a deployed agent or a full implementation of 67 proposed contracts.

### What the tool did and what the caller knows

The R01–R18 figures below are selected cases from the **frozen historical acceptance baseline (31/31)**. It is not a test result for v2. The current isolated simulator preserves the scenario and adds explicit receipt-binding regressions.

Read **R11** across the row. A simulated change happened once. The caller stopped before checking the receipt, so it has no basis for recording success. **R13** has the same number of effects. One lookup recovers the receipt and changes what the caller knows.

<details>
<summary>Eight historical cases · calls, effects, lookups and memory</summary>

| Case | Calls | Effects | Lookups | Final state | Memory entries |
| --- | --- | --- | --- | --- | --- |
| R01 · Normal run | 1 | 1 | 0 | `COMPLETED` | 1 |
| R06 · `deny_review` | 0 | 0 | 0 | `DENIED` | 0 |
| R06-expired · `expired_approval` | 0 | 0 | 0 | `STALE_DATA` | 0 |
| R08 · `duplicate` | 2 | 1 | 0 | `COMPLETED` | 1 |
| R11 · `abort_after_commit` | 1 | 1 | 0 | `UNKNOWN_RECEIPT` | 0 |
| R13 · `lost_receipt` | 1 | 1 | 1 | `COMPLETED` | 1 |
| R14 · `lost_receipt` + `reconcile_unavailable` | 1 | 1 | 2 | `UNKNOWN_RECEIPT` | 0 |
| R18 · `revoke_after_receipt` | 1 | 1 | 0 | `DENIED` | 0 |

</details>

**R08** sends the same request twice. The local ledger recognizes its key and payload, so there is one effect. **R18** loses access after a receipt arrives. A matching simulated receipt alone cannot authorize a new memory entry. All counters refer to one isolated run.

[Inspect all 31 historical cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json) · [Frozen simulator](docs/agent-lifecycle/scenario_simulator/simulate.py) · [Active v2 simulator](docs/agent-lifecycle/scenario_simulator/simulate_v2.py)

#### The 18 transitions in a normal run

| Phase | Historical normal path (unchanged active sequence IDs) |
|---|---|
| Input | T01 Ask about supply → T02 check access → T03 read five records → T04 retain both delivery dates → T05 validate quantities and units. |
| Context | T06 link objects → T07 derive a view → T08 read the snapshot → T09 prepare context. These four labels illustrate the design. There is no live ontology engine or model call. |
| Proposal | T10 calculate time to depletion → T11 select the two schedules → T12 compare them → T13 propose SPLIT conditionally. |
| Approval | T14 bind approval to this snapshot and proposal → T15 record intent in memory. |
| Outcome | T16 verify the mock receipt → T17 compare it with the forecast → T18 keep the conclusion in this run only. |

[Active simulator (v2)](docs/agent-lifecycle/scenario_simulator/simulate_v2.py) · [Historical executable subset](docs/agent-lifecycle/executable_subset.json) · [All transitions](docs/agent-lifecycle/agent_lifecycle.md) · [Historical 31-case baseline](docs/agent-lifecycle/scenario_tests/acceptance_result.json) · [Active v2 tests](docs/agent-lifecycle/scenario_tests/test_simulator_v2.py)

<details>
<summary>Explore the native sequence and state machine (Mermaid)</summary>

#### Native sequence: one fictional delivery decision

This is a compact projection of the historical 18 labelled transitions, not a log of Palantir runtime calls. The normal-path IDs remain in v2; new failure guards are described separately. T06–T09 are explanatory stages: no actual ontology engine, LLM or supplier. The normal visible-receipt path has T16; the recovery path instead records RECONCILE_CONFIRMED. All reviews, data, requests and receipts are local synthetic artifacts.

```mermaid
sequenceDiagram
    accTitle: Historical synthetic decision sequence
    accDescr: Eighteen transition IDs for a fictional local delivery; failure branches in active v2 are linked separately.
    participant R as Reader
    participant A as Demo
    participant V as Review
    participant M as Mock log
    R->>A: T01 stock risk?
    A->>A: T02–T05 scope, read, versions, validate
    alt Read forbidden or invalid inputs
        A-->>R: Stop before any mock effect
    else Valid scoped fixture
        A->>A: T06–T09 link, view, query, context
        A->>A: T10–T13 compare plans
        A->>V: Exact proposal and snapshot
        alt Denied or stale review
            V-->>A: Stop
            A-->>R: No dispatch
        else T14 approval and current guards
            V-->>A: Allow scoped proposal
            A->>M: T15 record scoped intent
            M->>M: Apply mock effect at most once per matching key in this run
            alt Reply missing
                M-->>A: Receipt not visible
                loop At most 2 permitted status probes
                    A->>M: Lookup only, no reapply
                    M-->>A: Receipt or unknown
                end
            else Visible reply
                M-->>A: Mock receipt
            end
            alt Visible T16 or reconciled receipt
                A->>A: T17 compare result
                alt Current access permits local knowledge
                    A-->>R: T18 retain local conclusion only
                else Access revoked or inadmissible label
                    A-->>R: No knowledge append
                end
            else Receipt unresolved
                A-->>R: UNKNOWN_RECEIPT
            end
        end
    end
```

#### State graph: authorization and uncertain receipt

Selected transitions from the frozen historical state table. Active v2 adds a mismatched-receipt stop to UNKNOWN_RECEIPT; see the linked guard overlay. They show why a missing response must not be interpreted as a failed operation. A status lookup is not another execution. A post-commit interruption may stop immediately without any probe; denied or exhausted lookup leaves UNKNOWN_RECEIPT. The full 30-state specification contains other branches excluded here for legibility.

```mermaid
stateDiagram-v2
    accTitle: Historical receipt state graph
    accDescr: A missing receipt is not a failed operation. Active v2 adds a mismatch stop.
    state "Proposal" as PROPOSAL_READY
    state "Approved" as APPROVED
    state "STALE DATA" as STALE_DATA
    state "Mock intent" as MOCK_INTENT_COMMITTED
    state "Mock receipt" as MOCK_RECEIPT_CONFIRMED
    state "Receipt missing" as RECEIPT_UNKNOWN
    state "Status lookup" as RECONCILING
    state "Evaluated" as EVALUATED
    state "DENIED" as DENIED
    state "UNKNOWN RECEIPT" as UNKNOWN_RECEIPT
    state "COMPLETED" as COMPLETED
    PROPOSAL_READY --> APPROVED: T14 · Approved
    PROPOSAL_READY --> DENIED: Review denied
    APPROVED --> STALE_DATA: Stale approval
    APPROVED --> MOCK_INTENT_COMMITTED: T15 · Record intent
    MOCK_INTENT_COMMITTED --> MOCK_RECEIPT_CONFIRMED: T16 · Visible receipt
    MOCK_INTENT_COMMITTED --> RECEIPT_UNKNOWN: Reply missing
    RECEIPT_UNKNOWN --> UNKNOWN_RECEIPT: Interrupted
    RECEIPT_UNKNOWN --> RECONCILING: Lookup only
    RECONCILING --> RECONCILING: Bounded probe
    RECONCILING --> MOCK_RECEIPT_CONFIRMED: Matching receipt
    RECONCILING --> UNKNOWN_RECEIPT: Lookup denied
    RECONCILING --> UNKNOWN_RECEIPT: Probe limit reached
    MOCK_RECEIPT_CONFIRMED --> EVALUATED: T17 · Compare prediction
    EVALUATED --> DENIED: Access revoked
    EVALUATED --> COMPLETED: T18 · Local conclusion
```

Source: [Full 18-step trace](docs/reader-paths/scenario_trace.json) · [State table and exact guards](docs/agent-lifecycle/agent_states.json) · [Historical subset and limitations](docs/agent-lifecycle/executable_subset.json) · [Active v2 guard overlay](docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Historical mock acceptance cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json). No external exactly-once or durability guarantee.

</details>

<a id="chapter-05"></a>

## 05 / Experimental results

Seventeen finite models, their exact outcomes and limits.

<a id="b18"></a>

### Experiment

**Can a system keep believing something after its only source disappears?** Suppose A supports B and B supports A. Remove the only external reason to believe A. Starting from the previous result can keep both alive. Recomputing from the remaining sources drops both.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/cycle-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/cycle-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/cycle-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/cycle.svg">
  <img src="docs/editorial/guide/en/cycle.svg" width="100%" alt="After the source disappears, the previous result can keep A and B alive in a cycle.">
</picture>

SVG: [light](docs/editorial/guide/en/cycle.svg) · [dark](docs/editorial/guide/en/cycle-dark.svg).

We enumerated 4096 directed graphs on four vertices without self-loops. After 131072 single-seed retractions (one asserted vertex removed; not whole source documents or publisher roots), the deliberately weakened restart retained unsupported conclusions in **17668 cases**. Fresh computation agreed with independent graph traversal in all 196608 checks, including 65536 initial cases.

Two other models expose different ways to trust the wrong state.

| Design question | Weakened rule | What changed |
|---|---|---|
| Can two operators both leave their shift? | Checking only the record being changed leaves the shift empty in **2 of 6** schedules. | Atomic validation of both records prevents both violations. |
| Was the record usable at the cutoff? | Arrival time alone admits data too early in **10 of 40** cases. | Checking the commit time too matches the reference in all 40. |

These counts describe separate finite domains. They do not estimate failure rates in deployed systems.

Suppose a supplier is marked reliable because a plan assumes an on-time delivery. If that assumption came from the reliability label, neither record independently supports the other. The graph experiment isolates this pattern with four vertices.

```sh
node research/unified-core-epistemic-model.mjs
python3 scripts/recount_atlas.py
```

[Model source](research/unified-core-epistemic-model.mjs) · [Independent recount](research/formal-audit/README.md) · [All model results](docs/RESEARCH_RESULTS.md) · [Replication protocol](docs/atlas-v2/review.md)

### All 17 experiments, with code and outputs

The plates show all seventeen recorded counts with their individual denominators. They visualize separate finite spaces, not a shared benchmark or vendor failure rate.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/atlas-results-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/en/atlas-results-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/en/atlas-results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/en/atlas-results.svg">
  <img src="docs/editorial/guide/en/atlas-results.svg" width="100%" alt="Seventeen bounded-model counts, each with a separate denominator; blue labels show strategy comparisons and amber other finite witnesses. Exact results follow in tables.">
</picture>

SVG: [light](docs/editorial/guide/en/atlas-results.svg) · [dark](docs/editorial/guide/en/atlas-results-dark.svg).

<details>
<summary>Exact results · all 17 rows with links to code and JSON</summary>

The left link opens the executable model. The number opens its recorded JSON output. Read the middle column before interpreting a fraction. Depending on the row, it counts schedules, weakened rules, pairs or transitions. There is no shared denominator.

#### Evidence and time

| Question and code | What was counted | Output |
| --- | --- | --- |
| [Can a conclusion outlive its only source?](research/unified-core-epistemic-model.mjs) | Unsupported after retraction | [17,668 / 131,072](research/formal-audit/runs/epistemic.stdout.json) |
| [When does a record become usable?](research/unified-core-normalization-model.mjs) | Premature inclusion by arrival time | [10 / 40](research/formal-audit/runs/normalization.stdout.json) |
| [Is the available data a consistent snapshot?](research/unified-core-geometry-model.mjs) | Naive cuts that fail | [516 / 1,024](research/formal-audit/runs/geometry.stdout.json) |
| [Can a simulated event become a fact by mistake?](research/unified-core-composition-model.mjs) | Weakened systems with a witness | [3 / 3](research/formal-audit/runs/composition.stdout.json) |
| [Can different test examples share a source?](research/unified-core-evolution-model.mjs) | Splits with shared roots | [386 / 602](research/formal-audit/runs/evolution.stdout.json) |

#### Planning and constraints

| Question and code | What was counted | Output |
| --- | --- | --- |
| [Can a second question change the value of the first?](research/unified-core-intelligence-model.mjs) | Cases where a greedy choice lost | [432 / 32,928](research/formal-audit/runs/intelligence.stdout.json) |
| [What changes when tasks share inputs?](research/unified-core-optimization-model.mjs) | Joint selection wins | [38,961 / 296,352](research/formal-audit/runs/optimization.stdout.json) |
| [Does a timeout release a reservation?](research/unified-core-resource-model.mjs) | Bad transitions with early release | [200 / 332](research/formal-audit/runs/resource.stdout.json) |

#### Execution and recovery

| Question and code | What was counted | Output |
| --- | --- | --- |
| [Can two valid decisions leave nobody on duty?](research/unified-core-readset-model.mjs) | Violations with local checks | [2 / 6](research/formal-audit/runs/readset.stdout.json) |
| [Can a blind retry duplicate work?](research/unified-core-bounded-model.mjs) | Weakened variants with a witness | [3 / 3](research/formal-audit/runs/bounded.stdout.json) |
| [Is the same key always the same request?](research/unified-core-contract-model.mjs) | Mismatches when scope is omitted | [672 / 4,096](research/formal-audit/runs/contract.stdout.json) |
| [When must the caller hear about uncertainty?](research/unified-core-liveness-model.mjs) | Traces failing without a deadline | [1,600 / 3,125](research/formal-audit/runs/liveness.stdout.json) |
| [Can a committed update lose its event?](research/unified-core-physical-model.mjs) | Gaps in the split-commit variant | [67 / 275](research/formal-audit/runs/physical.stdout.json) |

#### Access and combined rules

| Question and code | What was counted | Output |
| --- | --- | --- |
| [Can a delegated permission outlive its parent?](research/unified-core-authority-model.mjs) | Failing traces with child check alone | [154 / 32,768](research/formal-audit/runs/authority.stdout.json) |
| [Can metadata distinguish two hidden states?](research/unified-core-privacy-model.mjs) | Distinguishable pairs with metadata | [3,706 / 14,043](research/formal-audit/runs/privacy.stdout.json) |
| [Does one check make another redundant?](research/unified-core-independence-model.mjs) | Groups with an isolated violation | [7 / 7](research/formal-audit/runs/independence.stdout.json) |
| [What breaks when checks interact?](research/unified-core-joint-model.mjs) | Variants with a failing trace | [10 / 10](research/formal-audit/runs/joint.stdout.json) |

</details>

**[Open the assumptions and interpretation for each experiment](docs/atlas-v2/gallery.md)**

<a id="chapter-06"></a>

## 06 / Reproduce and review

Verify claims, rerun checks, inspect sources and cite the exact edition.

### How to review the study

1. **Check a claim.** Open [C-009](reconstruction/falsification/hypothesis_cards/C-009.md), read [O-002](docs/EVIDENCE_MAP.md#o-002) and look for a guarantee about what a reader sees during a failure.
2. **Check a result.** Compare the [graph model](research/unified-core-epistemic-model.mjs) with the [separate Python calculation](scripts/recount_atlas.py). Check the denominator as well as the count.
3. **Check the scope.** The [historical executable subset](docs/agent-lifecycle/executable_subset.json) describes the frozen baseline. The [active v2 guard overlay](docs/agent-lifecycle/scenario_simulator/v2_guards.json) and [tests](docs/agent-lifecycle/scenario_tests/test_simulator_v2.py) specify the extra local checks. The [V0 profile](architecture/implementation/v0-profile.md) describes proposed work. No production service or live integration is included.

The model suite uses Node.js alone. For the full audit, use a clean checkout and a new log path outside the repository. Tested with Python 3.12.16, Node.js 24.24.0 and jsonschema 4.26.0.

```sh
node research/unified-core-run-suite.mjs
python3 -m venv ../palpatine-env
../palpatine-env/bin/python -m pip install --require-hashes --only-binary=:all: -r scripts/validator-requirements.lock.txt
../palpatine-env/bin/python scripts/validate_all.py --log ../palpatine-check.json
```

[Separate locked Mermaid/MathJax presentation gate](docs/repo-engineering/README.md#independent-presentation-gate--отдельная-проверка-оформления) · [Setup including Windows](docs/repo-engineering/README.md) · [Reproduction notes](research/REPRODUCTION.md) · [Complete repository map](docs/REPOSITORY_MAP.md)

[Compare approaches](docs/atlas-v2/comparison.md) · [Manuscript](docs/monograph/README.md) · [Scientific atlas](docs/visual-atlas/README.md) · [Historical manuscript status](docs/monograph/PUBLIC_STATUS.md): no DOI or independent peer review confirmed.

[Technical diagrams](docs/editorial/guide/README.md)

<details>
<summary>Additional figures and earlier examples</summary>

Maintenance example · [Light](docs/plates/map.svg) · [Dark](docs/plates/map-dark.svg)

Retraction graph · [Light](docs/plates/retraction.svg) · [Dark](docs/plates/retraction-dark.svg)

[Capability map](docs/editorial/architecture/public-landscape.svg)

[Interface index](docs/editorial/architecture/interface-index.svg)

[Simulation trace](docs/editorial/figures/architecture.svg)

[Evidence and experiments](docs/editorial/figures/evidence.svg)

</details>

<a id="b20"></a>

### Authorship and citation

PALPATINE is independent of Palantir Technologies. To cite this work, use **alfareroelfarero, PALPATINE**, the Git commit you consulted and a link to the relevant artifact. The repository has no assigned open-source license; public visibility is not an open-source license or reuse grant. The manuscript has no assigned DOI or confirmed independent peer review.

[Citation metadata](CITATION.cff) · [Edition](RELEASE.md) · [Reading guide](docs/READING_GUIDE.md) · [Glossary](docs/GLOSSARY.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

**[Back to the top](#how-does-an-agent-verify-an-outcome)**
