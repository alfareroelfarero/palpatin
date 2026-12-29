# Interface matrix — logical relations

D = documented description; R = bounded reconstruction; I = illustrative sequence; U = unknown. Not internal network calls or a verified transaction domain. See [JSON](interface_matrix.json) for exact evidence and time fields.

| ID | From → to | Type | Payload | Scope / limit | Evidence |
|---|---|---|---|---|---|
| I01 | A01 → V01 | ILLUSTRATIVE | Fictional stock record | Sample business workflow; no deployed connection | O-070 / S-084 |
| I02 | V01 → V02 | BOUNDED_RECONSTRUCTION | Ingested record represented by dataset | Logical composition not universal invocation | O-069 / S-083, O-070 / S-084 |
| I03 | V02 → V03 | DOCUMENTED_CONTRACT | Dataset input and derived data requirements | Configured transform only | O-070 / S-084, O-080 / S-094 |
| I04 | V03 → V05 | BOUNDED_RECONSTRUCTION | Derived datasource | Possible sample composition not mandatory | O-002 / S-103, O-087 / S-101 |
| I05 | V04 → V05 | BOUNDED_RECONSTRUCTION | Schema and indexing configuration | Logical relationship not a protocol | O-001 / S-061, O-085 / S-099, O-087 / S-101 |
| I06 | V05 → V22 | DOCUMENTED_CONTRACT | Indexed representation | Documented batch pipeline scope, not global switch | O-002 / S-103, O-085 / S-099, O-087 / S-101 |
| I07 | V22 → V06 | DOCUMENTED_CONTRACT | Object query representation | Functional relationship not physical call | O-085 / S-099, O-091 / S-106 |
| I08 | V06 → V10 | BOUNDED_RECONSTRUCTION | Configured query context | Possible assistant workflow only | O-003 / S-054, O-063 / S-077 |
| I09 | V10 → V11 | BOUNDED_RECONSTRUCTION | Session and retrieval context | Separate documented product surfaces, no generic store | O-061 / S-075, O-112 / S-129 |
| I10 | V10 → V12 | DOCUMENTED_CONTRACT | Configured tool inputs/results | Supported tool configuration | O-003 / S-054, O-063 / S-077 |
| I11 | V12 → V07 | DOCUMENTED_CONTRACT | Preconfigured allowed action | Ontology MCP interface only | O-093 / S-108, O-094 / S-109 |
| I12 | V07 → V05 | DOCUMENTED_CONTRACT | User edits in indexed view | Documented batch scope, no global transaction | O-084 / S-098, O-087 / S-101 |
| I13 | V08 → V05 | DOCUMENTED_CONTRACT | Configured stream updates | Arrival ordering scoped, not global | O-002 / S-103, O-088 / S-102 |
| I14 | V09 → V03 | DOCUMENTED_CONTRACT | Eligible project compute usage | Queues non-universal, not spending cap | O-102 / S-118, O-103 / S-119 |
| I15 | V14 → V15 | DOCUMENTED_CONTRACT | Identity/group information | Authorization model not exact enforcement path | O-051 / S-065, O-106 / S-122, O-107 / S-123 |
| I16 | V15 → V06 | BOUNDED_RECONSTRUCTION | Logical authorization scope | Not a literal middleware call | O-001 / S-061, O-106 / S-122 |
| I17 | V15 → V07 | BOUNDED_RECONSTRUCTION | Permission scope | Not a single IAM server | O-001 / S-061, O-106 / S-122 |
| I18 | V13 → V07 | DOCUMENTED_CONTRACT | Configured effect/action request | Partial effects on timeout possible | O-053 / S-067, O-054 / S-068, O-055 / S-069 |
| I19 | V03 → V16 | DOCUMENTED_CONTRACT | Build check and lineage metadata | Visible resource-level scope | O-072 / S-086, O-080 / S-094, O-090 / S-105 |
| I20 | V02 → V17 | DOCUMENTED_CONTRACT | Dataset retention policy | Policy statement not measured deletion | O-071 / S-085, O-104 / S-120 |
| I21 | A02 → V18 | ILLUSTRATIVE | Fictional configuration revision | Software loop distinct from operations | O-074 / S-088 |
| I22 | V18 → V19 | UNKNOWN | Cross-product bridge unidentified | Context only; no proven direct API/transaction | O-004 / S-052, O-074 / S-088 |
| I23 | V19 → A03 | ILLUSTRATIVE | Fictional plan/report status | Scoped software-release example no actual execution | O-004 / S-052 |
| I24 | V20 → A04 | DOCUMENTED_CONTRACT | Mapped source data | Source data one direction; support conditions apply | O-005 / S-113, O-098 / S-114 |
| I25 | V20 → A04 | DOCUMENTED_CONTRACT | Configured action-data synchronization | Potential bidirectional exchange; eventual consistency scoped to action data | O-005 / S-113, O-098 / S-114 |
| I26 | A04 → V20 | DOCUMENTED_CONTRACT | Configured incoming action data | Only where bidirectional action peering configured | O-005 / S-113 |
| I27 | V21 → V04 | BOUNDED_RECONSTRUCTION | Local object subset on reconnect | Not equivalent to cross-enrollment peer interface | O-073 / S-087 |
| I28 | V24 → V06 | DOCUMENTED_CONTRACT | Object set subscription/update | Subscription contract only, not durable global log | O-095 / S-110 |
| I29 | V23 → V10 | BOUNDED_RECONSTRUCTION | Evaluation or hypothetical context | Configured assessment, not proven production evaluator | O-044 / S-057, O-096 / S-111 |
| I30 | V06 → A01 | ILLUSTRATIVE | Fictional inventory query result | Sample only | O-091 / S-106 |
| I31 | A01 → V07 | ILLUSTRATIVE | Human reviewed sample stock request | No external effect or production action | O-001 / S-061, O-084 / S-098 |
| I32 | V20 → V13 | BOUNDED_RECONSTRUCTION | Possible configured update-driven automation | Not universal; duplicates possible | O-005 / S-113, O-053 / S-067 |
| I33 | V25 → V04 | BOUNDED_RECONSTRUCTION | Typed identifier or mapped reference | No real-world identity matching guarantee | O-009 / S-014, O-005 / S-113 |
| I34 | V26 → V10 | BOUNDED_RECONSTRUCTION | Candidate configured model asset | No proven universal route or fallback | O-083 / S-097, O-060 / S-074 |
| I35 | V27 → V18 | DOCUMENTED_CONTRACT | Versioned resource packaging | Supported Foundry tooling only | O-064 / S-078, O-075 / S-089 |
| I36 | V28 → V15 | DOCUMENTED_CONTRACT | Project access boundary | Discretionary grants and mandatory controls distinct | O-077 / S-091, O-106 / S-122 |
