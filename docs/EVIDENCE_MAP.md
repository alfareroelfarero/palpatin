# Evidence and hypotheses

[Overview](../README.md) · [Atlas](ATLAS.md) · [Claim data](../reconstruction/CLAIMS.json) · [Observation data](../evidence/observations.json) · [Source index](../evidence/source-index.json)

The hypotheses describe the investigation as of 23 August 2026. The documentation checks took place on 27 December 2026. A later observation can constrain an explanation without establishing when that behavior first appeared.

## Public observations

These five observations share one publisher. Each identifies a section of a public document. Linked hypotheses may extend beyond what that document establishes.

| Document | Observation | Related claims |
|---|---|---|
| [Ontology](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) | [O-001](#o-001) | [C-001](#c-001) [C-002](#c-002) [C-003](#c-003) [C-004](#c-004) [C-005](#c-005) [C-017](#c-017) [C-023](#c-023) |
| [Indexing](https://www.palantir.com/docs/foundry/object-indexing/overview) | [O-002](#o-002) | [C-004](#c-004) [C-006](#c-006) [C-007](#c-007) [C-008](#c-008) [C-009](#c-009) [C-012](#c-012) [C-013](#c-013) [C-023](#c-023) |
| [Pro-code agents](https://www.palantir.com/docs/foundry/agents/overview) | [O-003](#o-003) | [C-015](#c-015) [C-017](#c-017) |
| [Apollo](https://www.palantir.com/docs/apollo/core/overview) | [O-004](#o-004) | [C-003](#c-003) [C-019](#c-019) |
| [Ontology peering](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) | [O-005](#o-005) | [C-003](#c-003) [C-012](#c-012) [C-020](#c-020) [C-023](#c-023) |

### O-001

Palantir's public architecture description combines data, logic, actions and security in its Ontology and distinguishes language, engine and tooling.

**Scope**  Describes published architecture concepts, not private component topology or proof of a universal transaction domain.

[Read the original section · How the Ontology models decisions; The Ontology Language, Ontology Engine, and Ontology Toolchain](https://www.palantir.com/docs/foundry/architecture-center/ontology-system)

### O-002

The OSv2 indexing documentation identifies Object Data Funnel as the orchestration service for batch and streaming pipelines, and lists direct datasources as an option for low-latency writes.

**Scope**  Establishes documented indexing interfaces only; does not establish Highbury internals, crash recovery or exact cutover implementation.

[Read the original section · Indexing](https://www.palantir.com/docs/foundry/object-indexing/overview)

### O-003

Public pro-code agent documentation describes custom Foundry code published as a function, Ontology binding, tool configuration and scoped authentication.

**Scope**  Does not establish generic production memory, model-routing or hidden context construction.

[Read the original section · How pro-code agents work; Key capabilities](https://www.palantir.com/docs/foundry/agents/overview)

### O-004

The public Apollo architecture describes Hubs issuing Plans and Spoke Control Planes reporting observed state and executing Plans; orchestration uses release catalog and environment constraints.

**Scope**  The document explicitly describes constraint-based choices rather than one target version; exact deployment internals and rollback transaction semantics remain unknown.

[Read the original section · Technical overview; Hubs; Spokes](https://www.palantir.com/docs/apollo/core/overview)

### O-005

Ontology peering documentation describes synchronization of object and link types across enrollments, with object identifiers translated and properties mapped across peer connections.

**Scope**  Does not establish offline local storage, conflict resolution or convergence algorithms.

[Read the original section · Ontology peering; Object references and mappings](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview)

## Hypotheses

The 24 entries below retain the original wording, assessment and alternatives. Each source ID links to a research lead. Only the five records above document a page check. An empty observation field means that no specific published observation has been linked.

| ID | Topic | Status | Observations |
|---|---|---|---|
| [C-001](#c-001) | system | hypothesis | [O-001](#o-001) |
| [C-002](#c-002) | graphs | hypothesis | [O-001](#o-001) |
| [C-003](#c-003) | loops | hypothesis | [O-001](#o-001) [O-004](#o-004) [O-005](#o-005) |
| [C-004](#c-004) | ontology | hypothesis | [O-001](#o-001) [O-002](#o-002) |
| [C-005](#c-005) | entity-resolution | hypothesis | [O-001](#o-001) |
| [C-006](#c-006) | indexing | hypothesis | [O-002](#o-002) |
| [C-007](#c-007) | backend | hypothesis | [O-002](#o-002) |
| [C-008](#c-008) | highbury | hypothesis | [O-002](#o-002) |
| [C-009](#c-009) | cutover | hypothesis | [O-002](#o-002) |
| [C-010](#c-010) | query | hypothesis | — |
| [C-011](#c-011) | optimizer | hypothesis | — |
| [C-012](#c-012) | transport | hypothesis | [O-002](#o-002) [O-005](#o-005) |
| [C-013](#c-013) | streams | hypothesis | [O-002](#o-002) |
| [C-014](#c-014) | rpc | hypothesis | — |
| [C-015](#c-015) | agent | hypothesis | [O-003](#o-003) |
| [C-016](#c-016) | memory | unknown | — |
| [C-017](#c-017) | security | hypothesis | [O-001](#o-001) [O-003](#o-003) |
| [C-018](#c-018) | versions | hypothesis | — |
| [C-019](#c-019) | delivery | hypothesis | [O-004](#o-004) |
| [C-020](#c-020) | edge | hypothesis | [O-005](#o-005) |
| [C-021](#c-021) | lifecycle | hypothesis | — |
| [C-022](#c-022) | organization | hypothesis | — |
| [C-023](#c-023) | consistency | hypothesis | [O-001](#o-001) [O-002](#o-002) [O-005](#o-005) |
| [C-024](#c-024) | model routing | unknown | — |

### C-001

**SYSTEM · HYPOTHESIS**

A governed operational cycle is a parsimonious representation of the platform.

| Review question | Registered answer |
|---|---|
| What else could explain it? | A collection of loosely integrated applications · A data platform with separate decision services |
| What would we expect? | Public contracts exhibit data-to-action feedback with traceable permissions. |
| What would contradict it? | Applicable contracts show no supported link between decisions and effects. |
| Where should we look next? | Versioned action and workflow docs. |
| Related observations | [O-001](#o-001) |
| Public leads | [S-058](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-117](https://www.palantir.com/docs/foundry/platform-overview) |

[Back to the claim index](#hypotheses)

### C-002

**GRAPHS · HYPOTHESIS**

Four coupled graphs are a conceptual decomposition, not four physical stores.

| Review question | Registered answer |
|---|---|
| What else could explain it? | One graph with multiple edge types · Several federated metadata services |
| What would we expect? | Resources can be correlated with semantic, lineage and execution identifiers. |
| What would contradict it? | The decomposition cannot represent a demonstrated cross-domain relation. |
| Where should we look next? | Resource and action/lineage API schemas. |
| Related observations | [O-001](#o-001) |
| Public leads | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) [S-091](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) [S-124](https://www.palantir.com/docs/foundry/workflow-lineage/overview) |

[Back to the claim index](#hypotheses)

### C-003

**LOOPS · HYPOTHESIS**

Five coupled control loops explain the reported system behavior.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Independent control loops without common coordinator · Additional domain-specific loops |
| What would we expect? | Observable outcomes, release states, edge reconciliation and deletion acknowledgements can be related. |
| What would contradict it? | A demonstrated loop cannot fit the abstraction without unsupported assumptions. |
| Where should we look next? | Public delivery, lifecycle and offline contracts. |
| Related observations | [O-001](#o-001) [O-004](#o-004) [O-005](#o-005) |
| Public leads | [S-052](https://www.palantir.com/docs/apollo/core/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |

[Back to the claim index](#hypotheses)

### C-004

**ONTOLOGY · HYPOTHESIS**

Logical semantics and physical object representations should be modeled separately.

| Review question | Registered answer |
|---|---|
| What else could explain it? | A tightly bound single backend · A logical layer with multiple independently implemented backends |
| What would we expect? | Schema changes and serving representation versions can differ. |
| What would contradict it? | Applicable documentation establishes inseparable logical and physical lifecycle. |
| Where should we look next? | Versioned Ontology and object-backend documentation. |
| Related observations | [O-001](#o-001) [O-002](#o-002) |
| Public leads | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-005

**ENTITY-RESOLUTION · HYPOTHESIS**

Semantic mapping and identity resolution are reported parts of onboarding operational entities.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Deterministic mapping only · Customer-specific probabilistic matching |
| What would we expect? | Public interfaces expose mapping and identity matching boundaries. |
| What would contradict it? | A scope-matched primary source excludes separate identity resolution. |
| Where should we look next? | Public mapping and entity resolution contracts. |
| Related observations | [O-001](#o-001) |
| Public leads | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-084](https://www.palantir.com/docs/foundry/data-integration/overview) |

[Back to the claim index](#hypotheses)

### C-006

**INDEXING · HYPOTHESIS**

Funnel is hypothesized as a semantic-to-physical materialization coordinator.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Independent per-backend indexers · A control-plane scheduler delegating compilation |
| What would we expect? | Versioned changes can be related to materialization updates. |
| What would contradict it? | Public protocol shows Funnel does not coordinate these changes in the claimed scope. |
| Where should we look next? | Versioned troubleshooting and service contract. |
| Related observations | [O-002](#o-002) |
| Public leads | [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-007

**BACKEND · HYPOTHESIS**

OSv2 is described as an object-backend generation with separate indexing/query concerns.

| Review question | Registered answer |
|---|---|
| What else could explain it? | One integrated engine with separated interfaces · Federated physical engines |
| What would we expect? | Index and query states have different observable contracts. |
| What would contradict it? | Applicable primary contract denies or contradicts the separation. |
| Where should we look next? | OSv2 documentation and version-specific boundaries. |
| Related observations | [O-002](#o-002) |
| Public leads | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-008

**HIGHBURY · HYPOTHESIS**

Highbury is reported as a physical backend identity; its storage engine is unknown.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Dedicated storage engine · Service abstraction over another engine |
| What would we expect? | A public resource/type identifier can coexist with distinct indexing or query state. |
| What would contradict it? | Applicable primary documentation establishes a different identity or scope. |
| Where should we look next? | Versioned backend identity and resource type evidence. |
| Related observations | [O-002](#o-002) |
| Public leads | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-009

**CUTOVER · HYPOTHESIS**

Index replacement can use independently versioned active/replacement representations.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Atomic pointer swap · Scoped dual-read or phased routing |
| What would we expect? | Public transition states show active and replacement pipelines before cutover. |
| What would contradict it? | A precise same-version contract rules out simultaneous representations. |
| Where should we look next? | Documented pipeline migration transitions and recovery. |
| Related observations | [O-002](#o-002) |
| Public leads | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-010

**QUERY · HYPOTHESIS**

Capability routing and resource scheduling are distinct analytical responsibilities.

| Review question | Registered answer |
|---|---|
| What else could explain it? | One scheduler/planner process · Distributed routers and compute-specific schedulers |
| What would we expect? | Plan choice and queue/permit state are separately observable. |
| What would contradict it? | Applicable primary evidence shows no distinct planning or scheduling decision. |
| Where should we look next? | Query interfaces, scheduling documentation and patent applicability. |
| Related observations | None linked |
| Public leads | [S-106](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) |

[Back to the claim index](#hypotheses)

### C-011

**OPTIMIZER · HYPOTHESIS**

A sample-based cost model is a candidate optimizer mechanism, not demonstrated production behavior.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Rule-based routing · Statistics-based cost model without sampling |
| What would we expect? | Public trace or documentation identifies sample estimates affecting plan selection. |
| What would contradict it? | A versioned primary source excludes sampled costing for defined query path. |
| Where should we look next? | Patent family and independent deployment-specific public docs. |
| Related observations | None linked |
| Public leads | [S-035](https://patents.google.com/patent/US12561339B2/en) [S-036](https://patents.google.com/patent/US12572545B2/en) [S-037](https://patents.google.com/patent/US12585648B2/en) [S-038](https://patents.google.com/patent/US20240354295A1/en) [S-039](https://patents.google.com/patent/US20240354325A1/en) [S-040](https://patents.google.com/patent/US20240354326A1/en) [S-041](https://patents.google.com/patent/US20240403103A1/en) [S-042](https://patents.google.com/patent/US20240403396A1/en) [S-043](https://patents.google.com/patent/US20240420258A1/en) [S-044](https://patents.google.com/patent/US20250110753A1/en) [S-045](https://patents.google.com/patent/US20250110786A1/en) [S-046](https://patents.google.com/patent/US20250165857A1/en) [S-047](https://patents.google.com/patent/US20250199932A1/en) [S-048](https://patents.google.com/patent/US20250328533A1/en) [S-049](https://patents.google.com/patent/US20250384290A1/en) [S-050](https://patents.google.com/patent/US20260017112A1/en) [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) |

[Back to the claim index](#hypotheses)

### C-012

**TRANSPORT · HYPOTHESIS**

Specialized transports with distinct consistency domains are a plausible reconstruction.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Shared broker with adapters · Multiple brokers and RPC |
| What would we expect? | Different public contracts expose different ordering and recovery guarantees. |
| What would contradict it? | Same-scope evidence establishes a single guaranteed ordering and transaction domain. |
| Where should we look next? | Versioned stream, RPC and workflow contracts. |
| Related observations | [O-002](#o-002) [O-005](#o-005) |
| Public leads | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-110](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) |

[Back to the claim index](#hypotheses)

### C-013

**STREAMS · HYPOTHESIS**

Partitioned streams and checkpointed processing are reported as observable mechanisms.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Alternative stateful stream processor · Batch replay with change logs |
| What would we expect? | Versioned stream interfaces expose offsets and recovery state. |
| What would contradict it? | Applicable evidence rules out the named mechanism in that scope. |
| Where should we look next? | Published streaming interface, OSS and release docs. |
| Related observations | [O-002](#o-002) |
| Public leads | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |

[Back to the claim index](#hypotheses)

### C-014

**RPC · HYPOTHESIS**

Conjure/Dialogue are reported as typed RPC mechanisms.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Alternative protocol for some services · Generated client over other transport |
| What would we expect? | Public contract/client code identifies typed requests and errors. |
| What would contradict it? | Verified code shows the claim does not apply to specified boundary. |
| Where should we look next? | Public OSS repositories and versioned API examples. |
| Related observations | None linked |
| Public leads | None recorded |

[Back to the claim index](#hypotheses)

### C-015

**AGENT · HYPOTHESIS**

An agent can be represented as versioned permissioned actor using operational tools.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Standalone orchestration service with remote ontology adapters · Mostly stateless model invocations with persisted traces |
| What would we expect? | Version/session identities, action permissions and tool traces correlate. |
| What would contradict it? | Applicable source establishes incompatible version/identity behavior. |
| Where should we look next? | Agent/session/tool documentation. |
| Related observations | [O-003](#o-003) |
| Public leads | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-077](https://www.palantir.com/docs/foundry/chatbot-studio/tools) [S-108](https://www.palantir.com/docs/foundry/ontology-mcp) [S-109](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) |

[Back to the claim index](#hypotheses)

### C-016

**MEMORY · UNKNOWN**

No single generic long-term agent memory mechanism is established.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Ontology-backed memory · External retrieval · Session-only persistence · Hybrid memory |
| What would we expect? | Public contracts would distinguish write, retrieval, lifecycle and session boundaries. |
| What would contradict it? | A scope-matched primary description establishes a specific generic mechanism. |
| Where should we look next? | Versioned memory API or implementation documentation. |
| Related observations | None linked |
| Public leads | [S-075](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) [S-076](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) [S-112](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) |

[Back to the claim index](#hypotheses)

### C-017

**SECURITY · HYPOTHESIS**

Identity and authorization enter query and allowed-action semantics.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Central authorization service · Per-domain authorization with common policy inputs |
| What would we expect? | Allowed query/tool results differ across documented authorization contexts. |
| What would contradict it? | Applicable contract proves authorization is absent on a particular claimed boundary. |
| Where should we look next? | Public policy, filter and action authorization specifications. |
| Related observations | [O-001](#o-001) [O-003](#o-003) |
| Public leads | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-065](https://www.palantir.com/docs/foundry/authentication/overview) [S-122](https://www.palantir.com/docs/foundry/security/projects-and-roles) [S-123](https://www.palantir.com/docs/foundry/security/users-and-groups) |

[Back to the claim index](#hypotheses)

### C-018

**VERSIONS · HYPOTHESIS**

A version lattice is an abstraction for independently advancing resources.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Global coordinated epochs · Independent per-resource version vectors |
| What would we expect? | Public APIs expose independently varying schema/data/agent/release versions. |
| What would contradict it? | An applicable primary contract enforces one global version for all represented resources. |
| Where should we look next? | Versioned resource and schema contracts. |
| Related observations | None linked |
| Public leads | [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) [S-092](https://www.palantir.com/docs/foundry/global-branching/overview) [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) |

[Back to the claim index](#hypotheses)

### C-019

**DELIVERY · HYPOTHESIS**

Desired/reported deployment state is a candidate model for release control.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Central rollout controller · Hierarchical reconciliation agents |
| What would we expect? | Public release/deployment state exposes promotion or rollback distinctions. |
| What would contradict it? | A scope-matched contract disproves desired/reported reconciliation. |
| Where should we look next? | Apollo public delivery and state descriptions. |
| Related observations | [O-004](#o-004) |
| Public leads | [S-012](https://github.com/palantir/fedstart-helm-charts/commit/39b6e8f64caa932bbd18c85d54022cb72ce4f915) [S-013](https://github.com/palantir/fedstart-helm-charts/commit/599264ebc74f2d4e0c8719b41cc0d7e8267a207f) [S-052](https://www.palantir.com/docs/apollo/core/overview) [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) |

[Back to the claim index](#hypotheses)

### C-020

**EDGE · HYPOTHESIS**

Local state plus deltas and reconciliation are a working model for offline behavior.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Server-log replay · Peer conflict resolution · Manual import |
| What would we expect? | Offline/online documentation distinguishes pending local effects and reconciliation. |
| What would contradict it? | Applicable source shows no local mutation or reconciliation for the claimed mode. |
| Where should we look next? | Public offline semantics and conflict examples. |
| Related observations | [O-005](#o-005) |
| Public leads | [S-004](https://blog.palantir.com/manufacturing-with-the-connected-edge-f8d8871ec437) [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) [S-114](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) |

[Back to the claim index](#hypotheses)

### C-021

**LIFECYCLE · HYPOTHESIS**

Distributed retention/deletion acknowledgement is a candidate lifecycle abstraction.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Central orchestrator · Independent handlers with periodic reconciliation |
| What would we expect? | Public procedures identify deletion/retention status and dependent resources. |
| What would contradict it? | A scope-matched contract contradicts distributed acknowledgement. |
| Where should we look next? | Public retention and lineage documentation. |
| Related observations | None linked |
| Public leads | [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) [S-120](https://www.palantir.com/docs/foundry/retention/overview) |

[Back to the claim index](#hypotheses)

### C-022

**ORGANIZATION · HYPOTHESIS**

Deployment friction may feed reusable primitives and coordinated releases.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Top-down roadmap only · Mixed decentralized feedback |
| What would we expect? | Dated public engineering histories connect field requirements with reusable capabilities. |
| What would contradict it? | A specific proposed historical causal chain is contradicted by dated provenance. |
| Where should we look next? | Public engineering accounts/release chronology. |
| Related observations | None linked |
| Public leads | [S-055](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities) [S-096](https://www.palantir.com/docs/foundry/marketplace/overview) |

[Back to the claim index](#hypotheses)

### C-023

**CONSISTENCY · HYPOTHESIS**

The architecture may have multiple distinct consistency domains rather than a global ACID boundary.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Shared transaction broker for a subset · Strong per-domain guarantees with asynchronous linkage |
| What would we expect? | Published contracts distinguish stream ordering, version checks and reconciliation. |
| What would contradict it? | Primary evidence establishes global atomicity across the claimed full scope. |
| Where should we look next? | Cross-domain consistency/transaction docs. |
| Related observations | [O-001](#o-001) [O-002](#o-002) [O-005](#o-005) |
| Public leads | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |

[Back to the claim index](#hypotheses)

### C-024

**MODEL ROUTING · UNKNOWN**

Dynamic model routing/fallback is unproven in the generic production path.

| Review question | Registered answer |
|---|---|
| What else could explain it? | Pinned per-session model · Static configured fallback · Dynamic policy router |
| What would we expect? | Published versioned configuration or fallback traces distinguish alternatives. |
| What would contradict it? | Direct scoped documentation establishes one mechanism. |
| Where should we look next? | Public model gateway and capability contracts. |
| Related observations | None linked |
| Public leads | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-074](https://www.palantir.com/docs/foundry/chatbot-studio/overview) [S-097](https://www.palantir.com/docs/foundry/model-studio) |

[Back to the claim index](#hypotheses)
