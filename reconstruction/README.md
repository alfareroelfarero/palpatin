[PALPATINE](../README.md) · [Русский](../README.ru.md) · [Repository map / Карта репозитория](../docs/REPOSITORY_MAP.md)

# Public reconstruction

**02 / Capability atlas and hypotheses · Карта возможностей и гипотезы**

What can a reader actually establish from the public information? The PALPATINE map organizes documented capabilities, bounded hypotheses and unresolved questions about civilian enterprise software. It is not a map of verified private services.

**[Open the capability catalog →](system/component_catalog.md)** · [Inspect all 36 relations](../docs/atlas-v2/relations.md) ([Русский](../docs/atlas-v2/relations.ru.md)) · [Read the evidence](../evidence/README.md)

> **По-русски:** 28 логических карточек объясняют доступные функции, а 36 связей показывают, как их можно описать и какими документами они ограничены. Это не восстановленный закрытый исходный код. Наша собственная архитектура хранится отдельно.

## The map / Карта возможностей

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/public-flow-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/public-flow-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/public-flow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/public-flow.svg">
  <img src="../docs/editorial/guide/en/public-flow.svg" width="100%" alt="An illustrative path from records to a decision and action. Software delivery is separate; solid and dashed lines carry different relationship types.">
</picture>

**[Full 28-capability landscape · EN](../docs/editorial/architecture/public-landscape.svg) · [Полная карта · RU](../docs/editorial/architecture/public-landscape-ru.svg)** — six analytical groups, not physical deployment tiers.

| Group | Logical cards | Scope |
|---|---:|---|
| G01 · Data and computation | 6 | Source connectivity, datasets, computations and interfaces. |
| G02 · Ontology and objects | 6 | Logical types, identity, actions, indexes and queries. |
| G03 · AI and workflows | 6 | Configured assistant, tools, context, automation and evaluation. |
| G04 · Identity and governance | 5 | Authority, lineage, retention and resource boundaries. |
| G05 · Software delivery | 3 | Development, release and deployment capabilities. |
| G06 · Sharing and offline | 2 | Documented peering and embedded/offline surfaces. |
| **Total** | **28** | A selected catalogue, not a claim of complete product coverage. |

## How to read the 36 logical relationships

The [interface register](system/interface_matrix.md) records the relationship type and its exact scope separately from how far reviewers checked the source observations. A reviewed observation can provide context for an unknown link.

| Relationship type | Total | At least one reviewed observation | Proposed only |
|---|---:|---:|---:|
| Documented description (D) | 18 | 6 | 12 |
| Bounded reconstruction / hypothesis (H) | 12 | 7 | 5 |
| Illustration (I) | 5 | 2 | 3 |
| Unknown (U) | 1 | 1 | 0 |

Neither relationship counts nor review counts certify a runtime interaction. The catalogue's 13 opaque boundaries comprise 12 inherited open questions and one additional audit-coverage gap, not 13 confirmed services.

## From observation to a remaining question

