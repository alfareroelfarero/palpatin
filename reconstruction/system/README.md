# System decomposition / Системная декомпозиция

Public Research Edition 1.6. Baseline 1.5, 2971c0444929fdd96028a2a341fa81e3a8462f69. Existing source snapshot 27 December 2026; new selected document rechecks dated 29 December 2026, separate from the historical hypothesis cutoff 23 August 2026. No historical deployment is established by later reads.

**28 logical capability cards based on public descriptions, 13 explicit opaque boundaries (12 inherited questions and one additional audit-coverage gap), 36 typed interface entries, six capability groups.** These are descriptions of documented public capabilities, not 28 private services or 36 verified runtime calls.

- [Component catalog](component_catalog.md) — each card includes inputs/outputs, state, failures, lifecycle, evidence, alternatives, falsifier and unknowns.
- [System map (JSON)](system_map.json) and [interface matrix (JSON)](interface_matrix.json) · [readable matrix](interface_matrix.md) — precise provenance links and review states; associations to claims are context only.
- [L0 context](architecture_views/L0_context.md), [L1 capability groups](architecture_views/L1_capabilities.md), [L2 data](architecture_views/L2_data.md), [L2 operation](architecture_views/L2_operation.md), [L2 delivery](architecture_views/L2_delivery.md), [L2 sharing](architecture_views/L2_sharing.md).
- [Reference design boundary](reference_design_boundary.md) separates the seven obligation families and four conceptual graphs from documented vendor descriptions.
- [Three independent source cross-checks](crosschecks.md).

## How to read

D = documented contract description (including proposed observations); R = bounded reconstruction; I = illustrative sequence, no deployment; U = opaque or unknown. Every cited O/S pair resolves to an existing provenance edge. A descriptive fact about a public document is not a confirmed hidden-mechanism claim. No claim has been promoted. All deployment validity intervals and actual internal ownership remain unknown. Group containment is conceptual only. Arrows label relations, not verified network calls. The fictional office supply inventory and software maintenance examples perform no external effects.

Source readers should distinguish live/replacement indexing behavior from a proven atomic switch, resource queues from globally enforced budgets, and source-data from action-data peering. No global transaction guarantee is assumed. The security audit completeness evidence gap is not a claim that audit does not exist. Source leads for Stage 06 remain separate from canonical evidence until reviewed.

Reproduce from repository root:

```sh
python reconstruction/system/build_system.py
python reconstruction/system/validate_system.py
python reconstruction/system/test_system_guards.py
```


## Example: an office supply count (illustrative, not a reconstruction of actual deployment)

Historical illustration only; [the current unified fictional scenario](../../docs/reader-paths/scenario.md) is the reader route.

An office worker records the count of paper packs (fictional item P-001, 12 packs). A configured report presents the count. An assistant can suggest a request, but the suggestion is not evidence that a request was accepted. An authorized person may review a simulated update. A mock outcome is only a mock: if the result is missing, the outcome remains UNKNOWN. The diagram does not identify a real call graph. Separately, a software maintainer may propose a form revision; a release plan and a reported deployment state never establish that the stock count changed. The operation and delivery loops have separate version scopes, with no global transaction assumption.
