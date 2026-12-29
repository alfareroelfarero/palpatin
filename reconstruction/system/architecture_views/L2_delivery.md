# L2 — Separate software delivery loop

Logical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.

```mermaid
flowchart TB
    A02["A02 Fictional software maintainer"]
    A03["A03 Illustrative managed environment"]
    V18["V18 Resource release workflow"]
    V19["V19 Apollo Hub and Spoke contracts"]
    V27["V27 Developer and product tooling"]
    A02 -. "I21 I" .-> V18
    V18 -. "I22 U" .-> V19
    V19 -. "I23 I" .-> A03
    V27 -. "I35 D" .-> V18
```
