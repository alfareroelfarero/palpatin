[PALPATINE](../README.md) · [Русский](../README.ru.md) · [Repository map / Карта репозитория](../docs/REPOSITORY_MAP.md)

# Public evidence

**01 / Sources and observations · Источники и наблюдения**

A research claim should be traceable to a public document, a precisely scoped observation and an explicit limit. This section lets you follow that path without treating a citation as proof of a private architecture.

**[Browse observed documents →](../docs/EVIDENCE_MAP.md#public-observations)** · [Follow the evidence graph](../reconstruction/provenance/README.md) · [Read the scoped reconstruction](../reconstruction/README.md)

> **По-русски:** Здесь можно узнать, что написано в публичных материалах, какие утверждения проверены и какие вопросы остаются открытыми. Ссылки не равны независимым подтверждениям, а дата прочтения не доказывает дату внедрения.

## Read the numbers correctly / Что означают числа

| Register | Count | What the count means |
|---|---:|---|
| [Public source pointers](source-index.json) | **129** | S-identifiers for artifacts and leads, not 129 verified mechanisms. |
| [Reviewed observations](../docs/EVIDENCE_MAP.md#public-observations) | **5** | Narrow statements of published contracts rechecked on 27 December 2026. |
| [Proposed observations](../docs/EVIDENCE_MAP.md#proposed-source-observations) | **107** | Pending document observations; not additional independently confirmed claims. |
| [Registered historical claims](../reconstruction/CLAIMS.json) | **24** | 22 hypotheses and two entries marked UNKNOWN; no promotion. |
| [Open architecture questions](../reconstruction/UNKNOWNS.md) | **12** | Separately tracked unresolved boundaries. |

**120 of the 129 pointers share the conservative Palantir publisher root.** All five reviewed observations come from that root. The remaining pointer roots include provisional or unresolved attribution; they do not represent nine guaranteed independent confirmations. The 112 observations are not 112 independent deployment measurements.

## Follow one observation / Проследить один вывод

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/atlas/11-worked-hypothesis-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../docs/atlas/11-worked-hypothesis.svg">
  <img src="../docs/atlas/11-worked-hypothesis.svg" width="100%" alt="One worked hypothesis: the public indexing description does not establish exact replacement or recovery behavior. C-009 remains a hypothesis and U-02 remains unknown.">
</picture>

| Step | Exact record and boundary |
|---|---|
| 1 · Source | [S-103: public indexing overview](https://www.palantir.com/docs/foundry/object-indexing/overview). |
| 2 · Observation | [O-002](../docs/EVIDENCE_MAP.md#o-002) describes indexing coordination; its scope is the published documentation. |
| 3 · Hypothesis | [C-009](../docs/EVIDENCE_MAP.md#c-009) concerns replacement representations; O-002 is linked as CONTEXT_ONLY, not proof. |
| 4 · Open boundary | [U-02](../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency) remains UNKNOWN. The same source is a public research pointer, not evidence of recovery semantics. |

This is a reading route, not a chain of logical entailment. The later [P2-O09 current-document recheck](../reconstruction/ewtar2-application/README.md#new-current-document-overlay) supplies a narrow document-level observation about live and replacement preparation. It changes neither the historical C-009 status nor U-02. The [falsification card](../reconstruction/falsification/hypothesis_cards/C-009.md) records remaining alternatives and the evidence required to distinguish them.

## Choose a deeper reading route

| I want to… | Go here |
|---|---|
| Inspect every pointer, access status and reviewed or proposed observation | [Source index](source-index.json) · [Observation register](observations.json) · [Audit record](AUDIT-2026-12-27.md) |
| Trace source dependence, dates and explicit gaps | [Provenance graph: 519 nodes / 526 relations](../reconstruction/provenance/README.md) · [Chronology](../reconstruction/provenance/timeline.md) |
| See how EWTAR handles a fresh document without backdating it | [13 current-document statements from 12 public pages](../reconstruction/ewtar2-application/README.md) · [Versioned lineage receipt](../reconstruction/ewtar2-application/provenance_receipt_v1.json) |
| Check the research package's recorded integrity | [Evidence manifest](manifest.json) · [Local bounded-model replay](model-replay-local.json) · [Reproduction guide](../research/REPRODUCTION.md) |

The historical research cutoff is **23 August 2026**. The baseline document review took place on **27 December 2026**, and the later EWTAR application has its own **31 December 2026** date. These are separate layers. A source access status, an observation review status, a claim's epistemic kind and the scope of its applicability are not interchangeable. No private conversations, raw archive or private document identifiers have been released.

## Audit coverage

| Baseline status | Count |
|---|---:|
| Relevant, direct source or public Git connector read | 109 |
| Relevant, indexed excerpt only | 9 |
| Non-relevant to the reconstruction, in inspected scope | 4 |
| Restricted or not lawfully admissible | 4 |
| Total original pointers | 126 |
| New pointers | 3 |

The four restricted records remain as identifiers and access reasons only. Eleven original records in total were inspected as indexed excerpts; they do not generate new observations. Patent records disclose designs, public code describes a particular artifact, and a documented interface does not establish hidden implementation. The 16 patents cover 14 displayed families; distinct artifacts authored by the same vendor do not supply independent corroboration. The historical cutoff is distinct from a Git revision or patent publication date and from retrieval today. HTTP Last-Modified is not a publication date.

The public register is a selective projection of available research, not a claim of full semantic reproduction of earlier private archives. Prior exact-address reconciliation found 44 unmatched rows; 12 resolve to 11 existing public source IDs after correction of clear extraction suffixes. Two remaining vendor-domain candidates were withheld due to insufficient public provenance or restrictive terms; The remaining 30 other-origin leads have been screened by address metadata only: 15 outside the civilian technical scope or potentially sensitive, 2 technical leads for bounded future verification, 6 secondary acquisition-history leads, 2 scholarly context leads, and 5 directory/compilation/job/profile/workshop leads not admitted as primary technical evidence. Neither the old archive addresses nor their contents were copied. The two technical leads have publicly discoverable alternatives, but not a full verified admission at this stage. No additional S-ID was assigned beyond the three-source stage budget. No private addresses or raw corpus are included.

| Observation | Public source | Limit |
|---|---|---|
| O-001: Palantir's public architecture description combines data, logic, actions and security in its Ontology and distinguishes language, engine and tooling. | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) | Describes published architecture concepts, not private component topology or proof of a universal transaction domain. |
| O-002: The OSv2 indexing documentation identifies Object Data Funnel as the orchestration service for batch and streaming pipelines, and lists direct datasources as an option for low-latency writes. | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) | Establishes documented indexing interfaces only; does not establish Highbury internals, crash recovery or exact cutover implementation. |
| O-003: Public pro-code agent documentation describes custom Foundry code published as a function, Ontology binding, tool configuration and scoped authentication. | [S-054](https://www.palantir.com/docs/foundry/agents/overview) | Does not establish generic production memory, model-routing or hidden context construction. |
| O-004: The public Apollo architecture describes Hubs issuing Plans and Spoke Control Planes reporting observed state and executing Plans; orchestration uses release catalog and environment constraints. | [S-052](https://www.palantir.com/docs/apollo/core/overview) | The document explicitly describes constraint-based choices rather than one target version; exact deployment internals and rollback transaction semantics remain unknown. |
| O-005: Ontology peering documentation describes synchronization of object and link types across enrollments, with object identifiers translated and properties mapped across peer connections. | [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) | Does not establish offline local storage, conflict resolution or convergence algorithms. |
