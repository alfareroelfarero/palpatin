# Public evidence

[Browse observations, linked hypotheses and source URLs](../docs/EVIDENCE_MAP.md)

> **Traceability:** [visual atlas](../docs/ATLAS.md) uses O identifiers only for observed public documentation and preserves C/U statuses. Figures are not additional primary evidence.

This release intentionally excludes private conversations, archive texts, images and private document identifiers. No claim has been promoted solely because it appeared in an unpublished report.

- [Source index](source-index.json): 126 selected public URLs, with verification labels.
- [Observed published contracts](observations.json): five narrowly scoped descriptions checked against official documentation on 2026-12-27.
- [Manifest](manifest.json): public release scope and SHA-256 fingerprints of the model files and replay.
- [Local bounded-model replay](model-replay-local.json): mathematical model output, not external architecture evidence.

The original investigation's historical cutoff was 2026-08-23. New public documentation observations are dated separately; they do not prove historical availability. Public URLs other than the five checked pages are research leads, not verified evidence.

| Observation | Public source | Limit |
|---|---|---|
| O-001: Palantir's public architecture description combines data, logic, actions and security in its Ontology and distinguishes language, engine and tooling. | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) | Describes published architecture concepts, not private component topology or proof of a universal transaction domain. |
| O-002: The OSv2 indexing documentation identifies Object Data Funnel as the orchestration service for batch and streaming pipelines, and lists direct datasources as an option for low-latency writes. | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) | Establishes documented indexing interfaces only; does not establish Highbury internals, crash recovery or exact cutover implementation. |
| O-003: Public pro-code agent documentation describes custom Foundry code published as a function, Ontology binding, tool configuration and scoped authentication. | [S-054](https://www.palantir.com/docs/foundry/agents/overview) | Does not establish generic production memory, model-routing or hidden context construction. |
| O-004: The public Apollo architecture describes Hubs issuing Plans and Spoke Control Planes reporting observed state and executing Plans; orchestration uses release catalog and environment constraints. | [S-052](https://www.palantir.com/docs/apollo/core/overview) | The document explicitly describes constraint-based choices rather than one target version; exact deployment internals and rollback transaction semantics remain unknown. |
| O-005: Ontology peering documentation describes synchronization of object and link types across enrollments, with object identifiers translated and properties mapped across peer connections. | [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) | Does not establish offline local storage, conflict resolution or convergence algorithms. |
