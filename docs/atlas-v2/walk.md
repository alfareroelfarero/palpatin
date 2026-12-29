# Follow a decision

[Overview](../../README.md) · [Русский](walk.ru.md)

Follow a proposal, choose how the system responds and inspect what the agent may remember. The map describes our design. The trace labels below refer to the local demo only.

[Intent](#intent) · [Data](#data) · [Ontology](#ontology) · [Context](#context) · [Plan](#plan) · [Approval](#approval) · [Execution](#execution) · [Receipt](#receipt) · [Evaluation](#evaluation) · [Memory](#memory)

## Intent

Who may ask this question, and for what purpose?

[Design notes](../../architecture/core/trust-boundaries.md) · [T01–T02](../agent-lifecycle/agent_lifecycle.md)

[Continue to Data](#data)

## Data

Which version was available at the decision cutoff?

[Design notes](../../architecture/data/temporal-consistency.md) · [T03–T05](../agent-lifecycle/agent_lifecycle.md)

[Continue to Ontology](#ontology)

## Ontology

Do two records refer to the same object? Keep identity separate from the current view.

[Design notes](../../architecture/semantic/ontology-engine.md) · [T06–T07](../agent-lifecycle/agent_lifecycle.md)

[Continue to Context](#context)

## Context

Which objects can the agent read under the current policy?

[Design notes](../../architecture/intelligence/agent-runtime.md) · [T08–T09](../agent-lifecycle/agent_lifecycle.md)

[Continue to Plan](#plan)

## Plan

What alternatives are admissible, and would another observation change the choice?

[Design notes](../../architecture/intelligence/active-intelligence-planner.md) · [T10–T13](../agent-lifecycle/agent_lifecycle.md)

[Continue to Approval](#approval)

## Approval

Who authorized this exact proposal? An expired approval blocks dispatch.

[Design notes](../../architecture/core/trust-boundaries.md) · [T14](../agent-lifecycle/agent_lifecycle.md)

[Reject](#denied) · [Approve](#execution)

## Execution

Has the request been committed for dispatch? A recorded intent alone cannot confirm an effect.

[Design notes](../../architecture/execution/state-machines.md) · [T15](../agent-lifecycle/agent_lifecycle.md)

[Continue to Receipt](#receipt)

## Receipt

Does the receipt match the request? A missing receipt calls for a status lookup. An unresolved outcome stays unknown.

[Design notes](../../docs/visual-atlas/agent.md#a05) · [T16](../agent-lifecycle/agent_lifecycle.md)

[Receipt matches](#evaluation) · [Reply lost](#lookup) · [Interrupted after dispatch](#unknown_receipt)

## Evaluation

How does the observed outcome compare with the prediction? Keep synthetic outcomes separate.

[Design notes](../../architecture/assurance/feedback-loops.md) · [T17](../agent-lifecycle/agent_lifecycle.md)

[Continue to Memory](#memory)

## Memory

What may be retained for a future decision? The demo retains only a local conclusion in memory.

[Design notes](../../architecture/data/execution-procedural-memory.md) · [T18](../agent-lifecycle/agent_lifecycle.md)

[See the effect of withdrawing evidence](gallery.md#epistemic)

## DENIED

R06. Zero calls, zero effects, no conclusion. [Return to approval](#approval).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault deny_review
```

## LOOKUP

R13. One call, one status lookup, one effect. The matching receipt permits [evaluation](#evaluation).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault lost_receipt
```

## UNKNOWN_RECEIPT

R11. The mock ledger records one effect but the caller has no receipt. The run stops before evaluation. [Compare with a lookup](#lookup).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault abort_after_commit
```
