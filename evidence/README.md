# Public evidence

[Browse observations, linked hypotheses and source URLs](../docs/EVIDENCE_MAP.md) · [Source-audit record](AUDIT-2026-12-27.md)

> **Traceability:** [visual atlas](../docs/ATLAS.md) uses O identifiers only for observed public documentation and preserves C/U statuses. Figures are not additional primary evidence.

This release intentionally excludes private conversations, archive texts, images and private document identifiers. No claim has been promoted solely because it appeared in an unpublished report.

- [Source index](source-index.json): 129 public pointers, with 126 original pointers classified by access depth and three new primary-source records.
- [Observed published contracts](observations.json): five narrowly scoped descriptions independently rechecked on 2026-12-27, plus 107 proposed source observations for subsequent review.
- [Manifest](manifest.json): public release scope and SHA-256 fingerprints of the model files and replay.
- [Local bounded-model replay](model-replay-local.json): mathematical model output, not external architecture evidence.

The original investigation's historical cutoff was 2026-08-23. New public documentation observations are dated separately; they do not prove historical availability. The source register preserves original discovery status and independently records the new access status, retrieval depth, scope and limitations. A proposed source observation records published content, not a confirmed hypothesis.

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
