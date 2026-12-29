# L2 — Illustrative civilian business-operation loop

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    A01["A01 Fictional office inventory operator / external record provider"]
    V06["V06 Object query interface"]
    V07["V07 Ontology Actions interface"]
    V10["V10 AIP configured assistant"]
    V11["V11 Retrieval and session context"]
    V12["V12 Configured tools and functions"]
    V13["V13 Automation effects"]
    V14["V14 Identity federation"]
    V15["V15 Project authorization"]
    V23["V23 Evaluation and scenario surfaces"]
    V26["V26 Model development"]
    V28["V28 Resource catalog and project boundary"]
    V06 -. "I08 R" .-> V10
    V10 -. "I09 R" .-> V11
    V10 -. "I10 D" .-> V12
    V12 -. "I11 D" .-> V07
    V14 -. "I15 D" .-> V15
    V15 -. "I16 R" .-> V06
    V15 -. "I17 R" .-> V07
    V13 -. "I18 D" .-> V07
    V23 -. "I29 R" .-> V10
    V06 -. "I30 I" .-> A01
    A01 -. "I31 I" .-> V07
    V26 -. "I34 R" .-> V10
    V28 -. "I36 D" .-> V15
```
