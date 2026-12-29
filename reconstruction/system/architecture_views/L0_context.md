# L0 — Civilian context

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    A01["A01 Office inventory operator [I]"] -. "I01 I" .-> V01["V01 Connectivity"]
    A02["A02 Software maintainer [I]"] -. "I21 I" .-> V18["Software release capabilities"]
    V18 -. "I22 U" .-> V19["Apollo logical delivery"]
    V19 -. "I23 I" .-> A03["A03 Illustrative environment"]
    V20["V20 Peering interface"] -. "I24/I25 D" .-> A04["A04 Peer context [U]"]
    A04 -. "I26 D" .-> V20
```
