# Canonical architectural reconstruction — historical hypothesis snapshot 2026-08-23

> **Visual reading:** [System map, four graphs, five control loops and subsystem boundaries](../docs/ATLAS.md). All figures mark public observations (O), hypotheses (H), unknowns (U), and independent models (M). Read the exact O/C/U records before drawing conclusions.

This is a research abstraction, not an independently verified production topology. Read the [public evidence](../evidence/README.md) and [claim register](CLAIMS.json). The original private corpus is withheld.

[Stage 05: scoped logical capability catalog and interface views](system/README.md). Historical claims below are unchanged.

[Stage 06: falsification workbook and provisional source leads](falsification/README.md). Historical claims remain unchanged.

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
