# Legend migration / Миграция легенды прежнего атласа

[Prior 13 figures](../ATLAS.md) remain byte-identical. Their historical code O/H/U/M has not been rewritten. The new atlas is additive.

- O (public observation) maps to scoped F or I, with separate public origin and review status. Existing O identifiers unchanged.
- H (proposed explanation) maps to R or H according to assertion; historical C statuses unchanged.
- U remains unknown; not negative evidence.
- M separates own design (OD) and bounded measured/model result (MR). Origin does not replace epistemic kind.

- **01 — From a sensor reading to a work order**: [light](../atlas/01-system-map.svg), [dark](../atlas/01-system-map-dark.svg); Conceptual reconstruction · C-001, C-004, C-015, C-017, C-023 · O-001–O-003 constrain only public interfaces.
- **02 — One work order, four graph views**: [light](../atlas/02-four-graphs.svg), [dark](../atlas/02-four-graphs-dark.svg); Analytical reconstruction · C-002, C-018 · O-001 is a related public contract, not proof of graph stores.
- **03 — Five feedback loops**: [light](../atlas/03-control-loops.svg), [dark](../atlas/03-control-loops-dark.svg); Conceptual synthesis · C-003, C-019–C-022 · O-001, O-004, O-005 bound related published behavior.
- **04 — What the Ontology represents**: [light](../atlas/04-ontology.svg), [dark](../atlas/04-ontology-dark.svg); O-001 describes language, engine and tooling; O-002 describes OSv2 indexing. Private engine topology remains unknown.
- **05 — How data reaches Object Storage v2**: [light](../atlas/05-indexing.svg), [dark](../atlas/05-indexing-dark.svg); O-002 · C-006–C-009 · U-01, U-02, U-04. The replacement and crash semantics are unverified.
- **06 — Where an agent gets its authority**: [light](../atlas/06-agent-decision.svg), [dark](../atlas/06-agent-decision-dark.svg); O-003, O-001 · C-015–C-017, C-024 · U-05–U-07. No private prompt, memory or routing implementation established.
- **07 — How Apollo coordinates change**: [light](../atlas/07-delivery.svg), [dark](../atlas/07-delivery-dark.svg); O-004 supports the documented Hub/Spoke interaction. C-019, U-10 concern inferred delivery and rollback machinery.
- **08 — Mapping objects across enrollments**: [light](../atlas/08-peering-edge.svg), [dark](../atlas/08-peering-edge-dark.svg); O-005 describes cross-enrollment peering. C-020, U-09 concern unverified local storage and conflict resolution.
- **09 — A proposal needs authorization**: [light](../atlas/09-authority.svg), [dark](../atlas/09-authority-dark.svg); O-001 and O-003 establish published security/scoped permissions. Enforcement chain is PALPATINE's reference abstraction.
- **10 — How an architectural hypothesis is tested**: [light](../atlas/10-ewtar.svg), [dark](../atlas/10-ewtar-dark.svg); PALPATINE method · statuses are not probabilities. Only scope-matched direct evidence can establish a factual claim.
- **11 — What would distinguish three cutover strategies?**: [light](../atlas/11-worked-hypothesis.svg), [dark](../atlas/11-worked-hypothesis-dark.svg); O-002 establishes Funnel orchestration, not C-009's cutover mechanism. U-02 remains open.
- **12 — What the bounded models checked**: [light](../atlas/12-bounded-models.svg), [dark](../atlas/12-bounded-models-dark.svg); 17 model scripts plus runner · evidence/model-replay-local.json · research/REPRODUCTION.md · bounded scope only.
- **13 — Three kinds of research results**: [light](../atlas/13-research-layers.svg), [dark](../atlas/13-research-layers-dark.svg); Public research snapshot · see evidence/, reconstruction/, architecture/, specs/ and research/.
