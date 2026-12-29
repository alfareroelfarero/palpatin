# L1 — Capability decomposition

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    subgraph logical["Analytical capability groups (no physical boundary)"]
      subgraph G01["G01 Connectivity, data and computation"]
        V01["V01 Data connectivity"]
        V02["V02 Dataset abstraction"]
        V03["V03 Pipeline computation"]
        V08["V08 Stream data contract"]
        V09["V09 Compute resource allocation"]
        V24["V24 Public transport libraries/interfaces"]
      end
      subgraph G02["G02 Ontology and object interfaces"]
        V04["V04 Ontology language and metadata"]
        V05["V05 Object data indexing orchestration"]
        V06["V06 Object query interface"]
        V07["V07 Ontology Actions interface"]
        V22["V22 Object backend generation"]
        V25["V25 Object identity and reference mapping"]
      end
      subgraph G03["G03 AI and configured workflows"]
        V10["V10 AIP configured assistant"]
        V11["V11 Retrieval and session context"]
        V12["V12 Configured tools and functions"]
        V13["V13 Automation effects"]
        V23["V23 Evaluation and scenario surfaces"]
        V26["V26 Model development"]
      end
      subgraph G04["G04 Identity, governance and observability"]
        V14["V14 Identity federation"]
        V15["V15 Project authorization"]
        V16["V16 Lineage and observability"]
        V17["V17 Retention and recovery"]
        V28["V28 Resource catalog and project boundary"]
      end
      subgraph G05["G05 Software and resource delivery"]
        V18["V18 Resource release workflow"]
        V19["V19 Apollo Hub and Spoke contracts"]
        V27["V27 Developer and product tooling"]
      end
      subgraph G06["G06 Sharing and disconnected views"]
        V20["V20 Ontology peering"]
        V21["V21 Embedded/offline interaction"]
      end
    end
    OPAQUE["X01–X13: Unknown internals; not physical nodes"]
```
