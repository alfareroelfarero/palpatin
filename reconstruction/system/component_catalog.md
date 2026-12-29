# Logical component catalog / Каталог логических компонентов

These are projections of public descriptions, not an internal service list. All private owner, version and deployment validity fields remain UNKNOWN. A proposed source observation remains proposed. See machine-readable [system map](system_map.json) and [interface matrix](interface_matrix.json).

## V01 — Data connectivity

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented connection and ingestion capabilities
- **why:** Acquire business records
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Authorized external record and connector configuration
- **process:** Configured batch, microbatch or stream ingestion
- **outputs:** Ingested records
- **state:** Connector and connection configuration; storage implementation unknown
- **failure:** Source or credential unavailable; no guarantee of delivery
- **lifecycle:** Configured credential renewal and source changes
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned connector documentation contradicts named supported mode
- **Alternatives:** Batch or streaming depending on source
- **Relationships:** I01, I02
- **Evidence:** [O-067](https://www.palantir.com/docs/foundry/data-connection/architecture) / S-081 / E-0067 (PROPOSED_SOURCE_OBSERVATION); [O-068](https://www.palantir.com/docs/foundry/data-connection/oidc) / S-082 / E-0068 (PROPOSED_SOURCE_OBSERVATION); [O-070](https://www.palantir.com/docs/foundry/data-integration/overview) / S-084 / E-0070 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-001
- **Unknown references:** physical/private boundary remains UNKNOWN

## V02 — Dataset abstraction

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Dataset/file and branch-scoped transaction contract
- **why:** Represent source data revisions
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Files and declared operation
- **process:** Snapshot, append, update or delete in dataset scope
- **outputs:** Branch-specific dataset view
- **state:** Dataset version; physical layout not inferred
- **failure:** Cross-dataset failure semantics unknown
- **lifecycle:** Dataset transaction types and branch revisions
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Applicable cross-dataset guarantee explicitly defines boundary
- **Alternatives:** Independent stores or shared coordination; undecided
- **Relationships:** I02, I03, I20
- **Evidence:** [O-069](https://www.palantir.com/docs/foundry/data-integration/datasets) / S-083 / E-0069 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-023
- **Unknown references:** U-04

## V03 — Pipeline computation

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Transform and validate data
- **why:** Prepare usable business records
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Source datasets and transform configuration
- **process:** Configured transforms and data requirements
- **outputs:** Derived datasets and check outcomes
- **state:** Transform, UDF and model version references
- **failure:** Configured check can stop build
- **lifecycle:** Build and versioned reuse
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Version-specific transform contract contradicts supported operations
- **Alternatives:** Several execution engines; internal routing unknown
- **Relationships:** I03, I04, I14, I19
- **Evidence:** [O-070](https://www.palantir.com/docs/foundry/data-integration/overview) / S-084 / E-0070 (PROPOSED_SOURCE_OBSERVATION); [O-080](https://www.palantir.com/docs/foundry/maintaining-pipelines/define-data-expectations) / S-094 / E-0080 (PROPOSED_SOURCE_OBSERVATION); [O-100](https://www.palantir.com/docs/foundry/pipeline-builder/transforms-overview) / S-116 / E-0100 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-010
- **Unknown references:** physical/private boundary remains UNKNOWN

## V04 — Ontology language and metadata

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Logical object, property, relationship and metadata concepts
- **why:** Describe business entities
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Schema and mappings
- **process:** Resolve published object definitions
- **outputs:** Logical object types and interfaces
- **state:** Metadata concepts; canonical storage undisclosed
- **failure:** Invalid contract or incompatible schema; precise behavior unknown
- **lifecycle:** Schema evolution
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Published version-specific contract establishes different logical semantics
- **Alternatives:** Multiple metadata implementations
- **Relationships:** I05, I27, I33
- **Evidence:** [O-001](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) / S-061 / E-0001 (PUBLISHED_CONTRACT_OBSERVED); [O-085](https://www.palantir.com/docs/foundry/object-backend/overview) / S-099 / E-0085 (PROPOSED_SOURCE_OBSERVATION); [O-016](https://github.com/palantir/osdk-ts/commit/90cce42b539446c8d23c4ecdfd724664d8ddf555) / S-021 / E-0016 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-004, C-005
- **Unknown references:** U-11

## V05 — Object data indexing orchestration

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Funnel documented indexing coordination
- **why:** Make supported source data queryable
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured datasource and edits
- **process:** Documented batch or streaming stages, not global cutover
- **outputs:** Indexed representations
- **state:** Job/checkpoint and replacement concepts; storage unknown
- **failure:** Retryable/terminal jobs; late input scoped to streaming
- **lifecycle:** Live and replacement batch pipelines; coexistence documented but atomic cutover unknown
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Documented scoped cutover guarantees distinguish alternatives
- **Alternatives:** Several internal publication and recovery strategies
- **Relationships:** I04, I05, I06, I12, I13
- **Evidence:** [O-002](https://www.palantir.com/docs/foundry/object-indexing/overview) / S-103 / E-0002 (PUBLISHED_CONTRACT_OBSERVED); [O-085](https://www.palantir.com/docs/foundry/object-backend/overview) / S-099 / E-0085 (PROPOSED_SOURCE_OBSERVATION); [O-086](https://www.palantir.com/docs/foundry/object-indexing/faq) / S-100 / E-0086 (PROPOSED_SOURCE_OBSERVATION); [O-087](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) / S-101 / E-0087 (PROPOSED_SOURCE_OBSERVATION); [O-088](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) / S-102 / E-0088 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-006, C-009
- **Unknown references:** U-02, U-04

## V06 — Object query interface

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Object-set query and supported execution limits
- **why:** Read typed business objects
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Authorized query and continuation token
- **process:** Documented tiered execution and paging
- **outputs:** Objects or continuation response
- **state:** No internal plan/cache inference
- **failure:** Limit or partial page; continuation governs completion
- **lifecycle:** Query contract and backend version
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned diagnostic or query plan explicitly distinguishes mechanisms
- **Alternatives:** Rules, statistics or sampled optimization; unknown
- **Relationships:** I07, I08, I16, I28, I30
- **Evidence:** [O-085](https://www.palantir.com/docs/foundry/object-backend/overview) / S-099 / E-0085 (PROPOSED_SOURCE_OBSERVATION); [O-091](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) / S-106 / E-0091 (PROPOSED_SOURCE_OBSERVATION); [O-012](https://github.com/palantir/osdk-ts/commit/4ae6d8b05943ad4e16388c8c6649d0abcf1185f6) / S-017 / E-0012 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-007, C-010, C-011
- **Unknown references:** U-03

## V07 — Ontology Actions interface

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Configured action and object edits
- **why:** Record an authorized business change
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Action parameters and applicable access context
- **process:** Validate configured action and submit edits
- **outputs:** Action result or scoped error
- **state:** Action type configuration; internal commit unknown
- **failure:** Invalid parameters or failed effect; no global atomicity
- **lifecycle:** Action versions and edit APIs
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Published contract contradicts scoped edit behavior
- **Alternatives:** Separate effect and edit mechanisms
- **Relationships:** I11, I12, I17, I18, I31
- **Evidence:** [O-001](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) / S-061 / E-0001 (PUBLISHED_CONTRACT_OBSERVED); [O-084](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) / S-098 / E-0084 (PROPOSED_SOURCE_OBSERVATION); [O-018](https://github.com/palantir/osdk-ts/commit/e9d7ffac18c24515538279658b853d6d4457db79) / S-023 / E-0018 (PROPOSED_SOURCE_OBSERVATION); [O-053](https://www.palantir.com/docs/foundry/automate/effect-logic) / S-067 / E-0053 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-017, C-023
- **Unknown references:** U-04

## V08 — Stream data contract

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented partition/order and CDC semantics
- **why:** Represent updates
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Keyed stream records
- **process:** Partitioned processing and scoped dedup/current-state view
- **outputs:** Stream output or current view
- **state:** Offsets/checkpoints concept not global state
- **failure:** Arrival order differs from event time; limitations scoped
- **lifecycle:** Configured stream and job versions
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scoped ordering contract distinguishes behavior
- **Alternatives:** Multiple transports; no universal broker claim
- **Relationships:** I13
- **Evidence:** [O-056](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) / S-070 / E-0056 (PROPOSED_SOURCE_OBSERVATION); [O-088](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) / S-102 / E-0088 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-012, C-013
- **Unknown references:** U-08

## V09 — Compute resource allocation

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Usage accounting and resource queue concepts
- **why:** Bound supported workload concurrency
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured project and eligible workload
- **process:** Apply documented queue/usage rules; some Funnel compute outside queue scope
- **outputs:** Admitted or delayed workload and usage data
- **state:** Queue configuration/usage; not a spending cap or scheduler algorithm
- **failure:** Limits; resource queue does not universally cover all jobs
- **lifecycle:** Policy and usage model version
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public versioned accounting/scheduler contract differentiates
- **Alternatives:** Several scheduling policies
- **Relationships:** I14
- **Evidence:** [O-091](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) / S-106 / E-0091 (PROPOSED_SOURCE_OBSERVATION); [O-092](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) / S-107 / E-0092 (PROPOSED_SOURCE_OBSERVATION); [O-102](https://www.palantir.com/docs/foundry/resource-management/overview) / S-118 / E-0102 (PROPOSED_SOURCE_OBSERVATION); [O-103](https://www.palantir.com/docs/foundry/resource-management/resource-queues) / S-119 / E-0103 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-010, C-011
- **Unknown references:** U-03

## V10 — AIP configured assistant

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Configured assistant/function/SDK surfaces
- **why:** Support human business decisions
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Authorized message and configured scope
- **process:** Invoke configured context/model/tool interface as documented
- **outputs:** Assistant response or tool result
- **state:** Configured app/session fields, not private runtime
- **failure:** Tool failure or auth error; exact retry scheme unknown
- **lifecycle:** Versioned function/configuration and session lifecycle
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Scoped documentation of session/route semantics
- **Alternatives:** Pinned or configurable models, routing unknown
- **Relationships:** I08, I09, I10, I29, I34
- **Evidence:** [O-003](https://www.palantir.com/docs/foundry/agents/overview) / S-054 / E-0003 (PUBLISHED_CONTRACT_OBSERVED); [O-057](https://www.palantir.com/docs/foundry/chatbot-studio/application-state) / S-071 / E-0057 (PROPOSED_SOURCE_OBSERVATION); [O-058](https://www.palantir.com/docs/foundry/chatbot-studio/commands-as-tools) / S-072 / E-0058 (PROPOSED_SOURCE_OBSERVATION); [O-059](https://www.palantir.com/docs/foundry/chatbot-studio/foundry-apis) / S-073 / E-0059 (PROPOSED_SOURCE_OBSERVATION); [O-060](https://www.palantir.com/docs/foundry/chatbot-studio/overview) / S-074 / E-0060 (PROPOSED_SOURCE_OBSERVATION); [O-063](https://www.palantir.com/docs/foundry/chatbot-studio/tools) / S-077 / E-0063 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-015, C-024
- **Unknown references:** U-05, U-06

## V11 — Retrieval and session context

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented retrieval, logs and Agent Stack session context
- **why:** Return relevant business information
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured retrieval query/context items
- **process:** Retrieve source context or persist scoped session progress
- **outputs:** Context and trace items
- **state:** Documented session/context items; no generic durable memory claim
- **failure:** Missing context or failed retrieval; exact behavior unknown
- **lifecycle:** Session and configured resource lifecycle
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public specific lifecycle showing generic memory reads/writes
- **Alternatives:** Session-only, explicit memory, retrieval or hybrid
- **Relationships:** I09
- **Evidence:** [O-061](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) / S-075 / E-0061 (PROPOSED_SOURCE_OBSERVATION); [O-062](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) / S-076 / E-0062 (PROPOSED_SOURCE_OBSERVATION); [O-097](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) / S-112 / E-0097 (PROPOSED_SOURCE_OBSERVATION); [O-112](https://www.palantir.com/docs/foundry/aip/agent-stack) / S-129 / E-0112 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-016
- **Unknown references:** U-05, U-07

## V12 — Configured tools and functions

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Configured tool and function surfaces
- **why:** Provide bounded access to authorized actions and data
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Typed configured tool input
- **process:** Invoke an allowed tool under applicable scope
- **outputs:** Tool response
- **state:** Tool configuration not canonical business state
- **failure:** Unauthorized or failed call; exact internals undisclosed
- **lifecycle:** Tool configuration and API version
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scoped tool contract conflicts with stated support
- **Alternatives:** Different tool invocation protocols
- **Relationships:** I10, I11
- **Evidence:** [O-003](https://www.palantir.com/docs/foundry/agents/overview) / S-054 / E-0003 (PUBLISHED_CONTRACT_OBSERVED); [O-063](https://www.palantir.com/docs/foundry/chatbot-studio/tools) / S-077 / E-0063 (PROPOSED_SOURCE_OBSERVATION); [O-093](https://www.palantir.com/docs/foundry/ontology-mcp) / S-108 / E-0093 (PROPOSED_SOURCE_OBSERVATION); [O-094](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) / S-109 / E-0094 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-015, C-017
- **Unknown references:** U-05

## V13 — Automation effects

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented automation event and effect settings
- **why:** Track a routine business workflow
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured event and conditions
- **process:** Execute configured actions/effects inside published limits
- **outputs:** Effect results or failure
- **state:** Event/effect scope; no global transaction
- **failure:** Timeout may retain completed effects, retries scoped
- **lifecycle:** Configuration changes and documented retry/timeout behavior
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned cross-effect transaction/recovery documentation
- **Alternatives:** Effect-level or other coordination
- **Relationships:** I18, I32
- **Evidence:** [O-052](https://www.palantir.com/docs/foundry/automate/condition-settings) / S-066 / E-0052 (PROPOSED_SOURCE_OBSERVATION); [O-053](https://www.palantir.com/docs/foundry/automate/effect-logic) / S-067 / E-0053 (PROPOSED_SOURCE_OBSERVATION); [O-054](https://www.palantir.com/docs/foundry/automate/limits) / S-068 / E-0054 (PROPOSED_SOURCE_OBSERVATION); [O-055](https://www.palantir.com/docs/foundry/automate/retries) / S-069 / E-0055 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-001, C-003, C-023
- **Unknown references:** U-04

## V14 — Identity federation

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented identity provider and organization boundaries
- **why:** Represent authenticated users and groups
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** IdP identity and membership claims
- **process:** Federated sign-in and configured grants
- **outputs:** Identity context
- **state:** IdP and platform configuration; internals unknown
- **failure:** Authentication can fail; enforcement not audited
- **lifecycle:** Configured IdP and group lifecycle
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned provider contract disproves support
- **Alternatives:** Multiple supported identity providers
- **Relationships:** I15
- **Evidence:** [O-041](https://www.palantir.com/docs/foundry/administration/enrollments-and-organizations) / S-053 / E-0041 (PROPOSED_SOURCE_OBSERVATION); [O-051](https://www.palantir.com/docs/foundry/authentication/overview) / S-065 / E-0051 (PROPOSED_SOURCE_OBSERVATION); [O-107](https://www.palantir.com/docs/foundry/security/users-and-groups) / S-123 / E-0107 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-017
- **Unknown references:** physical/private boundary remains UNKNOWN

## V15 — Project authorization

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Public project/role and mandatory control model
- **why:** Restrict resource access
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Authenticated identity, resource and operation
- **process:** Apply discretionary project roles and distinct mandatory controls
- **outputs:** Access decision under applicable configuration
- **state:** Role and marking concepts; no single enforcement engine asserted
- **failure:** Access denied or unavailable; fail behavior not inferred
- **lifecycle:** Role/configuration changes
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scope-specific authorization contract discriminates
- **Alternatives:** Centralized or distributed enforcement; unknown
- **Relationships:** I15, I16, I17, I36
- **Evidence:** [O-041](https://www.palantir.com/docs/foundry/administration/enrollments-and-organizations) / S-053 / E-0041 (PROPOSED_SOURCE_OBSERVATION); [O-077](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) / S-091 / E-0077 (PROPOSED_SOURCE_OBSERVATION); [O-106](https://www.palantir.com/docs/foundry/security/projects-and-roles) / S-122 / E-0106 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-017
- **Unknown references:** U-04

## V16 — Lineage and observability

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** User-visible lineage, diagnostics and data health
- **why:** Inspect data dependencies and failures
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Supported platform metadata and outcomes
- **process:** Display lineage and configured checks
- **outputs:** Dependency/diagnostic view
- **state:** Visible metadata; complete security audit coverage not established
- **failure:** Missing or delayed observations; no proof of absence
- **lifecycle:** Resource versions and check configuration
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scoped lineage coverage or contrary examples
- **Alternatives:** Partial view vs integrated ledger; unknown
- **Relationships:** I19
- **Evidence:** [O-072](https://www.palantir.com/docs/foundry/data-lineage/overview) / S-086 / E-0072 (PROPOSED_SOURCE_OBSERVATION); [O-089](https://www.palantir.com/docs/foundry/observability/data-health) / S-104 / E-0089 (PROPOSED_SOURCE_OBSERVATION); [O-090](https://www.palantir.com/docs/foundry/observability/overview) / S-105 / E-0090 (PROPOSED_SOURCE_OBSERVATION); [O-108](https://www.palantir.com/docs/foundry/workflow-lineage/overview) / S-124 / E-0108 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-002, C-021
- **Unknown references:** physical/private boundary remains UNKNOWN

## V17 — Retention and recovery

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented retention and managed-cloud backup boundaries
- **why:** Manage data lifecycle
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Dataset policy and backup responsibility
- **process:** Apply policy; distinguish metadata from object storage
- **outputs:** Documented lifecycle results
- **state:** Transaction retention policy; physical backup details unknown
- **failure:** No measured deletion or restore guarantee
- **lifecycle:** Policy and managed deployment scope
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Scoped restoration evidence or defined deletion acknowledgement
- **Alternatives:** Several recovery arrangements
- **Relationships:** I20
- **Evidence:** [O-071](https://www.palantir.com/docs/foundry/data-lifetime/overview) / S-085 / E-0071 (PROPOSED_SOURCE_OBSERVATION); [O-104](https://www.palantir.com/docs/foundry/retention/overview) / S-120 / E-0104 (PROPOSED_SOURCE_OBSERVATION); [O-105](https://www.palantir.com/docs/foundry/security/disaster-recovery) / S-121 / E-0105 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-021
- **Unknown references:** U-04

## V18 — Resource release workflow

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented release and branching capabilities
- **why:** Move configured business software versions
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Supported resource versions and release configuration
- **process:** Develop/test/release across supported scopes
- **outputs:** Released resource version
- **state:** Resource branch or release metadata
- **failure:** Unsupported resource types; rollback exact scope unknown
- **lifecycle:** Dev/test/prod and branch workflow
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scoped resource release/rollback contract
- **Alternatives:** Different version mechanisms
- **Relationships:** I21, I22, I35
- **Evidence:** [O-074](https://www.palantir.com/docs/foundry/devops-release-management/overview) / S-088 / E-0074 (PROPOSED_SOURCE_OBSERVATION); [O-075](https://www.palantir.com/docs/foundry/devops/overview) / S-089 / E-0075 (PROPOSED_SOURCE_OBSERVATION); [O-078](https://www.palantir.com/docs/foundry/global-branching/overview) / S-092 / E-0078 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-018, C-019
- **Unknown references:** U-10

## V19 — Apollo Hub and Spoke contracts

**FACT / DOCUMENT_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Plans and reported state in public delivery model
- **why:** Coordinate software lifecycle separately from business effects
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Release catalog, constraints and observed state
- **process:** Hub selects admissible plans under constraints and Spoke reports/executes within documented scope; no unique target state
- **outputs:** Plan and reported result
- **state:** Release and environment constraints; private artifact store unknown
- **failure:** No bound for retries, ordering or rollback inferred
- **lifecycle:** Software release configuration
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned Apollo contract distinguishes guarantees
- **Alternatives:** Admissible plan choices; not unique target state
- **Relationships:** I22, I23
- **Evidence:** [O-004](https://www.palantir.com/docs/apollo/core/overview) / S-052 / E-0004 (PUBLISHED_CONTRACT_OBSERVED)
- **Claim context only:** C-003, C-019
- **Unknown references:** U-10

## V20 — Ontology peering

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented peer synchronization and mappings
- **why:** Share selected object/link data
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured peer, mappings and scope
- **process:** Translate references and synchronize supported data; source-data one-way, action data optionally bidirectional
- **outputs:** Peer object/link data
- **state:** Peer configuration, no global store
- **failure:** No global atomicity; documented eventual consistency applies to action-data peering, not universal conflict resolution
- **lifecycle:** Peer profiles beta; current configuration only
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Published scope-matched peer consistency contract
- **Alternatives:** Different conflict/retry mechanisms
- **Relationships:** I24, I25, I26, I32
- **Evidence:** [O-005](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) / S-113 / E-0005 (PUBLISHED_CONTRACT_OBSERVED); [O-098](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) / S-114 / E-0098 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-012, C-020, C-023
- **Unknown references:** U-04, U-09

## V21 — Embedded/offline interaction

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented configured local subset and reconnect sync
- **why:** Support disconnected business app use
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured object subset and local interaction
- **process:** Synchronize when connected; optional diff sync
- **outputs:** Synced subset
- **state:** Local subset; merge internals unknown
- **failure:** Disconnected or conflicting state; no convergence proof
- **lifecycle:** Configuration and reconnect lifecycle
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public conflict/reconciliation contract
- **Alternatives:** Server-authoritative, conflict review or other merge
- **Relationships:** I27
- **Evidence:** [O-073](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) / S-087 / E-0073 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-020
- **Unknown references:** U-09

## V22 — Object backend generation

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Publicly described OSv2 backend generation, logical responsibilities
- **why:** Distinguish query, object representation and edit interfaces
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured object state and metadata
- **process:** Documented indexing/query/edit split only
- **outputs:** Supported object representation and query behavior
- **state:** Named backend generation; engine opaque
- **failure:** Migration gaps; no physical-replica guarantee
- **lifecycle:** OSv1/OSv2 migration scope as retrieved
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Scoped public engine identity or storage-format evidence
- **Alternatives:** Custom, packaged or heterogeneous storage
- **Relationships:** I06, I07
- **Evidence:** [O-084](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) / S-098 / E-0084 (PROPOSED_SOURCE_OBSERVATION); [O-085](https://www.palantir.com/docs/foundry/object-backend/overview) / S-099 / E-0085 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-007, C-008, C-009
- **Unknown references:** U-01, U-02

## V23 — Evaluation and scenario surfaces

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented evaluation suites and beta what-if isolation
- **why:** Compare outcomes and explore hypothetical changes
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Test case or hypothetical edit
- **process:** Evaluate configured functions or isolate scenario
- **outputs:** Metrics, expected-vs-actual or isolated scenario output
- **state:** Evaluation/scenario configuration; not real effect
- **failure:** Scenario expires; no universal isolation 
- **lifecycle:** Versioned configuration and beta availability
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Specific supported scenario/evaluation contract
- **Alternatives:** Multiple execution and assessment mechanisms
- **Relationships:** I29
- **Evidence:** [O-044](https://www.palantir.com/docs/foundry/aip-evals/overview) / S-057 / E-0044 (PROPOSED_SOURCE_OBSERVATION); [O-096](https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario) / S-111 / E-0096 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-015, C-023
- **Unknown references:** physical/private boundary remains UNKNOWN

## V24 — Public transport libraries/interfaces

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Public WebSocket subscription contract and separate pinned typed-RPC libraries
- **why:** Expose typed API and visible update interface
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Subscription or typed API definition
- **process:** Documented subscription behaviors or library generation/client use
- **outputs:** Updates or typed bindings
- **state:** Subscription state; library code separate from deployment
- **failure:** Refresh may be required; some joined updates incomplete, restart may lose subscriptions; not durable event ledger
- **lifecycle:** Pinned library revisions vs live API docs separately
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Versioned public runtime documentation establishes a concrete dependency
- **Alternatives:** Deployment may use other transports
- **Relationships:** I28
- **Evidence:** [O-095](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) / S-110 / E-0095 (PROPOSED_SOURCE_OBSERVATION); [O-110](https://github.com/palantir/conjure/blob/88dfeb4d7246b1b496c2bf6cffe579e4767a4e2e/readme.md) / S-127 / E-0110 (PROPOSED_SOURCE_OBSERVATION); [O-111](https://github.com/palantir/dialogue/blob/4fcdcf4cefa289f3456b42d557cd1cc992926136/README.md) / S-128 / E-0111 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-012, C-014
- **Unknown references:** U-08

## V25 — Object identity and reference mapping

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** SDK key, enrollment-specific identifier mapping and patent disclosure of matching are distinct
- **why:** Distinguish a known key from real-world entity resolution
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Typed key or mapped reference
- **process:** Public reference mapping; patent mechanism not established as runtime
- **outputs:** Scoped identifier/reference
- **state:** Key namespace, mapping; matching state unknown
- **failure:** Ambiguous entity identity
- **lifecycle:** Type and peer mapping version
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Scoped versioned matching contract distinguishes alternatives
- **Alternatives:** Deterministic, learned or hybrid entity resolution
- **Relationships:** I33
- **Evidence:** [O-009](https://github.com/palantir/osdk-ts/commit/1aff7f421d982948f08eb265462b4b4cd8ce3cd4) / S-014 / E-0009 (PROPOSED_SOURCE_OBSERVATION); [O-005](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) / S-113 / E-0005 (PUBLISHED_CONTRACT_OBSERVED); [O-036](https://patents.google.com/patent/US20250165857A1/en) / S-046 / E-0036 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-005
- **Unknown references:** U-11

## V26 — Model development

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented no-code training and deployment interface
- **why:** Create a versioned model for business analytics
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured dataset and training task
- **process:** Documented model development workflow
- **outputs:** Configured trained model asset
- **state:** Model configuration; serving architecture unknown
- **failure:** Training or deployment failure semantics unknown
- **lifecycle:** Model version and configuration
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Version-specific model serving contract
- **Alternatives:** Different serving architectures
- **Relationships:** I34
- **Evidence:** [O-083](https://www.palantir.com/docs/foundry/model-studio) / S-097 / E-0083 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-024
- **Unknown references:** U-06

## V27 — Developer and product tooling

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Public IDE, product packaging and storefront capabilities
- **why:** Develop and publish supported resources
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Configured project and product artifacts
- **process:** Documented tooling and product publication
- **outputs:** Artifact or product listing
- **state:** Public resource configuration; organizational ownership unknown
- **failure:** Availability and beta restrictions
- **lifecycle:** Artifact/version lifecycle
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public professional documentation of actual scoped ownership
- **Alternatives:** Customer-specific practice vs reusable products; organization mechanism unknown
- **Relationships:** I35
- **Evidence:** [O-064](https://www.palantir.com/docs/foundry/code-workspaces) / S-078 / E-0064 (PROPOSED_SOURCE_OBSERVATION); [O-075](https://www.palantir.com/docs/foundry/devops/overview) / S-089 / E-0075 (PROPOSED_SOURCE_OBSERVATION); [O-082](https://www.palantir.com/docs/foundry/marketplace/overview) / S-096 / E-0082 (PROPOSED_SOURCE_OBSERVATION); [O-099](https://www.palantir.com/docs/foundry/pilot/overview) / S-115 / E-0099 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-018, C-022
- **Unknown references:** U-12

## V28 — Resource catalog and project boundary

**FACT / PROPOSED_DESCRIPTION_ONLY / VENDOR_PUBLIC.**

- **what:** Documented resource and project organization
- **why:** Organize business resources
- **example:** Fictional office-supply inventory or its software administration only; see scoped illustrative views.
- **owner:** Logical product capability; actual durable owner UNKNOWN
- **inputs:** Resource identity, project assignment
- **process:** Group supported resources with configured access
- **outputs:** Resource and project view
- **state:** Resource metadata not proven canonical topology
- **failure:** Unavailable resource or insufficient rights
- **lifecycle:** Resource version and project changes
- **unknown:** Private implementation, physical placement and deployment-specific version/validity not established.
- **falsifier:** Public scoped resource model differs from stated capability
- **Alternatives:** Several persistence architectures
- **Relationships:** I36
- **Evidence:** [O-065](https://www.palantir.com/docs/foundry/compass/overview) / S-079 / E-0065 (PROPOSED_SOURCE_OBSERVATION); [O-077](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) / S-091 / E-0077 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-002, C-017
- **Unknown references:** physical/private boundary remains UNKNOWN

## X01 — Highbury physical engine

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Highbury physical engine
- **falsifier:** Publicly documented storage/replication/index format tied to a Highbury version; do not infer technology from its name.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-01

## X02 — Funnel crash consistency

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Funnel crash consistency
- **falsifier:** Documented failure/retry behavior, ACK persistence, replay version and crash boundary; distinguish effect-once from delivery-once.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-02

## X03 — Optimizer statistics and caches

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Optimizer statistics and caches
- **falsifier:** Versioned plan/diagnostic descriptions revealing cost inputs, cache behavior or plan selection; patent alone is insufficient.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-03

## X04 — Cross-store atomicity

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Cross-store atomicity
- **falsifier:** Published consistency guarantees and failure recovery examples for a defined cross-store update.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-04

## X05 — Agent context compiler

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Agent context compiler
- **falsifier:** Documented session/context, truncation and tool-visibility behavior for a defined agent interface.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-05

## X06 — Model router

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Model router
- **falsifier:** Versioned model configuration and supported retry/fallback behavior.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-06

## X07 — Generic agent memory

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Generic agent memory
- **falsifier:** Publicly described memory write/read lifecycle, scope, deletion and version semantics.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-07

## X08 — Internal event topology

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Internal event topology
- **falsifier:** Public service protocol and documented ordering, deduplication and recovery boundaries; do not infer global topology.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-08

## X09 — Edge/local merge

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Edge/local merge
- **falsifier:** Public conflict states and reconciliation guarantees under disconnected concurrent edits.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-09

## X10 — Artifact store and rollback

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Artifact store and rollback
- **falsifier:** Versioned manifest, artifact identity and rollback semantics; no inference of private keys or storage layout.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-10

## X11 — Entity resolution ensemble

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Entity resolution ensemble
- **falsifier:** Public matching/configuration and evaluation methodology, without private domain data.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-11

## X12 — Private organization/deployment map

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Unresolved boundary; not an identified service.
- **why:** Prevent unsupported inference.
- **example:** Not instantiated in the sample.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** Private organization/deployment map
- **falsifier:** Public professional documentation and published technical ownership; private customer schemas and internal personal data remain out of scope.
- **Alternatives:** See inherited open question; none asserted.
- **Relationships:** none asserted
- **Evidence:** No admitted specific mechanism evidence.
- **Claim context only:** none
- **Unknown references:** U-12

## X13 — Security audit completeness

**UNKNOWN / UNKNOWN / RESEARCH_SYNTHESIS.**

- **what:** Logging and workflow visibility do not prove security audit completeness or immutability.
- **why:** Distinguish diagnostic observations from complete audit guarantees.
- **example:** Fictional inventory log is not a full security audit.
- **owner:** UNKNOWN
- **inputs:** UNKNOWN
- **process:** UNKNOWN
- **outputs:** UNKNOWN
- **state:** UNKNOWN
- **failure:** UNKNOWN
- **lifecycle:** UNKNOWN
- **unknown:** No admitted complete audit guarantee.
- **falsifier:** Version-specific public coverage and retention guarantees.
- **Alternatives:** Partial diagnostics or wider separate audit coverage.
- **Relationships:** none asserted
- **Evidence:** [O-062](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) / S-076 / E-0062 (PROPOSED_SOURCE_OBSERVATION); [O-090](https://www.palantir.com/docs/foundry/observability/overview) / S-105 / E-0090 (PROPOSED_SOURCE_OBSERVATION); [O-108](https://www.palantir.com/docs/foundry/workflow-lineage/overview) / S-124 / E-0108 (PROPOSED_SOURCE_OBSERVATION)
- **Claim context only:** C-017, C-021
- **Unknown references:** physical/private boundary remains UNKNOWN

