# Historical illustrative example: maintenance (not the current reading route)

[Current scenario](../scenario.md)

A pump starts running hot. Which sensor reported the change? Which pump does it belong to? Who can open a work order? Each question calls for a different view of the same event.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../plates/map-dark.svg">
  <img src="../../plates/map.svg" width="100%" alt="Illustrative workflow from a rising pump temperature to a reviewed maintenance order. Apollo coordinates software delivery separately.">
</picture>

This fictional example separates the operational loop from the software delivery loop. The diagram combines [documented Ontology concepts](../../EVIDENCE_MAP.md#o-001), [agent permissions](../../EVIDENCE_MAP.md#o-003) and [Apollo’s Hub and Spoke model](../../EVIDENCE_MAP.md#o-004). The sequence is our proposed explanation.

| View | What it tells you | Explore |
|---|---|---|
| Resources | Who owns the asset and who can use it | [Four graphs](../../ATLAS.md#02--four-graphs) |
| Operations | How equipment, readings and work orders relate | [Ontology](../../ATLAS.md#04--ontology) |
| Dependencies | How the reading reached the object | [OSv2 and Funnel](../../ATLAS.md#05--osv2-and-funnel) |
| Execution | Who proposed, approved and recorded the action | [Agents](../../ATLAS.md#06--agent-and-decision) · [Authority](../../ATLAS.md#09--authority) |
