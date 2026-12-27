# Evidence and hypotheses

[Overview](../README.md) · [Atlas](ATLAS.md) · [Claim data](../reconstruction/CLAIMS.json) · [Observation data](../evidence/observations.json) · [Source index](../evidence/source-index.json)

The hypotheses describe the investigation as of 23 August 2026. The documentation checks took place on 27 December 2026. A later observation can constrain an explanation without establishing when that behavior first appeared.

## Public observations

The five reviewed observations below share one publisher. The expanded source audit classifies all 126 original pointers and adds three primary sources. The proposed observations are bounded source records, not additional confirmed vendor implementation facts. [Audit scope and access depth](../evidence/README.md).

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

## Proposed source observations

These records document what a specific source says or exposes, with scope limits. They are candidates for the later EWTAR review, not confirmations of the linked architectural hypotheses. Patent disclosure, public code and community reports are different evidence types.

| Source | Proposed record |
|---|---|
| [S-010](https://community.palantir.com/t/limits-on-vector-embeddings-in-ontology/6023) | [O-006](#o-006) |
| [S-012](https://github.com/palantir/fedstart-helm-charts/commit/39b6e8f64caa932bbd18c85d54022cb72ce4f915) | [O-007](#o-007) |
| [S-013](https://github.com/palantir/fedstart-helm-charts/commit/599264ebc74f2d4e0c8719b41cc0d7e8267a207f) | [O-008](#o-008) |
| [S-014](https://github.com/palantir/osdk-ts/commit/1aff7f421d982948f08eb265462b4b4cd8ce3cd4) | [O-009](#o-009) |
| [S-015](https://github.com/palantir/osdk-ts/commit/240964f5edc2287b7145035750ffed8f0f9e9a66) | [O-010](#o-010) |
| [S-016](https://github.com/palantir/osdk-ts/commit/3370c61ea2662b10267a2e8621581a811f8399c3) | [O-011](#o-011) |
| [S-017](https://github.com/palantir/osdk-ts/commit/4ae6d8b05943ad4e16388c8c6649d0abcf1185f6) | [O-012](#o-012) |
| [S-018](https://github.com/palantir/osdk-ts/commit/5ddb85424bac4761dc1bb7923cf5524ff6a9452d) | [O-013](#o-013) |
| [S-019](https://github.com/palantir/osdk-ts/commit/6fe08e8729e35fea3e1aa6d1782b0ae650d526c9) | [O-014](#o-014) |
| [S-020](https://github.com/palantir/osdk-ts/commit/8c18f552c8b70619df566cb79172125bef959604) | [O-015](#o-015) |
| [S-021](https://github.com/palantir/osdk-ts/commit/90cce42b539446c8d23c4ecdfd724664d8ddf555) | [O-016](#o-016) |
| [S-022](https://github.com/palantir/osdk-ts/commit/ae47ac3b73090d642693a992208ebd424b4a627f) | [O-017](#o-017) |
| [S-023](https://github.com/palantir/osdk-ts/commit/e9d7ffac18c24515538279658b853d6d4457db79) | [O-018](#o-018) |
| [S-024](https://github.com/palantir/osdk-ts/commit/f3a7fd683f85e538cc9658692c53b1fb232ef425) | [O-019](#o-019) |
| [S-025](https://github.com/palantir/pack/commit/10bc060768dadae8306b0118736f36448564c003) | [O-020](#o-020) |
| [S-026](https://github.com/palantir/pack/commit/61fd33d2a336a1817f832be8a99d392b934fd78d) | [O-021](#o-021) |
| [S-027](https://github.com/palantir/pack/commit/baadfd9212acfb9099080ade7aee879b10610a4a) | [O-022](#o-022) |
| [S-028](https://github.com/palantir/pack/commit/eae6a45caa0d7d9b53f03a4d8a3d1d718d40defe) | [O-023](#o-023) |
| [S-030](https://investors.palantir.com/files/Apollo%20Demo%20Day%20-%20Transcript%20DE.pdf) | [O-024](#o-024) |
| [S-035](https://patents.google.com/patent/US12561339B2/en) | [O-025](#o-025) |
| [S-036](https://patents.google.com/patent/US12572545B2/en) | [O-026](#o-026) |
| [S-037](https://patents.google.com/patent/US12585648B2/en) | [O-027](#o-027) |
| [S-038](https://patents.google.com/patent/US20240354295A1/en) | [O-028](#o-028) |
| [S-039](https://patents.google.com/patent/US20240354325A1/en) | [O-029](#o-029) |
| [S-040](https://patents.google.com/patent/US20240354326A1/en) | [O-030](#o-030) |
| [S-041](https://patents.google.com/patent/US20240403103A1/en) | [O-031](#o-031) |
| [S-042](https://patents.google.com/patent/US20240403396A1/en) | [O-032](#o-032) |
| [S-043](https://patents.google.com/patent/US20240420258A1/en) | [O-033](#o-033) |
| [S-044](https://patents.google.com/patent/US20250110753A1/en) | [O-034](#o-034) |
| [S-045](https://patents.google.com/patent/US20250110786A1/en) | [O-035](#o-035) |
| [S-046](https://patents.google.com/patent/US20250165857A1/en) | [O-036](#o-036) |
| [S-047](https://patents.google.com/patent/US20250199932A1/en) | [O-037](#o-037) |
| [S-048](https://patents.google.com/patent/US20250328533A1/en) | [O-038](#o-038) |
| [S-049](https://patents.google.com/patent/US20250384290A1/en) | [O-039](#o-039) |
| [S-050](https://patents.google.com/patent/US20260017112A1/en) | [O-040](#o-040) |
| [S-053](https://www.palantir.com/docs/foundry/administration/enrollments-and-organizations) | [O-041](#o-041) |
| [S-055](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities) | [O-042](#o-042) |
| [S-056](https://www.palantir.com/docs/foundry/aip-analyst/overview) | [O-043](#o-043) |
| [S-057](https://www.palantir.com/docs/foundry/aip-evals/overview) | [O-044](#o-044) |
| [S-058](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) | [O-045](#o-045) |
| [S-059](https://www.palantir.com/docs/foundry/architecture-center/interoperability) | [O-046](#o-046) |
| [S-060](https://www.palantir.com/docs/foundry/architecture-center/multimodal-data-plane) | [O-047](#o-047) |
| [S-062](https://www.palantir.com/docs/foundry/architecture-center/platforms) | [O-048](#o-048) |
| [S-063](https://www.palantir.com/docs/foundry/architecture-center/rubix) | [O-049](#o-049) |
| [S-064](https://www.palantir.com/docs/foundry/assist/overview) | [O-050](#o-050) |
| [S-065](https://www.palantir.com/docs/foundry/authentication/overview) | [O-051](#o-051) |
| [S-066](https://www.palantir.com/docs/foundry/automate/condition-settings) | [O-052](#o-052) |
| [S-067](https://www.palantir.com/docs/foundry/automate/effect-logic) | [O-053](#o-053) |
| [S-068](https://www.palantir.com/docs/foundry/automate/limits) | [O-054](#o-054) |
| [S-069](https://www.palantir.com/docs/foundry/automate/retries) | [O-055](#o-055) |
| [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) | [O-056](#o-056) |
| [S-071](https://www.palantir.com/docs/foundry/chatbot-studio/application-state) | [O-057](#o-057) |
| [S-072](https://www.palantir.com/docs/foundry/chatbot-studio/commands-as-tools) | [O-058](#o-058) |
| [S-073](https://www.palantir.com/docs/foundry/chatbot-studio/foundry-apis) | [O-059](#o-059) |
| [S-074](https://www.palantir.com/docs/foundry/chatbot-studio/overview) | [O-060](#o-060) |
| [S-075](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) | [O-061](#o-061) |
| [S-076](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) | [O-062](#o-062) |
| [S-077](https://www.palantir.com/docs/foundry/chatbot-studio/tools) | [O-063](#o-063) |
| [S-078](https://www.palantir.com/docs/foundry/code-workspaces) | [O-064](#o-064) |
| [S-079](https://www.palantir.com/docs/foundry/compass/overview) | [O-065](#o-065) |
| [S-080](https://www.palantir.com/docs/foundry/data-connection/agents-troubleshooting) | [O-066](#o-066) |
| [S-081](https://www.palantir.com/docs/foundry/data-connection/architecture) | [O-067](#o-067) |
| [S-082](https://www.palantir.com/docs/foundry/data-connection/oidc) | [O-068](#o-068) |
| [S-083](https://www.palantir.com/docs/foundry/data-integration/datasets) | [O-069](#o-069) |
| [S-084](https://www.palantir.com/docs/foundry/data-integration/overview) | [O-070](#o-070) |
| [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) | [O-071](#o-071) |
| [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) | [O-072](#o-072) |
| [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) | [O-073](#o-073) |
| [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) | [O-074](#o-074) |
| [S-089](https://www.palantir.com/docs/foundry/devops/overview) | [O-075](#o-075) |
| [S-090](https://www.palantir.com/docs/foundry/flow-capture/overview) | [O-076](#o-076) |
| [S-091](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) | [O-077](#o-077) |
| [S-092](https://www.palantir.com/docs/foundry/global-branching/overview) | [O-078](#o-078) |
| [S-093](https://www.palantir.com/docs/foundry/machinery/process-mining) | [O-079](#o-079) |
| [S-094](https://www.palantir.com/docs/foundry/maintaining-pipelines/define-data-expectations) | [O-080](#o-080) |
| [S-095](https://www.palantir.com/docs/foundry/marketplace/foundry-products) | [O-081](#o-081) |
| [S-096](https://www.palantir.com/docs/foundry/marketplace/overview) | [O-082](#o-082) |
| [S-097](https://www.palantir.com/docs/foundry/model-studio) | [O-083](#o-083) |
| [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) | [O-084](#o-084) |
| [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) | [O-085](#o-085) |
| [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) | [O-086](#o-086) |
| [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) | [O-087](#o-087) |
| [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) | [O-088](#o-088) |
| [S-104](https://www.palantir.com/docs/foundry/observability/data-health) | [O-089](#o-089) |
| [S-105](https://www.palantir.com/docs/foundry/observability/overview) | [O-090](#o-090) |
| [S-106](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) | [O-091](#o-091) |
| [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) | [O-092](#o-092) |
| [S-108](https://www.palantir.com/docs/foundry/ontology-mcp) | [O-093](#o-093) |
| [S-109](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) | [O-094](#o-094) |
| [S-110](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) | [O-095](#o-095) |
| [S-111](https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario) | [O-096](#o-096) |
| [S-112](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) | [O-097](#o-097) |
| [S-114](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) | [O-098](#o-098) |
| [S-115](https://www.palantir.com/docs/foundry/pilot/overview) | [O-099](#o-099) |
| [S-116](https://www.palantir.com/docs/foundry/pipeline-builder/transforms-overview) | [O-100](#o-100) |
| [S-117](https://www.palantir.com/docs/foundry/platform-overview) | [O-101](#o-101) |
| [S-118](https://www.palantir.com/docs/foundry/resource-management/overview) | [O-102](#o-102) |
| [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) | [O-103](#o-103) |
| [S-120](https://www.palantir.com/docs/foundry/retention/overview) | [O-104](#o-104) |
| [S-121](https://www.palantir.com/docs/foundry/security/disaster-recovery) | [O-105](#o-105) |
| [S-122](https://www.palantir.com/docs/foundry/security/projects-and-roles) | [O-106](#o-106) |
| [S-123](https://www.palantir.com/docs/foundry/security/users-and-groups) | [O-107](#o-107) |
| [S-124](https://www.palantir.com/docs/foundry/workflow-lineage/overview) | [O-108](#o-108) |
| [S-126](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000041/pltr-20260630.htm) | [O-109](#o-109) |
| [S-127](https://github.com/palantir/conjure/blob/88dfeb4d7246b1b496c2bf6cffe579e4767a4e2e/readme.md) | [O-110](#o-110) |
| [S-128](https://github.com/palantir/dialogue/blob/4fcdcf4cefa289f3456b42d557cd1cc992926136/README.md) | [O-111](#o-111) |
| [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) | [O-112](#o-112) |

### O-006

**PROPOSED · INDIRECT_TRACE**

Пользователь сообщает, что загрузка большого набора вложений в онтологию завершалась ошибками, а раздельные поднаборы обрабатывались успешно.

**Scope and limits**  community-only; case report; indirect trace · HTTP 200; прочитан публичный текст без копирования диагностических идентификаторов. Не доказывает фиксированный лимит платформы или причину ошибки; не использовать интерпретацию другого ИИ из темы как первичное доказательство.

**Locator** [S-010](https://community.palantir.com/t/limits-on-vector-embeddings-in-ontology/6023) · Posts #1, #3, #5; body text lines 7–43

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-007

**PROPOSED · FACT**

Public Helm chart documents an additional Azure Blob Storage option alongside S3 for Loki's logging storage; chart version advances from 18.7.0001 to 18.7.0002.

**Scope and limits**  FedStart-compliant Loki chart; commercial cloud storage only. Does not establish use by every Palantir service. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-012](https://github.com/palantir/fedstart-helm-charts/commit/39b6e8f64caa932bbd18c85d54022cb72ce4f915) · charts/ga/loki/README.md: introduction and Configuration; Chart.yaml version change

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-008

**PROPOSED · FACT**

Public observability charts update their pinned upstream dependencies: Grafana 12.10.0→12.10.4, Loki 18.7.0→18.8.1 and Prometheus 29.19.0→29.24.0.

**Scope and limits**  FedStart-compatible chart package; proves dependency declarations, not production deployments. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-013](https://github.com/palantir/fedstart-helm-charts/commit/599264ebc74f2d4e0c8719b41cc0d7e8267a207f) · charts/ga/{grafana,loki,prometheus}/Chart.yaml and Chart.lock: dependency versions

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-009

**PROPOSED · FACT**

Moves special-property filter types outside the ordinary property condition, and adds a test for filtering propertyless interfaces by primary key and title.

**Scope and limits**  Public TypeScript client contract and added tests; tests were not run. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-014](https://github.com/palantir/osdk-ts/commit/1aff7f421d982948f08eb265462b4b4cd8ce3cd4) · packages/api/src/aggregate/WhereClause.ts: WhereClause; packages/client/src/objectSet/ObjectSet.test.ts: new interface test

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-010

**PROPOSED · FACT**

Experimental Maker conversion now handles nested policy conditions recursively; marking shape extraction follows array element types.

**Scope and limits**  Public schema conversion, not authorization enforcement or internal architecture. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-015](https://github.com/palantir/osdk-ts/commit/240964f5edc2287b7145035750ffed8f0f9e9a66) · packages/maker-experimental/src/conversion/toMarketplace/convertDatasourceDefinition.ts: convertSecurityCondition; IrShapeExtractor.ts: getMarkingType

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-011

**PROPOSED · FACT**

ActionForm callback typing now reflects actual FormState, unused validation error variant is removed, and fallback icon styling becomes themeable.

**Scope and limits**  Public UI package, not the backend action engine; no runtime validation performed. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-016](https://github.com/palantir/osdk-ts/commit/3370c61ea2662b10267a2e8621581a811f8399c3) · .changeset/calm-pandas-dream.md; packages/react-components/src/action-form/ActionFormApi.ts; ActionForm.stories.tsx

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-012

**PROPOSED · FACT**

Adds an experimental default property load-level option, with the public result types reflecting the requested reduced or main struct values.

**Scope and limits**  Experimental SDK feature, not a guarantee of general availability or query engine execution. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-017](https://github.com/palantir/osdk-ts/commit/4ae6d8b05943ad4e16388c8c6649d0abcf1185f6) · .changeset/default-load-level.md; packages/api/src/experimental/fetchPageByRid.ts; packages/client/src/object/fetchPage.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-013

**PROPOSED · FACT**

Adds a reference page for DocumentViewer, including MIME-based viewer selection and format-specific property forwarding.

**Scope and limits**  Documentation of public React viewer; no evidence of document-processing backend. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-018](https://github.com/palantir/osdk-ts/commit/5ddb85424bac4761dc1bb7923cf5524ff6a9452d) · packages/react-components/docs/DocumentViewerOverview.md; .changeset/document-viewer-docs-onepager-overview.md

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-014

**PROPOSED · FACT**

Adds a direct-data-source path in the experimental Maker tooling, including generation/conversion and test changes.

**Scope and limits**  Public experimental client-side development tools; no claim about server storage or general deployment. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-019](https://github.com/palantir/osdk-ts/commit/6fe08e8729e35fea3e1aa6d1782b0ae650d526c9) · .changeset/khaki-steaks-melt.md; packages/maker-experimental/src/cli/generateDirectDatasource.ts; convertDatasourceDefinition.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-015

**PROPOSED · FACT**

AIP core becomes a direct dependency of React packages rather than an optional peer; language-models becomes direct for AIP core.

**Scope and limits**  Public package dependency graph, not runtime LLM selection or undisclosed service architecture. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-020](https://github.com/palantir/osdk-ts/commit/8c18f552c8b70619df566cb79172125bef959604) · packages/react/package.json; packages/react-components/package.json; packages/aip-core/package.json; pnpm-lock.yaml

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-016

**PROPOSED · FACT**

Generated ontology metadata is exposed beneath an experimental export path; generation and tests are adjusted.

**Scope and limits**  Public generated SDK package boundary; experimental, no stable-contract inference. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-021](https://github.com/palantir/osdk-ts/commit/90cce42b539446c8d23c4ecdfd724664d8ddf555) · .changeset/social-berries-care.md; packages/generator/src/v2.0/generateMetadata.ts; packages/foundry-sdk-generator/src/generate/betaClient/generatePackageJson.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-017

**PROPOSED · FACT**

Fixes linked-object filters in React FilterList through aggregation of matching linked objects; notes that effective object-set callback, not plain WhereClause, represents these filters. Corrects exclusion handling when no links exist.

**Scope and limits**  Public client filter behavior, no actual backend query-plan proof. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-022](https://github.com/palantir/osdk-ts/commit/ae47ac3b73090d642693a992208ebd424b4a627f) · .changeset/reject-invented-where-clause-operators.md; packages/react-components/src/filter-list/utils/narrowObjectSet.ts; filterStateToWhereClause.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-018

**PROPOSED · FACT**

Adds type declarations and serialization for structured action parameters, including validation configuration.

**Scope and limits**  Public Maker contract/conversion, not proof of server-side validation enforcement. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-023](https://github.com/palantir/osdk-ts/commit/e9d7ffac18c24515538279658b853d6d4457db79) · .changeset/struct-action-parameters.md; packages/maker/src/api/action/ActionParameterAllowedValues.ts; packages/maker-experimental/src/conversion/toMarketplace/convertActionParameters.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-019

**PROPOSED · FACT**

Updates integration-testing credential discovery to recognize an additional token category.

**Scope and limits**  Test tooling only; not evidence about production identity routing or credential enforcement. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-024](https://github.com/palantir/osdk-ts/commit/f3a7fd683f85e538cc9658692c53b1fb232ef425) · .changeset/silly-animals-march.md; packages/integration-testing/src/scripts/foundry-token.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-020

**PROPOSED · FACT**

Public PACK demo client moves OAuth callback completion from construction into sign-in/token resolution, avoiding a redirect when a valid token already exists.

**Scope and limits**  Demo auth client behavior, not production identity-service design; no runtime test executed. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-025](https://github.com/palantir/pack/commit/10bc060768dadae8306b0118736f36448564c003) · .changeset/lucky-frogs-listen.md; packages/app/src/auth/DemoPublicOauthClient.ts; packages/app/src/auth/__tests__/DemoPublicOauthClient.test.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-021

**PROPOSED · FACT**

Public source describes a change to first-party document schema publication during development. It explicitly limits that workflow to internal-only use and distinguishes it from versioned asset deployment.

**Scope and limits**  Public code observation only; restricted endpoint not accessed, no internal service contract or procedure reproduced. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-026](https://github.com/palantir/pack/commit/61fd33d2a336a1817f832be8a99d392b934fd78d) · .changeset/first-party-publish.md; packages/document-schema/type-gen/src/commands/ir/irDeployHandler.ts; irDeployFirstParty.test.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-022

**PROPOSED · FACT**

Adds backward-compatible V2 document creation to the client SDK. Parent namespace/folder metadata selects the new form; legacy and new routing fields are exclusive.

**Scope and limits**  Public PACK client contract, not hidden persistence layout; tests present, not executed. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-027](https://github.com/palantir/pack/commit/baadfd9212acfb9099080ade7aee879b10610a4a) · .changeset/create-document-v2.md; packages/state/core/src/types/CreateDocumentMetadata.ts; packages/state/foundry/src/FoundryDocumentService.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-023

**PROPOSED · FACT**

Adds generic platform-resource references to document schema types and generated model metadata; fixes typing so metadata may mention only fields that are external references.

**Scope and limits**  Public PACK schema/type-generation code, not resource resolution or persistence internals. · Connector does not expose raw HTTP status or byte-identical raw body. Commit SHA is an immutable locator, not a SHA256 of normalized connector result. Public artifact only; no live deployment validation.

**Locator** [S-028](https://github.com/palantir/pack/commit/eae6a45caa0d7d9b53f03a4d8a3d1d718d40defe) · .changeset/resource-ref-schema-type.md; packages/document-schema/model-types/src/types/Model.ts; packages/document-schema/model-types/src/types/ResourceRid.ts

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-024

**PROPOSED · FACT**

Доклад формулирует разделение разработки ПО и деталей среды исполнения в подходе непрерывной поставки.

**Scope and limits**  vendor presentation transcript; 2022 historic · HTTP 200 PDF; публичная демонстрация и заявления поставщика, не экспериментальное подтверждение реализации.

**Locator** [S-030](https://investors.palantir.com/files/Apollo%20Demo%20Day%20-%20Transcript%20DE.pdf) · German Transcript, pp.4–5: The Core Principles that Unlock Autonomous Software Deployment

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-025

**PROPOSED · INDIRECT_TRACE**

A patent disclosure describes a single ontology query interface over heterogeneous databases: selection by operation and entity type, combining returned data into ontology-shaped results.

**Scope and limits**  Context for routing across stores; no direct sampled-cost evidence in the abstract. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-035](https://patents.google.com/patent/US12561339B2/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-026

**PROPOSED · INDIRECT_TRACE**

This grant describes choosing among join orders by estimating processing work on a database sample, with user access permissions taken into account. Claims 7 and 11 further describe comparison and extrapolation of sample results.

**Scope and limits**  Direct evidence that sampled cost estimation was disclosed as an optimizer candidate (C-011), not proof of an implemented production engine. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-036](https://patents.google.com/patent/US12572545B2/en) · Abstract; claims 1, 7, 11 (#CLM-00001, #CLM-00007, #CLM-00011)

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-027

**PROPOSED · INDIRECT_TRACE**

The grant describes estimating workload for exact aggregations or joins under ontology access controls and assigning resource-intensive work to suitable processing nodes.

**Scope and limits**  Cost estimation/routing context; does not establish sampling or production deployment. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-037](https://patents.google.com/patent/US12585648B2/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-028

**PROPOSED · INDIRECT_TRACE**

Application describes reconciling upstream data changes and user edits before storing ontology changes, according to predefined conflict rules.

**Scope and limits**  Ontology update consistency; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-038](https://patents.google.com/patent/US20240354295A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-029

**PROPOSED · INDIRECT_TRACE**

Application describes combining source and user changes, deriving indexing data, and distributing it to multiple ontology stores.

**Scope and limits**  Indexing and representation synchronization; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-039](https://patents.google.com/patent/US20240354325A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-030

**PROPOSED · INDIRECT_TRACE**

Application describes inherited source permissions and further access rules tied to account attributes or ontology entity properties.

**Scope and limits**  Permission policy; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-040](https://patents.google.com/patent/US20240354326A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-031

**PROPOSED · INDIRECT_TRACE**

Application describes registering a model against a modeling objective and using an adapter configuration to integrate it.

**Scope and limits**  Generic model integration; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-041](https://patents.google.com/patent/US20240403103A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-032

**PROPOSED · INDIRECT_TRACE**

Application describes assigning output permissions based on the input permissions associated with nondeterministic model generation.

**Scope and limits**  Generic information governance for LLM output; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-042](https://patents.google.com/patent/US20240403396A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-033

**PROPOSED · INDIRECT_TRACE**

Application describes model evaluation configurations specifying data, an evaluation library and subset definitions for a modeling objective.

**Scope and limits**  Model evaluation; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-043](https://patents.google.com/patent/US20240420258A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-034

**PROPOSED · INDIRECT_TRACE**

Application describes coordinating an LLM run with a state machine, including state transitions informed by model output.

**Scope and limits**  Generic agent orchestration; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-044](https://patents.google.com/patent/US20250110753A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-035

**PROPOSED · INDIRECT_TRACE**

Application describes task delegation between agents with sharing of a task support resource.

**Scope and limits**  Generic multi-agent coordination; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-045](https://patents.google.com/patent/US20250110786A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-036

**PROPOSED · INDIRECT_TRACE**

Application describes matching incoming records to known ontology entities and incorporating user feedback to improve entity resolution.

**Scope and limits**  Generic entity resolution; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-046](https://patents.google.com/patent/US20250165857A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-037

**PROPOSED · INDIRECT_TRACE**

Application describes configuring an evaluator agent and tool to assess information about another agent.

**Scope and limits**  Generic agent evaluation; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-047](https://patents.google.com/patent/US20250199932A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-038

**PROPOSED · INDIRECT_TRACE**

Application describes read/write strategies for coordinating versions of ontology data represented in several databases.

**Scope and limits**  Version consistency; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-048](https://patents.google.com/patent/US20250328533A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-039

**PROPOSED · INDIRECT_TRACE**

Application describes using an LLM to choose an ML model type and data subset and compose a training configuration for an ontology-defined dataset.

**Scope and limits**  Generic ML workflow; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-049](https://patents.google.com/patent/US20250384290A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-040

**PROPOSED · INDIRECT_TRACE**

Application describes balancing query execution among users through tracked compute consumption or estimated pending-query costs under access controls.

**Scope and limits**  Query scheduling and cost estimation context; not direct evidence for sampled optimizer cost. · Patent disclosure only; does not prove deployment, internal topology, or performance. Family grouping is Google Patents metadata, not independent confirmation of legal status. All documents assigned to the same organization; separate family is not independent deployment corroboration.

**Locator** [S-050](https://patents.google.com/patent/US20260017112A1/en) · Abstract

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-041

**PROPOSED · FACT**

An enrollment may contain multiple organizations; organizations enforce project access boundaries, with enrollment-wide exceptions for some administration settings.

**Scope and limits**  Administrative tenancy · No proof of physical isolation or internal database schemas. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-053](https://www.palantir.com/docs/foundry/administration/enrollments-and-organizations) · Enrollments and Organizations

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-042

**PROPOSED · FACT**

AI FDE uses task categories to select relevant tools and documentation; users or the agent can change categories during a task.

**Scope and limits**  AI FDE developer assistant · No inference about classification algorithms or hidden prompts. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-055](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities) · Modes

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-043

**PROPOSED · FACT**

AIP Analyst's civilian coffee-shop scenario describes semantic object-type discovery, filtering and aggregation; usage combines LLM calls and Foundry compute.

**Scope and limits**  Ad-hoc analytics · Example is vendor illustration and not independent operational telemetry. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-056](https://www.palantir.com/docs/foundry/aip-analyst/overview) · Example workflow; Resource consumption

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-044

**PROPOSED · FACT**

Evaluation suites associate test inputs/expected results with target and evaluator functions; metrics support per-case comparisons and repeat-run variation.

**Scope and limits**  AIP Evals · The documentation describes tooling, not independently measured evaluation accuracy. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-057](https://www.palantir.com/docs/foundry/aip-evals/overview) · Core concepts

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-045

**PROPOSED · FACT**

Vendor architecture describes AIP and Foundry operating together with shared services, deployment management, data/context integration and evaluations.

**Scope and limits**  Product-wide conceptual architecture · Conceptual architecture and vendor claims only; no private topology or independent guarantee. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-058](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) · AIP architecture

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-046

**PROPOSED · FACT**

The public design describes open-format data access (including REST, JDBC and S3-compatible interfaces), external asset registration and metadata interoperability.

**Scope and limits**  Platform integration · Claims do not establish all implementation details or benchmark performance. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-059](https://www.palantir.com/docs/foundry/architecture-center/interoperability) · Data interoperability; Metadata interoperability

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-047

**PROPOSED · FACT**

The published data-plane design favors Apache Iceberg tables and offers external virtual catalogs/tables, with data and computation interoperation across platforms.

**Scope and limits**  Data plane · No claim of a universal storage engine, physical implementation or measured duplication rate. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-060](https://www.palantir.com/docs/foundry/architecture-center/multimodal-data-plane) · Any data: MMDP's open data architecture

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-048

**PROPOSED · FACT**

Public architecture separates deployment, data operations and AI capabilities; nine conceptual capability sets share six cross-cutting infrastructure/service categories.

**Scope and limits**  Published platform architecture · Capability taxonomy is not a private deployment map. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-062](https://www.palantir.com/docs/foundry/architecture-center/platforms) · AIP, Foundry, and Apollo: An Enterprise Operating System

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-049

**PROPOSED · FACT**

Rubix is described as a managed hardened Kubernetes environment offering availability, isolation and autoscaling for the platforms.

**Scope and limits**  Civilian hosting substrate · Only public design assertions; no sensitive implementation detail or empirical reliability claim. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-063](https://www.palantir.com/docs/foundry/architecture-center/rubix) · The Rubix substrate; High availability

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-050

**PROPOSED · FACT**

AIP Assist separately provides documentation support modes, conversation/app context and configurable documentation sources.

**Scope and limits**  Support assistant · Do not conflate AIP Assist with customer-defined Chatbots or infer persistent memory. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-064](https://www.palantir.com/docs/foundry/assist/overview) · Get support from AIP Assist; Focus your AIP Assist experience with modes and AIP Chatbots

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-051

**PROPOSED · FACT**

Foundry documents identity provider integration using SAML 2.0 or OpenID Connect 1.0.

**Scope and limits**  External authentication contract · No claim about internal credential infrastructure or live identity checks. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-065](https://www.palantir.com/docs/foundry/authentication/overview) · Authentication

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-052

**PROPOSED · FACT**

Optional event-level sequential execution limits concurrency and preserves event order, while concurrency within an event remains separately configured.

**Scope and limits**  Automation ordering · This is an opt-in event policy, not proof of systemwide ordering or exactly-once execution. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-066](https://www.palantir.com/docs/foundry/automate/condition-settings) · Queue effect executions

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-053

**PROPOSED · FACT**

Automation Logic effects use functions returning ontology edits; staged-write functions need an action wrapper; version pinning/compatibility and object execution modes are documented.

**Scope and limits**  Automation effects · No evidence of hidden commit protocol or atomicity across arbitrary effects. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-067](https://www.palantir.com/docs/foundry/automate/effect-logic) · Logic function; Execution mode

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-054

**PROPOSED · FACT**

The documented runtime ceilings distinguish queued events from already started events; a timed-out run may retain completed effects, while remaining effects do not run.

**Scope and limits**  Automation limits · Public per-automation constraints, not evidence of universal rollback or capacity benchmark. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-068](https://www.palantir.com/docs/foundry/automate/limits) · Automation runtime limits; Automation scale limits

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-055

**PROPOSED · FACT**

Automate documents short-term per-effect retries and later event-level retry strategies; manual retries can target failed effects with current configuration.

**Scope and limits**  Automation failure handling · No undocumented deduplication, exactly-once or retry algorithm claimed. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-069](https://www.palantir.com/docs/foundry/automate/retries) · Configure per-effect automatic retries; Event retries

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-056

**PROPOSED · FACT**

Streaming partition keys are used for per-key ordering in documented Kafka/Flink processing, while CDC primary keys govern deduplicated current views rather than ordered/deduplicated raw event storage.

**Scope and limits**  Civilian data streaming · Per-key order does not establish a global log, global order or implementation outside this scope. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) · Partition keys; Primary keys: Change data capture (CDC) mode

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-057

**PROPOSED · FACT**

Chatbot configuration supports string/object-set variables, visibility management, and deterministic or model-selected updates mapped to application state.

**Scope and limits**  Chatbot state contract · Public variable contract is not evidence of general persistent identity/memory. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-071](https://www.palantir.com/docs/foundry/chatbot-studio/application-state) · Configure application state in AIP Chatbot Studio; Update application variables with chatbots

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-058

**PROPOSED · FACT**

Application commands can act as chatbot tools and have explicit session-retention behavior; optional command configuration is labeled beta.

**Scope and limits**  In-application tool interface · Beta feature and retention note are scope-specific, not evidence of universal session lifetimes. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-072](https://www.palantir.com/docs/foundry/chatbot-studio/commands-as-tools) · Add command tools to an AIP Chatbot; Configure command tools [Beta]

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-059

**PROPOSED · FACT**

SDK/API integration supports session creation, blocking and streaming interactions, and application-state input/output fields; registered resource access is required.

**Scope and limits**  Chatbot public API · No live API credentials or runtime calls used. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-073](https://www.palantir.com/docs/foundry/chatbot-studio/foundry-apis) · What can I do with the APIs?; Deploy an AIP Chatbot to a Developer Console application

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-060

**PROPOSED · FACT**

AIP Chatbot Studio is the renamed AIP Agent Studio; it configures interactive assistants using models, ontology, documents and tools for platform or external SDK/API use.

**Scope and limits**  Chatbot product naming · Current nomenclature may postdate the historical cutoff; no historical rename date stated. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-074](https://www.palantir.com/docs/foundry/chatbot-studio/overview) · AIP Chatbot Studio

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-061

**PROPOSED · FACT**

Retrieval executes for each new user message and supports ontology, document, or user-authored function context. Semantic retrieval requires embedding properties; chunked document retrieval is labeled beta.

**Scope and limits**  Chatbot retrieval contract · Documentation gives interfaces, not private ANN algorithms or internal prompt serialization. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-075](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) · Retrieval context; Ontology context; Document context; Function-backed context

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-062

**PROPOSED · FACT**

Chatbot execution logs are structured events with shared trace identifiers and can be exported through a controlled logging facility; schemas can change.

**Scope and limits**  Observability/logging · Logs can contain sensitive workflow data; no real user logs accessed. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-076](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) · Understanding chatbot execution logs; Common log fields

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-063

**PROPOSED · FACT**

Six current tool categories are documented plus a legacy semantic search tool; prompted and native tool calling differ in support and concurrency options.

**Scope and limits**  Chatbot tool contract · Documented tool capabilities are not proof of all backend orchestration details. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-077](https://www.palantir.com/docs/foundry/chatbot-studio/tools) · Types of tools; Tool mode

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-064

**PROPOSED · FACT**

Managed IDE environments integrate repository workflows, data permissions, model assets and transform/pipeline workflows.

**Scope and limits**  Development workspaces · Product capabilities only, not a private infrastructure map. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-078](https://www.palantir.com/docs/foundry/code-workspaces) · Key features

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-065

**PROPOSED · FACT**

The platform resource browser organizes projects and file-like resources; it also exposes sharing, references and recovery-related views.

**Scope and limits**  Resource organization · No private filesystem metadata architecture established. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-079](https://www.palantir.com/docs/foundry/compass/overview) · Compass

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-066

**PROPOSED · FACT**

The vendor documents agent logging, configuration issues and recovery scenarios. It is an operations guide, not complete evidence of internal agent state transitions.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-080](https://www.palantir.com/docs/foundry/data-connection/agents-troubleshooting) · Troubleshooting reference; Common issues with agent configuration

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-067

**PROPOSED · FACT**

Connectors execute in isolated managed compute containers with configured egress policies; direct and private network connectivity differ; agent worker is identified as legacy.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-081](https://www.palantir.com/docs/foundry/data-connection/architecture) · Foundry worker; Summary

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-068

**PROPOSED · FACT**

OIDC is documented as authentication to supported external sources without persistent static credentials; token availability and renewal are exposed to Data Connection and certain Python environments.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-082](https://www.palantir.com/docs/foundry/data-connection/oidc) · OpenID Connect (OIDC) authentication; Use identity tokens in code

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-069

**PROPOSED · FACT**

Datasets wrap backing files; transactions are classified as snapshot, append, update and delete. The documented branch-specific view resolves file contents at a point in time. This does not imply a cross-dataset atomic transaction.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-083](https://www.palantir.com/docs/foundry/data-integration/datasets) · Transaction types; Branches; Dataset views; Backing filesystem

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-070

**PROPOSED · FACT**

Foundry documents batch, micro-batch and streaming connectivity, a compute-agnostic build framework, lineage/security integration and pipeline management capabilities.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-084](https://www.palantir.com/docs/foundry/data-integration/overview) · Connecting data; Data transformation; Pipeline management

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-071

**PROPOSED · FACT**

The service applies lineage-aware retention policies governing transaction deletion on a dataset and downstream datasets.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) · Data Lifetime

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-072

**PROPOSED · FACT**

The interactive Data Lineage application presents how data flows through the platform; the page documents a user-visible lineage facility.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) · Data Lineage

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-073

**PROPOSED · FACT**

The embedded Ontology guide describes configured local object synchronization, offline PWA interaction, synchronization when connectivity returns, and optional diff synchronization. The page does not specify a convergence or conflict-resolution algorithm.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) · Create an offline-capable application with the embedded Ontology; Use the application offline; Enable peering (optional)

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-074

**PROPOSED · FACT**

Release management describes moving resource versions across separated development/test/production environments, while Global Branching enables workflow development and testing within an isolated branch.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) · Release management; Environment separation in DevOps and Marketplace; Global Branching vs. release management

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-075

**PROPOSED · FACT**

Foundry DevOps packages data-backed workflows for development and deployment; Marketplace provides a storefront for publishing and installing these products.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-089](https://www.palantir.com/docs/foundry/devops/overview) · Foundry DevOps; Marketplace

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-076

**PROPOSED · FACT**

Flow Capture is explicitly beta; screenshots, optional audio transcription, editing and model-assisted document generation are described with export options. This is not a guarantee of feature availability in all enrollments.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-090](https://www.palantir.com/docs/foundry/flow-capture/overview) · Flow Capture; Key features; Exports

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-077

**PROPOSED · FACT**

Resources include datasets and application artifacts; Projects form collaboration and permission boundaries grouping related resources.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-091](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) · Resources; Projects

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-078

**PROPOSED · FACT**

Supported resources can be edited in a single separate branch and actions can run without writing edits back to main. The scope is supported resource types, not universal transactional isolation.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-092](https://www.palantir.com/docs/foundry/global-branching/overview) · Global Branching; Example Global Branching workflow

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-079

**PROPOSED · FACT**

Machinery can build state/transition models from historical observations, manually or by process mining. Log objects are recommended; filtering controls noise and complexity.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-093](https://www.palantir.com/docs/foundry/machinery/process-mining) · Process mining; Settings; Filtering

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-080

**PROPOSED · FACT**

Typed data requirements run during transforms; configured failures can abort a build and outcomes are reported to Data Health. This is an application-defined check mechanism, not a proof of end-to-end data correctness.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-094](https://www.palantir.com/docs/foundry/maintaining-pipelines/define-data-expectations) · Define data expectations; Run; Monitor

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-081

**PROPOSED · FACT**

Portable Marketplace products are described as beta, with Apollo-managed or artifact installation modes. Availability and deployment behavior are enrollment-dependent.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-095](https://www.palantir.com/docs/foundry/marketplace/foundry-products) · Foundry products [Beta]; Install Foundry products

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-082

**PROPOSED · FACT**

The storefront exposes published data products for discovery and installation.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-096](https://www.palantir.com/docs/foundry/marketplace/overview) · Marketplace

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-083

**PROPOSED · FACT**

Model Studio offers no-code training and deployment workflow with selected input datasets and configurable training tasks.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-097](https://www.palantir.com/docs/foundry/model-studio) · Model Studio; Features; Workflow

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-084

**PROPOSED · FACT**

OSv1 to OSv2 migration changes APIs and edit paths: user edits in OSv2 go through Actions. OSv2 changelog datasource behavior does not use the legacy latest-timestamp-wins semantic. The page labels gaps permanent or temporary.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) · Permanent breaking changes; Actions and edits; Changelog and incremental updates

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-085

**PROPOSED · FACT**

Public architecture documentation distinguishes metadata, indexed object databases, query serving, user edits and data-write orchestration functions. The documented OSv1/OSv2 evolution is not evidence of private implementation or a complete transaction model. A planned June 30 2026 deprecation date appears, not proof of actual retirement.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) · Functional components and architecture; Ontology Metadata Service (OMS); Object Set Service (OSS); Actions; Object Data Funnel; Evolution of the Ontology backend

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-086

**PROPOSED · FACT**

Vendor FAQ distinguishes retryable and terminal failures, describes stream checkpoint consistency and input order preservation. This is a scoped product description, not a measured SLA or general global exactly-once guarantee.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) · One of the jobs failed but might succeed if I retry. How do I trigger a rebuild?; What is the expected latency for streaming into the Ontology?; Can I specify a timestamp that my objects will be deduplicated by when using stream datasources in the Ontology?

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-087

**PROPOSED · FACT**

Batch indexing is documented as changelog, merge, database-specific indexing, and preparation stages, using incremental indexing by default and replacement pipelines for schema changes. The guide does not establish a universal atomic cutover or recovery contract.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) · Components of a Funnel batch pipeline; Changelog; Merge changes; Indexing; Hydration; Live and replacement Funnel pipelines

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-088

**PROPOSED · FACT**

Streaming object update order follows stream arrival order and fields are replaced for the given primary key; out-of-order input can yield unintended values. The reported strategy is scoped to streaming, not timestamp conflict resolution.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) · Current product limitations of streaming object types; Debugging streaming pipelines

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-089

**PROPOSED · FACT**

Data Health separates monitoring views across multiple resources from individual resource content/schema checks, and supports alerts.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-104](https://www.palantir.com/docs/foundry/observability/data-health) · Feature areas; When to use each feature; Alerts and notifications

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-090

**PROPOSED · FACT**

Public observability tools include monitoring, metrics, execution detail, logs and traces, with Workflow Lineage offering specific Ontology/AIP execution visibility. No telemetry coverage or operational performance is independently measured.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-105](https://www.palantir.com/docs/foundry/observability/overview) · Observability; Monitoring; Metrics; Debugging; Ontology and AIP observability

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-091

**PROPOSED · FACT**

OSS describes tiered execution and backend/operation limits. A short paginated response does not imply completion; clients should follow the continuation token. This is a published usage contract, not evidence of optimizer implementation.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-106](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) · Query execution strategies; Execution strategy comparison; Pagination and memory limits

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-092

**PROPOSED · FACT**

The current documented compute accounting model takes effect Jan 1 2026 and distinguishes cumulative use and query-type minimum overhead. Earlier compute model sections are explicitly legacy. This does not measure customer workload cost.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.

**Locator** [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) · Ontology Query Compute (2026); Factor 1: Number of users and agents; Factor 2: Query type

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-093

**PROPOSED · FACT**

Ontology MCP exposes data reads and predefined actions under authenticated permissions, whereas Palantir MCP is described as supporting development of platform resources and ontology structure rather than production data writes.

**Scope and limits**  Civilian MCP API boundary · Documented distinction is interface-level only; no actual endpoint access or private server inference. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-108](https://www.palantir.com/docs/foundry/ontology-mcp) · What is Ontology MCP?; Ontology MCP vs. Palantir MCP

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-094

**PROPOSED · FACT**

The document illustrates alternative no-code and code-based MCP integrations and how configured objects, action types and query functions are exposed as tools.

**Scope and limits**  Illustrative civilian integration pattern · Example architecture is not evidence that the depicted agents or topology run in production. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-109](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) · Agents consuming the ontology; Tools exposed through Ontology MCP; Agents as tools

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-095

**PROPOSED · FACT**

The TypeScript SDK and public v2 WebSocket interface document subscription requests, acknowledgments/errors, subscription replacement and streaming object updates.

**Scope and limits**  SDK/API version 2 object-set subscriptions · No connected instance, live WebSocket test or hidden delivery guarantee. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-110](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) · Endpoint; Message format; Managing subscriptions; Object set updates

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-096

**PROPOSED · FACT**

Beta scenarios provide isolated what-if edits with expiry and automatic rebasing, explicitly not historical snapshots; merging changes invokes separate action criteria.

**Scope and limits**  Scenario API beta · Explicitly not evidence of MVCC snapshots or a historical time-travel facility. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-111](https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario) · Common use cases; Time to live; Auto-rebasing; Global Branching vs. Ontology scenarios

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-097

**PROPOSED · FACT**

The vendor describes embedding-based nearest-vector retrieval and options for using supplied or custom embedding models.

**Scope and limits**  Semantic retrieval concepts · No disclosed ANN index architecture, compression scheme or accuracy benchmark. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-112](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) · Semantic search

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-098

**PROPOSED · FACT**

Beta peer profiles act as reusable authorized sharing configurations rather than individually configuring each connection.

**Scope and limits**  Authorized data-sharing configuration beta · Public configuration abstraction, not proof of actual private deployment or network architecture. Current snapshot observed 2026-12-27; applicability before 2026-08-23 not established.

**Locator** [S-114](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) · Use peer profiles to streamline authorized data sharing across peer connections; Key concepts

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-099

**PROPOSED · FACT**

Pilot describes a prompt-driven frontend builder with generated Ontology entities, code, seed data and a specialized-agent application workflow. Public feature claims do not disclose the agent internals or prove output correctness.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-115](https://www.palantir.com/docs/foundry/pilot/overview) · Pilot; Key capabilities; How Pilot works

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-100

**PROPOSED · FACT**

The interface distinguishes column expressions from whole-table transforms and supports reusable versioned UDFs plus trained-model inference nodes. Subgraphs are labelled beta.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-116](https://www.palantir.com/docs/foundry/pipeline-builder/transforms-overview) · Using transforms in Pipeline Builder; User-defined functions; Trained models

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-101

**PROPOSED · FACT**

The vendor frames enterprise decisions in terms of data, logic and actions and lists connectivity, modelling, Ontology, analytics, application, delivery and governance capabilities. This is a product overview, not verified internal topology.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-117](https://www.palantir.com/docs/foundry/platform-overview) · The Ontology; Decision components; Platform capabilities

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-102

**PROPOSED · FACT**

Resource management documents usage visibility, enrollment limits and administrative allocation; resource usage is attributed through project and usage-account hierarchies.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-118](https://www.palantir.com/docs/foundry/resource-management/overview) · Resource Management; Usage visibility

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-103

**PROPOSED · FACT**

The documented resource-queue mechanism bounds concurrent compute use, assigns projects to queue types and distinguishes job, continuous and session compute. No scheduler algorithm is established.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) · Resource queues; Enrollment details; Resource queue types; Compute types

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-104

**PROPOSED · FACT**

The vendor describes dataset transaction retention as policy-based deletion and points to policy execution and management. This is not a measured deletion guarantee.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Initial connection timeout; one normal GET retry returned HTTP 200.; Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-120](https://www.palantir.com/docs/foundry/retention/overview) · Retention; Policy execution; Manage retention policies

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-105

**PROPOSED · FACT**

For fully managed cloud only, documentation separates high availability from backups, platform metadata/configuration recovery from object-storage durability, and vendor from customer backup responsibilities. On-premises arrangements differ; documented policy is not proof of a recovery test.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Initial connection timeout; one normal GET retry returned HTTP 200.; Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-121](https://www.palantir.com/docs/foundry/security/disaster-recovery) · Disaster recovery; Automated backups; Platform metadata and configuration; Customer data in object storage; Shared responsibility

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-106

**PROPOSED · FACT**

Projects are the primary discretionary role-grant boundary; roles provide permission sets, while mandatory access controls also apply. This is a published authorization model, not an exhaustive audit of enforcement.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-122](https://www.palantir.com/docs/foundry/security/projects-and-roles) · Projects and roles; Projects and resources; Roles

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-107

**PROPOSED · FACT**

Identity providers validate login and supply user and group information; groups are the usual access-grant unit rather than individual assignment.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-123](https://www.palantir.com/docs/foundry/security/users-and-groups) · Users; Groups

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-108

**PROPOSED · FACT**

The interactive workspace surfaces resource dependencies, usage/evaluation results, and execution diagnostics across workflows, complementing Pipeline Builder and Data Lineage. Access is configurable. This does not establish a complete internal execution graph.

**Scope and limits**  Civilian/general enterprise data systems; published contract only · Current retrieved documentation; absent dated archival snapshot does not establish content as of 2026-08-23.; Vendor-authored evidence shares the same root; no independent implementation validation.; No publication/update date found in inspected metadata or documentation body; not inferred from retrieval.

**Locator** [S-124](https://www.palantir.com/docs/foundry/workflow-lineage/overview) · Workflow Lineage; When to use Workflow Lineage; Access control

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-109

**PROPOSED · FACT**

Компания повторяет гражданское описание платформ данных, организации поставки ПО и генеративного ИИ.

**Scope and limits**  SEC filing; corporate product self-description · HTTP 200; дата периода установлена, отдельная дата подачи не проверена. Оба отчёта имеют один источник утверждений, независимыми подтверждениями не считать.

**Locator** [S-126](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000041/pltr-20260630.htm) · Part I Item 2: Management’s Discussion and Analysis, Overview; extracted text lines 3112–3115

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

### O-110

**PROPOSED · FACT**

Conjure describes a type-safe API definition toolchain generating multi-language client/server interfaces from a shared definition. Its compiler translates YAML definitions to a JSON IR for generators.

**Scope and limits**  Public authored toolchain documentation; historical Git revision predates cutoff; read in live check only · Evidence of public toolchain and author claims, not evidence that any particular Foundry subsystem uses it, nor that all services do. No deployment verified.

**Locator** [S-127](https://github.com/palantir/conjure/blob/88dfeb4d7246b1b496c2bf6cffe579e4767a4e2e/readme.md) · readme.md L11–17, L22–35

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-111

**PROPOSED · FACT**

Dialogue identifies itself as an HTTP RPC client library for Conjure-defined interfaces and documents compatibility with generated Java client bindings.

**Scope and limits**  Public authored library documentation; historical Git revision predates cutoff; read in live check only · Evidence of documented library role, not production adoption, universal RPC semantics or closed topology. Same author root as Conjure; two docs are not independent vendor confirmation.

**Locator** [S-128](https://github.com/palantir/dialogue/blob/4fcdcf4cefa289f3456b42d557cd1cc992926136/README.md) · README.md L7–17, L25–30

**Retrieved** 2026-12-27 · **Historical relation** PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION

### O-112

**PROPOSED · FACT**

Official Agent Stack documentation describes persisting task context and progress in sessions, typed context items, and events driving state transitions.

**Scope and limits**  Current vendor-declared public functionality; no version/publication timestamp exposed; cannot date this contract to historical cutoff · Search-rendered page not raw HTTP; no body hash. Session persistence is not proof of a universal long-term memory mechanism, hidden implementation, exact storage backend, or dynamic model routing. Features labeled coming soon are not present-tense availability evidence.

**Locator** [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) · Core concepts → Sessions, Context items, Events and state transitions (rendered L182–204)

**Retrieved** 2026-12-27 · **Historical relation** NOT_PINNED_TO_HISTORICAL_CUTOFF

## Hypotheses

The 24 entries below retain the original wording, assessment and alternatives. Each source ID links to a classified pointer; evidence context is separate from direct disclosure and never promotes the registered assessment. An empty observation field means that no specific observation has been linked.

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
| Related reviewed observations | [O-001](#o-001) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-058](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-117](https://www.palantir.com/docs/foundry/platform-overview) |
| Contextual pointers (not direct corroboration) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) |
| Source relations | [S-058](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) PUBLIC_LEAD · [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-117](https://www.palantir.com/docs/foundry/platform-overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-001](#o-001) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) [S-091](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) [S-124](https://www.palantir.com/docs/foundry/workflow-lineage/overview) |
| Contextual pointers (not direct corroboration) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) |
| Source relations | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) PUBLIC_LEAD · [S-091](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources) PUBLIC_LEAD · [S-124](https://www.palantir.com/docs/foundry/workflow-lineage/overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-001](#o-001) [O-004](#o-004) [O-005](#o-005) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-052](https://www.palantir.com/docs/apollo/core/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Contextual pointers (not direct corroboration) | [S-052](https://www.palantir.com/docs/apollo/core/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Source relations | [S-052](https://www.palantir.com/docs/apollo/core/overview) CONTEXT_ONLY · [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) PUBLIC_LEAD · [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-001](#o-001) [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-001](#o-001) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-084](https://www.palantir.com/docs/foundry/data-integration/overview) |
| Contextual pointers (not direct corroboration) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) |
| Source relations | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-084](https://www.palantir.com/docs/foundry/data-integration/overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) PUBLIC_LEAD · [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) PUBLIC_LEAD · [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) PUBLIC_LEAD · [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) PUBLIC_LEAD · [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) PUBLIC_LEAD · [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) PUBLIC_LEAD · [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) PUBLIC_LEAD · [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-106](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-106](https://www.palantir.com/docs/foundry/ontologies/oss-limitations) PUBLIC_LEAD · [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) PUBLIC_LEAD · [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) PUBLIC_LEAD |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | [O-026](#o-026) |
| Public pointers | [S-035](https://patents.google.com/patent/US12561339B2/en) [S-036](https://patents.google.com/patent/US12572545B2/en) [S-037](https://patents.google.com/patent/US12585648B2/en) [S-038](https://patents.google.com/patent/US20240354295A1/en) [S-039](https://patents.google.com/patent/US20240354325A1/en) [S-040](https://patents.google.com/patent/US20240354326A1/en) [S-041](https://patents.google.com/patent/US20240403103A1/en) [S-042](https://patents.google.com/patent/US20240403396A1/en) [S-043](https://patents.google.com/patent/US20240420258A1/en) [S-044](https://patents.google.com/patent/US20250110753A1/en) [S-045](https://patents.google.com/patent/US20250110786A1/en) [S-046](https://patents.google.com/patent/US20250165857A1/en) [S-047](https://patents.google.com/patent/US20250199932A1/en) [S-048](https://patents.google.com/patent/US20250328533A1/en) [S-049](https://patents.google.com/patent/US20250384290A1/en) [S-050](https://patents.google.com/patent/US20260017112A1/en) [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) |
| Contextual pointers (not direct corroboration) | [S-035](https://patents.google.com/patent/US12561339B2/en) [S-037](https://patents.google.com/patent/US12585648B2/en) [S-050](https://patents.google.com/patent/US20260017112A1/en) [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) |
| Source relations | [S-035](https://patents.google.com/patent/US12561339B2/en) CONTEXT_ONLY · [S-036](https://patents.google.com/patent/US12572545B2/en) DIRECT_DISCLOSURE_NOT_DEPLOYMENT · [S-037](https://patents.google.com/patent/US12585648B2/en) CONTEXT_ONLY · [S-038](https://patents.google.com/patent/US20240354295A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-039](https://patents.google.com/patent/US20240354325A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-040](https://patents.google.com/patent/US20240354326A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-041](https://patents.google.com/patent/US20240403103A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-042](https://patents.google.com/patent/US20240403396A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-043](https://patents.google.com/patent/US20240420258A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-044](https://patents.google.com/patent/US20250110753A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-045](https://patents.google.com/patent/US20250110786A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-046](https://patents.google.com/patent/US20250165857A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-047](https://patents.google.com/patent/US20250199932A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-048](https://patents.google.com/patent/US20250328533A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-049](https://patents.google.com/patent/US20250384290A1/en) TOPICAL_OTHER_CLAIMS_NOT_DIRECT_C011 · [S-050](https://patents.google.com/patent/US20260017112A1/en) CONTEXT_ONLY · [S-107](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) CONTEXT_ONLY |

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
| Related reviewed observations | [O-002](#o-002) [O-005](#o-005) |
| Related proposed observations (not confirmations) | [O-056](#o-056) [O-088](#o-088) [O-095](#o-095) |
| Public pointers | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-110](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Source relations | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) DIRECT_PUBLIC_INTERFACE_CONTRACT_NOT_TOPOLOGY · [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) DIRECT_PUBLIC_INTERFACE_CONTRACT_NOT_TOPOLOGY · [S-110](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions) DIRECT_PUBLIC_INTERFACE_CONTRACT_NOT_TOPOLOGY · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY · [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) CONTEXT_ONLY |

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
| Related reviewed observations | [O-002](#o-002) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Contextual pointers (not direct corroboration) | [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) |
| Source relations | [S-070](https://www.palantir.com/docs/foundry/building-pipelines/streaming-keys) PUBLIC_LEAD · [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | [O-110](#o-110) [O-111](#o-111) |
| Public pointers | [S-127](https://github.com/palantir/conjure/blob/88dfeb4d7246b1b496c2bf6cffe579e4767a4e2e/readme.md) [S-128](https://github.com/palantir/dialogue/blob/4fcdcf4cefa289f3456b42d557cd1cc992926136/README.md) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-127](https://github.com/palantir/conjure/blob/88dfeb4d7246b1b496c2bf6cffe579e4767a4e2e/readme.md) DIRECT_PUBLIC_LIBRARY_CONTRACT_NOT_DEPLOYMENT · [S-128](https://github.com/palantir/dialogue/blob/4fcdcf4cefa289f3456b42d557cd1cc992926136/README.md) DIRECT_PUBLIC_LIBRARY_CONTRACT_NOT_DEPLOYMENT |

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
| Related reviewed observations | [O-003](#o-003) |
| Related proposed observations (not confirmations) | [O-112](#o-112) |
| Public pointers | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-077](https://www.palantir.com/docs/foundry/chatbot-studio/tools) [S-108](https://www.palantir.com/docs/foundry/ontology-mcp) [S-109](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) |
| Contextual pointers (not direct corroboration) | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) |
| Source relations | [S-054](https://www.palantir.com/docs/foundry/agents/overview) CONTEXT_ONLY · [S-077](https://www.palantir.com/docs/foundry/chatbot-studio/tools) PUBLIC_LEAD · [S-108](https://www.palantir.com/docs/foundry/ontology-mcp) PUBLIC_LEAD · [S-109](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture) PUBLIC_LEAD · [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) CONTEXT_ONLY |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | [O-112](#o-112) |
| Public pointers | [S-075](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) [S-076](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) [S-112](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) |
| Contextual pointers (not direct corroboration) | [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) |
| Source relations | [S-075](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context) PUBLIC_LEAD · [S-076](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging) PUBLIC_LEAD · [S-112](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search) PUBLIC_LEAD · [S-129](https://www.palantir.com/docs/foundry/aip/agent-stack) CONTEXT_ONLY |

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
| Related reviewed observations | [O-001](#o-001) [O-003](#o-003) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-065](https://www.palantir.com/docs/foundry/authentication/overview) [S-122](https://www.palantir.com/docs/foundry/security/projects-and-roles) [S-123](https://www.palantir.com/docs/foundry/security/users-and-groups) |
| Contextual pointers (not direct corroboration) | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) |
| Source relations | [S-054](https://www.palantir.com/docs/foundry/agents/overview) CONTEXT_ONLY · [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-065](https://www.palantir.com/docs/foundry/authentication/overview) PUBLIC_LEAD · [S-122](https://www.palantir.com/docs/foundry/security/projects-and-roles) PUBLIC_LEAD · [S-123](https://www.palantir.com/docs/foundry/security/users-and-groups) PUBLIC_LEAD |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) [S-092](https://www.palantir.com/docs/foundry/global-branching/overview) [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) PUBLIC_LEAD · [S-092](https://www.palantir.com/docs/foundry/global-branching/overview) PUBLIC_LEAD · [S-098](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes) PUBLIC_LEAD · [S-099](https://www.palantir.com/docs/foundry/object-backend/overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-004](#o-004) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-012](https://github.com/palantir/fedstart-helm-charts/commit/39b6e8f64caa932bbd18c85d54022cb72ce4f915) [S-013](https://github.com/palantir/fedstart-helm-charts/commit/599264ebc74f2d4e0c8719b41cc0d7e8267a207f) [S-052](https://www.palantir.com/docs/apollo/core/overview) [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) |
| Contextual pointers (not direct corroboration) | [S-052](https://www.palantir.com/docs/apollo/core/overview) |
| Source relations | [S-012](https://github.com/palantir/fedstart-helm-charts/commit/39b6e8f64caa932bbd18c85d54022cb72ce4f915) PUBLIC_LEAD · [S-013](https://github.com/palantir/fedstart-helm-charts/commit/599264ebc74f2d4e0c8719b41cc0d7e8267a207f) PUBLIC_LEAD · [S-052](https://www.palantir.com/docs/apollo/core/overview) CONTEXT_ONLY · [S-088](https://www.palantir.com/docs/foundry/devops-release-management/overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-005](#o-005) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-004](https://blog.palantir.com/manufacturing-with-the-connected-edge-f8d8871ec437) [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) [S-114](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) |
| Contextual pointers (not direct corroboration) | [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Source relations | [S-004](https://blog.palantir.com/manufacturing-with-the-connected-edge-f8d8871ec437) PUBLIC_LEAD · [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) PUBLIC_LEAD · [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) CONTEXT_ONLY · [S-114](https://www.palantir.com/docs/foundry/peer-manager/peer-profiles) PUBLIC_LEAD |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) [S-120](https://www.palantir.com/docs/foundry/retention/overview) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-085](https://www.palantir.com/docs/foundry/data-lifetime/overview) PUBLIC_LEAD · [S-086](https://www.palantir.com/docs/foundry/data-lineage/overview) PUBLIC_LEAD · [S-120](https://www.palantir.com/docs/foundry/retention/overview) PUBLIC_LEAD |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-055](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities) [S-096](https://www.palantir.com/docs/foundry/marketplace/overview) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-055](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities) PUBLIC_LEAD · [S-096](https://www.palantir.com/docs/foundry/marketplace/overview) PUBLIC_LEAD |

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
| Related reviewed observations | [O-001](#o-001) [O-002](#o-002) [O-005](#o-005) |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Contextual pointers (not direct corroboration) | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) |
| Source relations | [S-061](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) CONTEXT_ONLY · [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) PUBLIC_LEAD · [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) PUBLIC_LEAD · [S-102](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) PUBLIC_LEAD · [S-103](https://www.palantir.com/docs/foundry/object-indexing/overview) CONTEXT_ONLY · [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) CONTEXT_ONLY |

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
| Related reviewed observations | None linked |
| Related proposed observations (not confirmations) | None linked |
| Public pointers | [S-054](https://www.palantir.com/docs/foundry/agents/overview) [S-074](https://www.palantir.com/docs/foundry/chatbot-studio/overview) [S-097](https://www.palantir.com/docs/foundry/model-studio) |
| Contextual pointers (not direct corroboration) | None recorded |
| Source relations | [S-054](https://www.palantir.com/docs/foundry/agents/overview) PUBLIC_LEAD · [S-074](https://www.palantir.com/docs/foundry/chatbot-studio/overview) PUBLIC_LEAD · [S-097](https://www.palantir.com/docs/foundry/model-studio) PUBLIC_LEAD |

[Back to the claim index](#hypotheses)
