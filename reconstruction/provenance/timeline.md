# Public historical timeline

This table traces dated, lawfully accessible **public statements and artifacts**, not unpublished implementation or exact feature deployment. Baseline cutoff 2026-08-23; live observation 2026-12-27. Sources T-S-001–008 are proposed historical candidates, not silently added to the canonical evidence index. A publication date, reported event, Git revision, retrieval and applicability interval are distinct.

## Documented milestones and open chronology

| Reported event date | Product | Public statement / event class | Source |
|---|---|---|---|
| 2013 | Foundry | Company retrospectively attributes earlier customer use to Foundry. (RETROSPECTIVE_REPORT) | [T-S-001](https://www.sec.gov/Archives/edgar/data/1321655/000119312520239121/d904406ds1a.htm) · Our Software at Work L5023 |
| 2016 | Foundry | Company retrospectively reports a Foundry platform release in 2016. (RETROSPECTIVE_REPORT) | [T-S-001](https://www.sec.gov/Archives/edgar/data/1321655/000119312520239121/d904406ds1a.htm) · MD&A Overview L2818 |
| 2017-06 | Foundry / commercial partner | Airbus reports launching a civilian aviation data platform combining Airbus and Palantir offerings. (PARTNER_ANNOUNCEMENT) | [T-S-002](https://www.airbus.com/en/newsroom/press-releases/2017-06-40-billion-of-new-commercial-aircraft-orders-at-paris-air-show-2017) · Skywise paragraph L266 |
| Event date unknown | Apollo | FY2020 annual report describes Apollo as existing internal/product delivery infrastructure. (PUBLIC_DISCLOSURE) | [T-S-003](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm) · Item 1 Overview L254–255 |
| 2021 | Apollo | Company reports commercial offering of Apollo began in 2021. (RETROSPECTIVE_REPORT) | [T-S-004](https://www.sec.gov/Archives/edgar/data/1321655/000132165522000006/pltr-20220331.htm) · MD&A Overview L793–795 |
| 2023-06-01 | AIP | Dated notice reports selected Foundry enrollments can activate AIP; initial support-assistant experience. (DOCUMENTED_ELIGIBILITY) | [T-S-005](https://www.palantir.com/docs/foundry/announcements/2023-06) · Announcing AIP L236–245 |
| 2023-06-22 | Foundry / Ontology SDK | TypeScript SDK beta and developer console described. (DOCUMENTED_BETA) | [T-S-005](https://www.palantir.com/docs/foundry/announcements/2023-06) · Introducing Ontology SDK Beta L110–145 |
| 2023-09-11 | Foundry semantic search | A dated beta announcement heading survives but content currently points to later GA notice. (MUTABLE_DOCUMENT_NOTICE) | [T-S-006](https://www.palantir.com/docs/foundry/announcements/2023-09) · Semantic search beta heading L235–239 |
| 2023-09-19 | Foundry / Ontology SDK | Vendor reports TypeScript and Developer Console GA; Python SDK beta. (DOCUMENTED_GA_AND_BETA) | [T-S-006](https://www.palantir.com/docs/foundry/announcements/2023-09) · Ontology SDK TypeScript GA/Python beta L122–131 |
| 2023-11-02 | Foundry / Ontology SDK | Vendor announces Python SDK general availability. (DOCUMENTED_GA) | [T-S-007](https://www.palantir.com/docs/foundry/announcements/2023-11/index.html) · Python SDK GA L380–386 |
| 2023-11-13 | Foundry semantic search | Vendor announces general availability of Ontology semantic search with vector properties and KNN function support. (DOCUMENTED_GA) | [T-S-007](https://www.palantir.com/docs/foundry/announcements/2023-11/index.html) · Semantic search GA L273–287 |
| 2024-12-19 | AIP agent integration | Vendor announces agent-session management through app APIs, and SDK integration marked beta. (DOCUMENTED_CONTRACT) | [T-S-008](https://www.palantir.com/docs/foundry/announcements/2024-12) · Custom apps L106–126 |
| 2026-04-27 | AIP chatbot studio | Current page says that the studio naming changed during the week starting 27 April 2026. (RETROSPECTIVE_RENAME_NOTE) | [T-S-008](https://www.palantir.com/docs/foundry/announcements/2024-12) · Later editorial note L110 |
| Live retrieval 2026-12-27 | Apollo | Apollo's published design reports hub/spoke control: hubs consume observed state and release/environment constraints to issue deployment plans; spoke controllers execute plans and send observations. (LIVE_SOURCE_OBSERVATION) | [S-052](https://www.palantir.com/docs/apollo/core/overview) · Technical overview; Hubs; Spokes |
| Live retrieval 2026-12-27 | Foundry | The Ontology concept connects enterprise objects and links to logic, actions and security; the architecture distinguishes language, runtime and tooling. (LIVE_SOURCE_OBSERVATION) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) · How the Ontology models decisions; The Ontology Language, Ontology Engine, and Ontology Toolchain |
| Live retrieval 2026-12-27 | Foundry | The vendor describes indexing as making Foundry datasource data available for faster retrieval through specialized databases, identifying Object Data Funnel as the orchestration service for batch and streaming pipelines, and direct datasources as an option for low-latency writes. Prior observation O-002 is reproduced in current documentation, not private internal implementation. (LIVE_SOURCE_OBSERVATION) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) · Indexing |
| Live retrieval 2026-12-27 | AIP | Official Agent Stack documentation describes persisting task context and progress in sessions, typed context items, and events driving state transitions. (LIVE_SOURCE_OBSERVATION) | [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) · Core concepts → Sessions, Context items, Events and state transitions (rendered L182–204) |

## Competing timelines and gaps

### Foundry 2013 vs 2016

**Status:** UNRESOLVED_TEMPORAL_SCOPE. Alternatives: Early customer activity before named public release; A predecessor or retrospective labeling; Imprecise wording in filing.

Contemporaneous dated release record or partner documentation that precisely distinguishes product label and early use.

### Apollo internal vs commercial

**Status:** SEPARATE_SCOPE_NOT_CONTRADICTION. Alternatives: Earlier internal delivery infrastructure evolved into standalone commercial offering; Commercial product involved changed technical design; scope unknown.

Contemporaneous immutable public version/architecture contract with operating mode and time.

### AIP early rollout vs generalized product today

**Status:** UNRESOLVED_APPLICABILITY. Alternatives: Gradual capability rollout by enrollment; Distinct service/profile modes over time.

Dated version-specific public capability and availability records; no current doc backdating.

### Mutable old announcement

**Status:** DOCUMENT_REVISION_UNDATED. Alternatives: Old page edited in place later; Historic notice and new note coexist.

Immutable archived copy or explicit revision log; current page cannot establish earlier exact wording.

## Time layers

- [Version and source temporal index](version_timeline.json): 129 S and 112 O records, 85 dated metadata rows, 19 Git revision pins, 16 patent publications. None of the 129 source records has a verified deployment applicability interval.
- [Integrated timeline](timeline.json) exposes a typed artifact date for all 35 pins. The earlier EWTAR-0.1 migration is retained without rewriting the previous projection: Git revision time is distinct from publication date and does not imply deployment.
- [Public research history](claim_history.json): six public Git commits, five available claim snapshots and 120 claim snapshot records; zero historical claim wording or status changes. These are repository events, not vendor events or newly admitted epistemic review events.
- [Historical source registry](historical_timeline.json): eight proposed first-hand documents, 17 public disclosure/milestone records, four uncertainty branches. These must not be used as automatic proof of a registered claim.

For exact source scopes and caveats, consult the machine-readable files.
