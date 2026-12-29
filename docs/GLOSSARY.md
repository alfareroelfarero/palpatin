# Glossary / Словарь

The terms below distinguish published concepts, analytical abstractions and independent reference-design vocabulary. A label in this glossary does not prove an undocumented implementation.

| Term | Plain-language meaning and scope |
|---|---|
| Palantir | The company and target ecosystem of the investigation, distinct from PALPATINE. |
| PALPATINE | Independent research project, not the vendor's product or implementation. |
| EWTAR | Evidence-Weighted Temporal Architectural Reconstruction: collect, qualify, hypothesize, predict, falsify, revise. |
| Ontology | Published operational modeling concept combining semantic data, logic, actions and security (O-001). Not synonymous with a particular physical database. |
| OSv2 / Funnel | Published object indexing concepts; Object Data Funnel orchestrates batch/streaming pipelines (O-002). |
| Highbury | Reported backend identity under investigation (C-008). The physical engine remains unknown (U-01); not a confirmed implementation identification. |
| AIP / agents | Operational AI interfaces; pro-code agent publication, binding, tool configuration and scoped authentication are documented (O-003). Generic memory/routing internals are unresolved. |
| Apollo Hub/Spoke | Published orchestration relationship involving Plans, execution and reported state (O-004). Exact internal deployment and rollback mechanisms remain unknown. |
| Ontology peering | Published cross-enrollment object/link synchronization and mapping (O-005). Not proof of a local offline merge algorithm. |
| Resource graph | Our analytical organization of identities and ownership. |
| Operational graph | Our analytical organization of objects, relationships and allowed operations. |
| Dependency graph | Our analytical organization of provenance, builds, lineage and releases. |
| Execution graph | Our analytical organization of queries, decisions, action states and effects. |
| Version lattice | Reference abstraction for independently advancing versions; not a claim about a hidden implementation. |
| Observation (O) | Scoped description of a retrieved public document; public contract only. |
| Claim (C) | Hypothesis or unknown recorded with alternatives and falsifiers. |
| Unknown (U) | Question for which available public evidence does not distinguish mechanisms. |
| Reference model (M) | Independent mathematical abstraction, method or design contract. |
| Falsifier | An applicable observation that would contradict a specific hypothesis under its stated scope. |
| Oracle | A trusted comparison function inside a bounded experiment; not access to the target system. |
| Bounded replay | Repeatable finite experiment over explicit domains, not proof of unbounded correctness. |

[Observation register](../evidence/observations.json) · [Claim register](../reconstruction/CLAIMS.json) · [Unknowns](../reconstruction/UNKNOWNS.md)

## Case vocabulary / Словарь сценария

| EN | Русский | Boundary |
|---|---|---|
| stock on hand | текущий остаток | Synthetic fixture F-001, not a real observation |
| expected arrival | ожидаемое поступление | Forecast / estimate, not receipt |
| proposal | предложение | Does not grant authority / не разрешение |
| simulated review | условное согласование | Local example only / только пример |
| mock receipt | условное получение | Not an actual external outcome / не внешнее действие |
| unknown | неизвестное | Not false, zero or absent / не ложь, ноль или отсутствие |
| own design | собственная архитектура | Not vendor internals / не закрытая реализация |

[Current unified case](reader-paths/scenario.md).
