# PALPATINE

### Architectural investigation of Palantir · EWTAR

**Public Research Edition 1.1 — Architecture Atlas**  
Historical hypothesis cutoff: **23 August 2026** · Public contract observations: **27 December 2026**

[Русский язык](README.ru.md) · [Visual atlas](docs/ATLAS.md) · [Reading guide](docs/READING_GUIDE.md) · [Methodology](methodology/README.md) · [Evidence](evidence/README.md)

PALPATINE is an independent investigation into the architecture of Palantir's Foundry, AIP and Apollo ecosystem. It asks a precise question: **how can a system transform observations about an organization into a governed operational model, decisions, actions and feedback?**

The study combines public technical evidence, temporal reconstruction, abductive reasoning, competing hypotheses and independent finite mathematical experiments. **It is not a Palantir product, source code, clone, deployment or claim of access to private systems.**

![Figure 01 — Conceptual operational cycle, not an observed deployment topology](docs/atlas/01-system-map.svg)

*Our conceptual reconstruction. Amber blocks are hypotheses. Blue blocks identify publicly documented boundaries, not private implementation details.*

## The architecture in one minute

An operational system does more than store and analyze information. It can connect data to a semantic representation of the world, give humans and agents governed means of reasoning about that world, and connect permitted actions and their outcomes back to it.

Our working reconstruction organizes that system into four overlapping **analytical graphs**:
- **Resource** — identity, ownership, projects and assets.
- **Operational** — objects, relationships, functions and actions.
- **Dependency** — lineage, transformation, releases and retention.
- **Execution** — queries, decisions, workflows and effects.

These are a research decomposition, **not four discovered databases**. Five proposed control loops connect operations, delivery, organizational learning, edge reconciliation and lifecycle governance.

[See the complete system map, four graphs and five control loops →](docs/ATLAS.md#01--system-map)

## Evidence, inference and design are separate

![Figure 13 — Three layers of the PALPATINE research](docs/atlas/13-research-layers.svg)

| Layer | Contents | What it establishes |
|---|---|---|
| Public observations | 5 scoped observations from official documentation; 126 public source pointers (most not reverified) | Published capabilities, not private production implementation |
| Reconstruction | 24 registered hypotheses or unknowns; 12 unresolved questions | Working explanations, alternatives and discriminating tests |
| Independent mathematics | 17 bounded executable models; reference architecture and contracts | Properties of the explicitly encoded models only |

The public evidence register describes Ontology concepts, OSv2 indexing, pro-code agents, Apollo's Hub/Spoke relationship and cross-enrollment Ontology peering. It does not disclose Highbury internals, a generic memory architecture, a universal transaction protocol, or exact hidden model-routing logic.

## Explore the investigation

| Read | Start here | Time |
|---|---|---|
| Understand the system | [Visual architecture atlas](docs/ATLAS.md) | 5–15 min |
| Follow a concrete case | [How to read PALPATINE](docs/READING_GUIDE.md) | 10 min |
| Learn the method | [EWTAR](methodology/README.md) · [Protocol](methodology/PROTOCOL.md) | 20 min |
| Audit a conclusion | [Observations](evidence/observations.json) · [Claims](reconstruction/CLAIMS.json) · [Unknowns](reconstruction/UNKNOWNS.md) | 30+ min |
| Explore the reference design | [Architecture](ARCHITECTURE.md) · [Architecture index](architecture/README.md) · [Contracts](specs/README.md) | Deep reading |
| Reproduce the models | [Research](research/README.md) · [Results and limitations](research/REPRODUCTION.md) | Technical review |

The [glossary](docs/GLOSSARY.md) and [repository map](docs/REPOSITORY_MAP.md) explain the terminology and distinguish the normative **independent reference-design** files from investigation findings.

## Reproduce the research

Requirements: Python 3.10+ and Node.js (model replay reproduced with Node 24.24.0). No access to Palantir systems is needed.

```sh
python3 scripts/validate-investigation.py
node research/unified-core-run-suite.mjs
python3 scripts/generate-atlas.py
python3 scripts/validate-atlas.py
```

All 17 bounded models passed the recorded replay. The validation checks local integrity and traceability; it neither certifies an unbounded theorem nor observes Palantir's proprietary implementation.

## Publication boundary

The research snapshot and reference design are public; private dialogues and archival documents are withheld. Public sources checked on 27 December 2026 are not retroactively attributed to the August cutoff. The investigation is open to correction; see [contribution guidance](CONTRIBUTING.md) and [release notes](RELEASE.md). Public visibility does not grant an open-source license: no new license has been assigned.

Independent research. Not affiliated with or endorsed by Palantir Technologies.
