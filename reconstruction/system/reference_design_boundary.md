# Reference design boundary

The public product descriptions, historical working hypotheses, and original PALPATINE reference design are three different objects. No one-to-one mapping between documented vendor capabilities and our independent normative owners is asserted. The C4-equivalent views are capability maps, not network, deployment, or service diagrams. This stage does not alter the evidence graph or promote any claim.

| Independent obligation family | Purpose in our design | Existing normative/model anchor |
|---|---|---|
| L1 Identity/ownership | One logical authority per durable object in a declared epoch | [Foundations](../../research/FOUNDATIONS.md), [owner matrix](../../architecture/core/canonical-state-ownership.md) |
| L2 Time/causality | Distinguish causal cut from valid/system time | [Temporal consistency](../../architecture/data/temporal-consistency.md) |
| L3 Epistemic integrity | Distinguish evidence, simulation and admission | [Epistemic kernel](../../architecture/core/temporal-epistemic-kernel.md) |
| L4 Authority/flow | Scope-constrained authorized operations | [Trust boundaries](../../architecture/core/trust-boundaries.md) |
| L5 Resources | Defined budget invariant of the independent reference design; not vendor queue accounting | [Resource budget ledger](../../architecture/control/resource-budget-ledger.md) |
| L6 Transition/effect integrity | Separate intended, observed and unknown outcomes | [Functions and Actions](../../architecture/execution/functions-actions.md) |
| L7 Evolution/assurance | Protected invariants and independent evaluation of proposed changes | [Verification matrix](../../architecture/assurance/verification-matrix.md) |

These normative obligations are OWN_DESIGN. Finite tests are MODEL_RESULT only. No actual proprietary runtime, deployment or performance validation.
Four graphs (resource, operational, dependency/lineage, decision/execution) are analytic views in [C-002](../CLAIMS.json), and their use in our independent system is OWN_DESIGN; not four verified Palantir databases. C-018's version lattice is an abstraction, not a shared global clock. Verify resource version, object-schema/index generation, source transaction, configuration, session and release versions within their own domains. No inferred total order.

The 98 obligation anchors and 17 models remain intact. No model or obligation is new evidence of the vendor.
