# L2 — Peer and disconnected interfaces

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    A04["A04 Illustrative peer enrollment (actual configuration unknown)"]
    V04["V04 Ontology language and metadata"]
    V13["V13 Automation effects"]
    V20["V20 Ontology peering"]
    V21["V21 Embedded/offline interaction"]
    V20 -. "I24 D" .-> A04
    V20 -. "I25 D" .-> A04
    A04 -. "I26 D" .-> V20
    V21 -. "I27 R" .-> V04
    V20 -. "I32 R" .-> V13
```
