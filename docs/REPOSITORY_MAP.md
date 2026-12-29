# Repository map / Карта репозитория

| Family | Role | Start |
|---|---|---|
| Root | Public explanation, research scope, release and contribution guidance | [README](../README.md), [Russian version](../README.ru.md), [release](../RELEASE.md) |
| docs | Visual presentation and reader navigation, not primary evidence | [Atlas](ATLAS.md), [evidence map](EVIDENCE_MAP.md), [reading guide](READING_GUIDE.md), [glossary](GLOSSARY.md) |
| methodology | Investigation protocol and epistemic schema | [EWTAR](../methodology/README.md), [protocol](../methodology/PROTOCOL.md), [schema](../methodology/SCHEMA.md) |
| evidence | Scope-bounded observations, public pointers, integrity manifest and recorded replay | [Evidence](../evidence/README.md) |
| reconstruction | Working architecture, hypotheses and open questions | [System reconstruction](../reconstruction/README.md), [claims](../reconstruction/CLAIMS.json), [unknowns](../reconstruction/UNKNOWNS.md) |
| architecture | Independent reference-design corpus, NOT proprietary Palantir implementation | [Architecture overview](../ARCHITECTURE.md), [architecture index](../architecture/README.md) |
| specs | Technology-neutral formal contracts of our independent design | [Contracts index](../specs/README.md) |
| research | Mathematical justification, model source, prior replay, scope limits | [Research index](../research/README.md), [foundations](../research/FOUNDATIONS.md), [reproduction](../research/REPRODUCTION.md) |
| scripts | Reproducible validation and diagram generation | [Investigation validator](../scripts/validate-investigation.py), [Atlas generator](../scripts/generate-atlas.py), [Atlas validator](../scripts/validate-atlas.py) |

[System decomposition, typed interface matrix and opaque boundaries](../reconstruction/system/README.md) (1.6).

[Falsification workbook and negative documentary results](../reconstruction/falsification/README.md) (1.7).

[Formal mathematical audit and fresh reproduction](../research/formal-audit/README.md) (1.8).

[External EWTAR control and scoring](../methodology/benchmark-control/README.md) (1.9).

## Independent reference design: deep reading

The architecture index is the comprehensive map of the legacy normative design corpus. Its owner/contract terminology is internal to that proposed design. For public statements about Palantir, prefer the observation and claim registers.

- Semantics and identity: [architecture index](../architecture/README.md), [domain contracts](../specs/README.md#domain-и-epistemic).
- Runtime responsibilities, failure behavior and decision control: [architecture index](../architecture/README.md).
- Mathematical assumptions and counterexamples: [Foundations](../research/FOUNDATIONS.md).
- Bounded evaluation: [Research results](RESEARCH_RESULTS.md), [reproduction notes](../research/REPRODUCTION.md).

The original reference diagrams remain in [docs/assets/](assets/); they describe the reference-design vocabulary. The new [public atlas](ATLAS.md) is preferred for presenting the independent investigation. It deliberately avoids claiming a physical vendor topology.

## Verification boundary

The repository has two separate verification surfaces: source/record/model integrity and public-presentation coherence. Neither one verifies proprietary runtime behavior. Private dialogues and archival documents are deliberately excluded; earlier historical material not included here is not available for public replication.

[Seven readership levels and unified scenario](reader-paths/reader_journeys.md) (1.10).

[Agent lifecycle, local simulator and proposed contracts](agent-lifecycle/agent_lifecycle.md) (1.11).

[Scientific atlas and editable figures](visual-atlas/README.md) (1.12 local research edition).

[Reproducible repository engineering](repo-engineering/README.md) (1.13).

[Documentation ownership and dependency map](documentation_pipeline.md) · [machine-readable graph](documentation_graph.json).

[International editorial content and translation parity](editorial/editorial_review.md) (1.14).