- **[O-002](../docs/EVIDENCE_MAP.md#o-002):** the public documentation describes indexing coordination.
- **[C-009](../docs/EVIDENCE_MAP.md#c-009):** the registered hypothesis concerns replacement representations; the O-002 relationship is context only.
- **[U-02](UNKNOWNS.md#u-02--funnel-crash-consistency):** recovery remains UNKNOWN; the [C-009 falsification card](falsification/hypothesis_cards/C-009.md) preserves alternative explanations. The newer [P2-O09 overlay](ewtar2-application/README.md#new-current-document-overlay) describes one public textual statement, not an actual or historical internal implementation.

Read these records as a navigation sequence. The path does not prove a candidate mechanism and it does not assert a new graph edge between the claim and the open question.

## Further routes

| Read for… | Open |
|---|---|
| The full capability inventory and evidence scope | [Scoped system decomposition](system/README.md) · [Component catalog](system/component_catalog.md) |
| Provenance and time | [Evidence graph](provenance/README.md) · [Timeline](provenance/timeline.md) |
| Competing hypotheses and what could distinguish them | [Claim register: 24 historical claims](CLAIMS.json) · [Falsification workbook](falsification/README.md) · [12 open questions](UNKNOWNS.md) |
| Later public-document verification, separately dated | [EWTAR 2.0 applied study](ewtar2-application/README.md) · [Append-only receipt](ewtar2-application/provenance_receipt_v1.json) |
| PALPATINE's own engineering proposals and executable examples | [Independent architecture](../architecture/README.md) · [Proposed contracts](../specs/README.md) · [Research models](../research/README.md) |

## Canonical architectural reconstruction — historical hypothesis snapshot 2026-08-23

The following preserved conceptual synthesis is the historical research abstraction, not newly verified vendor topology. See [visual atlas](../docs/ATLAS.md), [public evidence](../evidence/README.md) and [claim register](CLAIMS.json). The original private corpus is withheld. The retrospective system decomposition and falsification workbook are separate scopes. Later observations do not establish historic deployment.

## A coupled operational system

```mermaid
flowchart TD
    W[External world] --> I[Ingestion and connectivity]
    I --> D[Durable data and compute]
    D --> S[Semantic mapping and entity resolution]
    S --> O[Logical operational ontology]
    O --> P[Physical representations and synchronization]
    P --> Q[Query and authorization]
    Q --> A[Human or agent decision]
    A --> E[Governed action and workflow]
    E --> W
    R[Resource identity and governance] -.-> O
    V[Version and lineage] -.-> P
    L[Delivery and reconciliation] -.-> D
    L -.-> E
```

Four coupled graphs (conceptual synthesis):
- Resource: identifiers, projects, datasets, models, applications, deployments, ownership.
- Operational: types, properties, relationships, interfaces, Actions and Functions.
- Dependency/lineage: transformations, mapping, data, build/release/deploy, retention.
- Execution/decision: queries, workflows, agent traces, model calls, review, effects.

Their shared temporal dimension is represented as a version lattice, not a single global clock. An action can appear in all four graphs. This does not entail one physical graph database.

Five control loops (conceptual synthesis):
1. Operational: world → governed observation → semantic world → decision → action → outcome.
2. Software delivery: code/config → build → artifact → release → desired/reported state → promotion or rollback.
3. Organizational learning: deployment experience → reusable primitive → release → next deployment.
4. Edge/reconciliation: local subset → offline action → reconnect → reconcile.
5. Lifecycle/governance: create → use → lineage → retention/deletion → distributed acknowledgement.

## Boundary model

| Domain | Working model | Limit |
|---|---|---|
| Connectivity | Heterogeneous ingestion; batch/stream/field interfaces | Actual deployment-specific connector mix unknown |
| Storage and compute | Durable source state and several compute/storage representations | Not a universal database or identified physical engine |
| Semantics | Logical ontology separate from materialized object representation | Exact canonical consistency not established |
| Indexing | Funnel-style versioned transformation and synchronization | Crash and acknowledgement protocol unknown |
| Query | Logical planner, capability routing and resource scheduling | Patents do not establish production optimizer |
| Agents | Versioned actor operating against typed tools/permissions | Hidden prompt/context, routing and generic memory unresolved |
| Decisions | Human/agent decision traces, actions, scenarios and consequences | General causal inference mechanism unverified |
| Security | Permission and identity scope across query, tools and effects | No claim of literal common request or uniform policy implementation |
| Transport | Distinct consistency/ordering domains | No proof of a universal or absent message bus |
| Deployment | Desired/reported state, versioned artifacts, rollout/rollback | Exact internal storage/key/transaction model unknown |
| Edge | Local subset and reconciliation | Merge algorithm unresolved |
| Lifecycle | Retention, lineage, distributed governance | Exact coordination/atomicity unknown |

The model deliberately avoids equating Highbury with a named database, claiming a universal ACID boundary, or assuming a universal agent memory store. Taxonomies and formal abstractions are analytical constructs, not names of undocumented proprietary services.

The primary investigation continues through [UNKNOWNS.md](UNKNOWNS.md). [architecture/](../architecture/) and [specs/](../specs/) are independent reference-design artifacts, not sources of external facts.
