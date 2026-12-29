# L2 — Data and object contracts

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    A01["A01 Fictional office inventory operator / external record provider"]
    V01["V01 Data connectivity"]
    V02["V02 Dataset abstraction"]
    V03["V03 Pipeline computation"]
    V04["V04 Ontology language and metadata"]
    V05["V05 Object data indexing orchestration"]
    V06["V06 Object query interface"]
    V07["V07 Ontology Actions interface"]
    V08["V08 Stream data contract"]
    V09["V09 Compute resource allocation"]
    V16["V16 Lineage and observability"]
    V17["V17 Retention and recovery"]
    V22["V22 Object backend generation"]
    V24["V24 Public transport libraries/interfaces"]
    V25["V25 Object identity and reference mapping"]
    A01 -. "I01 I" .-> V01
    V01 -. "I02 R" .-> V02
    V02 -. "I03 D" .-> V03
    V03 -. "I04 R" .-> V05
    V04 -. "I05 R" .-> V05
    V05 -. "I06 D" .-> V22
    V22 -. "I07 D" .-> V06
    V07 -. "I12 D" .-> V05
    V08 -. "I13 D" .-> V05
    V09 -. "I14 D" .-> V03
    V03 -. "I19 D" .-> V16
    V02 -. "I20 D" .-> V17
    V24 -. "I28 D" .-> V06
    V25 -. "I33 R" .-> V04
```
