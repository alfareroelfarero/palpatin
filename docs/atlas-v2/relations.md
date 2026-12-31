[PALPATINE](../../README.md) / [Русский](relations.ru.md)

# 36 relationships and their evidence

**Can an assistant call a tool?** O-003 describes configured tools. That supports a description of I10. It leaves the exact route from object queries into the assistant’s context (I08) open. Both rows cite the same observations.

The section identifies the kind of relationship. The last two columns track review of individual observations. A reviewed document may only supply background, even for the unknown I22. Click an observation for its scope and source. Arrows denote logical direction. A01–A04 are illustrative participants.

**Peering scope (I24–I26):** I24 is mapped source data V20 → A04 in one direction, under support conditions. I25 is configured outgoing action-data synchronization V20 → A04; I26 is incoming action data A04 → V20 only where bidirectional action peering is configured. Eventual consistency and acknowledgment retries apply to the described action-data contract; neither establishes global transaction semantics or a private conflict-resolution algorithm. See [O-005](../EVIDENCE_MAP.md#o-005).

| Classification | Total | At least one reviewed | All pending |
|---|---:|---:|---:|
| [Description](#description) | 18 | 6 | 12 |
| [Hypothesis](#hypothesis) | 12 | 7 | 5 |
| [Illustration](#illustration) | 5 | 2 | 3 |
| [Unknown](#unknown) | 1 | 1 | 0 |

## Description

| ID | From | To | Reviewed | Pending |
|---|---|---|---|---|
| I03 | V02 · Datasets | V03 · Pipelines | — | [O-070](../EVIDENCE_MAP.md#o-070), [O-080](../EVIDENCE_MAP.md#o-080) |
| I06 | V05 · Index coordination | V22 · Backend generation | [O-002](../EVIDENCE_MAP.md#o-002) | [O-085](../EVIDENCE_MAP.md#o-085), [O-087](../EVIDENCE_MAP.md#o-087) |
| I07 | V22 · Backend generation | V06 · Object queries | — | [O-085](../EVIDENCE_MAP.md#o-085), [O-091](../EVIDENCE_MAP.md#o-091) |
| I10 | V10 · Configured assistant | V12 · Tools & functions | [O-003](../EVIDENCE_MAP.md#o-003) | [O-063](../EVIDENCE_MAP.md#o-063) |
| I11 | V12 · Tools & functions | V07 · Object actions | — | [O-093](../EVIDENCE_MAP.md#o-093), [O-094](../EVIDENCE_MAP.md#o-094) |
| I12 | V07 · Object actions | V05 · Index coordination | — | [O-084](../EVIDENCE_MAP.md#o-084), [O-087](../EVIDENCE_MAP.md#o-087) |
| I13 | V08 · Stream contracts | V05 · Index coordination | [O-002](../EVIDENCE_MAP.md#o-002) | [O-088](../EVIDENCE_MAP.md#o-088) |
| I14 | V09 · Compute allocation | V03 · Pipelines | — | [O-102](../EVIDENCE_MAP.md#o-102), [O-103](../EVIDENCE_MAP.md#o-103) |
| I15 | V14 · Identity federation | V15 · Authorization | — | [O-051](../EVIDENCE_MAP.md#o-051), [O-106](../EVIDENCE_MAP.md#o-106), [O-107](../EVIDENCE_MAP.md#o-107) |
| I18 | V13 · Automation effects | V07 · Object actions | — | [O-053](../EVIDENCE_MAP.md#o-053), [O-054](../EVIDENCE_MAP.md#o-054), [O-055](../EVIDENCE_MAP.md#o-055) |
| I19 | V03 · Pipelines | V16 · Lineage & telemetry | — | [O-072](../EVIDENCE_MAP.md#o-072), [O-080](../EVIDENCE_MAP.md#o-080), [O-090](../EVIDENCE_MAP.md#o-090) |
| I20 | V02 · Datasets | V17 · Retention & recovery | — | [O-071](../EVIDENCE_MAP.md#o-071), [O-104](../EVIDENCE_MAP.md#o-104) |
| I24 | V20 · Ontology peering | A04 · Peer enrollment | [O-005](../EVIDENCE_MAP.md#o-005) | [O-098](../EVIDENCE_MAP.md#o-098) |
| I25 | V20 · Ontology peering | A04 · Peer enrollment | [O-005](../EVIDENCE_MAP.md#o-005) | [O-098](../EVIDENCE_MAP.md#o-098) |
| I26 | A04 · Peer enrollment | V20 · Ontology peering | [O-005](../EVIDENCE_MAP.md#o-005) | — |
| I28 | V24 · Transport interfaces | V06 · Object queries | — | [O-095](../EVIDENCE_MAP.md#o-095) |
| I35 | V27 · Developer tooling | V18 · Release workflow | — | [O-064](../EVIDENCE_MAP.md#o-064), [O-075](../EVIDENCE_MAP.md#o-075) |
| I36 | V28 · Resource catalog | V15 · Authorization | — | [O-077](../EVIDENCE_MAP.md#o-077), [O-106](../EVIDENCE_MAP.md#o-106) |

## Hypothesis

| ID | From | To | Reviewed | Pending |
|---|---|---|---|---|
| I02 | V01 · Connectors | V02 · Datasets | — | [O-069](../EVIDENCE_MAP.md#o-069), [O-070](../EVIDENCE_MAP.md#o-070) |
| I04 | V03 · Pipelines | V05 · Index coordination | [O-002](../EVIDENCE_MAP.md#o-002) | [O-087](../EVIDENCE_MAP.md#o-087) |
| I05 | V04 · Schema & metadata | V05 · Index coordination | [O-001](../EVIDENCE_MAP.md#o-001) | [O-085](../EVIDENCE_MAP.md#o-085), [O-087](../EVIDENCE_MAP.md#o-087) |
| I08 | V06 · Object queries | V10 · Configured assistant | [O-003](../EVIDENCE_MAP.md#o-003) | [O-063](../EVIDENCE_MAP.md#o-063) |
| I09 | V10 · Configured assistant | V11 · Retrieval & context | — | [O-061](../EVIDENCE_MAP.md#o-061), [O-112](../EVIDENCE_MAP.md#o-112) |
| I16 | V15 · Authorization | V06 · Object queries | [O-001](../EVIDENCE_MAP.md#o-001) | [O-106](../EVIDENCE_MAP.md#o-106) |
| I17 | V15 · Authorization | V07 · Object actions | [O-001](../EVIDENCE_MAP.md#o-001) | [O-106](../EVIDENCE_MAP.md#o-106) |
| I27 | V21 · Embedded/offline | V04 · Schema & metadata | — | [O-073](../EVIDENCE_MAP.md#o-073) |
| I29 | V23 · Evaluation surfaces | V10 · Configured assistant | — | [O-044](../EVIDENCE_MAP.md#o-044), [O-096](../EVIDENCE_MAP.md#o-096) |
| I32 | V20 · Ontology peering | V13 · Automation effects | [O-005](../EVIDENCE_MAP.md#o-005) | [O-053](../EVIDENCE_MAP.md#o-053) |
| I33 | V25 · Object identity | V04 · Schema & metadata | [O-005](../EVIDENCE_MAP.md#o-005) | [O-009](../EVIDENCE_MAP.md#o-009) |
| I34 | V26 · Model development | V10 · Configured assistant | — | [O-083](../EVIDENCE_MAP.md#o-083), [O-060](../EVIDENCE_MAP.md#o-060) |

## Illustration

| ID | From | To | Reviewed | Pending |
|---|---|---|---|---|
| I01 | A01 · Inventory operator | V01 · Connectors | — | [O-070](../EVIDENCE_MAP.md#o-070) |
| I21 | A02 · Maintainer | V18 · Release workflow | — | [O-074](../EVIDENCE_MAP.md#o-074) |
| I23 | V19 · Apollo Hub–Spoke | A03 · Managed environment | [O-004](../EVIDENCE_MAP.md#o-004) | — |
| I30 | V06 · Object queries | A01 · Inventory operator | — | [O-091](../EVIDENCE_MAP.md#o-091) |
| I31 | A01 · Inventory operator | V07 · Object actions | [O-001](../EVIDENCE_MAP.md#o-001) | [O-084](../EVIDENCE_MAP.md#o-084) |

## Unknown

| ID | From | To | Reviewed | Pending |
|---|---|---|---|---|
| I22 | V18 · Release workflow | V19 · Apollo Hub–Spoke | [O-004](../EVIDENCE_MAP.md#o-004) | [O-074](../EVIDENCE_MAP.md#o-074) |

[Payloads and failure cases](../../reconstruction/system/interface_matrix.md) · [Observation register](../../evidence/observations.json) · [Generator](../../scripts/research_guide.py)
