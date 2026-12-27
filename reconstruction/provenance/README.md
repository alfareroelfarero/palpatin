# Provenance atlas — PALPATINE research

This evidence graph answers **where an assertion came from**, not whether every architectural hypothesis is true. It is an independent, reproducible projection of the preserved public 1.4 register.

| Record | Count |
|---|---:|
| Public source pointers | 129 |
| Observations (5 reviewed, 107 proposed) | 112 |
| Registered claims (22 hypotheses, 2 unknown) | 24 |
| Open architecture questions | 12 |
| Alternative candidate nodes | 90 |
| Missing-assumption markers (not invented assumptions) | 36 |
| Independent design records (98 obligations + index) | 99 |
| Bounded local mathematical models | 17 |
| **Graph nodes / directed edges** | **519 / 526** |

All 24 claims and 12 open questions have explicit lineage and an evidence gap. 19 claims have contextual observations or proposals; five have only research leads. 100 observation records are not yet linked to a specific claim, and 16 source leads are graph-isolated. Retain them as leads, not proof. Zero reviewed edges establishing a hidden vendor mechanism; no confirmed deployment contradiction or supersession. This is coverage of the known register, not coverage of a vendor's closed architecture.

```mermaid
flowchart LR
  O["Observation O — reviewed / proposed"] -->|derived_from| S["Source S — original locator & access"]
  S -. public lead / context .-> C["Claim C — hypothesis / unknown"]
  O -. context only .-> C
  A["Alternative A"] -->|alternative_to| C
  C -->|requires| G["Assumption gap"]
  U["Unresolved question U"] -->|requires| G2["Assumption gap"]
  M["Own model M"] -->|own scope only| D["Independent design"]
```

- [Evidence graph](evidence_graph.json) · [claim lineage](claim_lineage.json) · [semantic projection](claim_semantics.json)
- [Timeline](timeline.md) · [machine-readable chronology](timeline.json) · [version dates](version_timeline.json)
- [Contradiction and dependency register](contradiction_register.json) · [public claim snapshot history](claim_history.json)

Typed `supports`, `contradicts` and `supersedes` are reserved for genuinely reviewed applicable propositions. No such edge is fabricated here. Multiple links with a common root cannot be counted as independent support. All previous statuses and source IDs retain their meaning.

## Reproduce

From the repository root, use a temporary output directory; no vendor access or credentials required.

```sh
python3 reconstruction/provenance/build_graph.py . /tmp/palp-graph
python3 reconstruction/provenance/validate_graph.py . reconstruction/provenance
python3 reconstruction/provenance/test_graph_guards.py . reconstruction/provenance
python3 reconstruction/provenance/validate_timeline.py . reconstruction/provenance
python3 reconstruction/provenance/test_timeline_guards.py . reconstruction/provenance
python3 reconstruction/provenance/validate_provenance.py . reconstruction/provenance
```

Historical timelines and exact timestamps are separate review records. Current documentation cannot establish when earlier functionality existed, and absence of an admitted mechanism is not an assertion that it does not exist. See [EWTAR](../../methodology/EWTAR_SPEC.md).
