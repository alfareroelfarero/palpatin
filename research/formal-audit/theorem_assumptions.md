# Theorem assumptions / Математические предпосылки

All statements concern OWN_DESIGN abstract mathematics. Bounded outputs are MODEL_RESULT, not facts about a deployed vendor. Stage 07 leaves original 17 model sources and original replay intact.

## T07-01 — Characterization of unsupported cyclic support (v1)

Let G=(V,E) be a finite directed graph, with positive unary rules i→j. Let S⊆V be eligible grounded seeds; R_G(A) includes A and its forward-reachable vertices. F_S(X)=S∪{v : some u∈X has (u,v)∈E}. The least fixed point is R_G(S) (iteration from ∅; induct on path length). Consider retraction S'⊆S, fixed graph and fixed eligibility. Let B=R_G(S) be the previous support. Let Z be vertices lying on directed cycles in the induced subgraph G[B]. Warm iteration from B using F_{S'} is descending because F_{S'}(B)⊆B; it converges to the greatest fixed point of F_{S'} contained in B.

**Claim:** that greatest fixed point equals R_G(S'∪Z). Both S' and Z lie inside forward-closed B. R_G(S'∪Z) is fixed: seeds are supplied by S'; every cycle vertex has a predecessor on its cycle; every subsequent vertex has a reached predecessor. Conversely, for any fixed X⊆B and vertex v∈X, either v is a seed or it has a predecessor in X. Follow predecessors backwards until encountering a remaining seed or repeating a vertex; finiteness forces one of these alternatives. In the first case v is reachable from S', in the second from a cycle in B. Thus X⊆R_G(S'∪Z). Equality follows. Hence the unsupported difference is R_G(Z)\R_G(S'); warm and cold agree precisely when all cycle-descendants are grounded by the remaining seeds. For acyclic G, Z is empty, so warm and cold agree.

This conditional proof holds for finite positive unary graphs with unchanged rules and seed-subset retraction. The executable fixture restricts to loop-free graphs of two, three and four vertices, not all rules or arbitrary graphs. No probabilistic truth, conjunction, negation, dynamic rule edits, changing eligibility, latency or real knowledge-store inference asserted. The [lead independent fixed-point enumeration](supplemental/lead_cycle_characterization.py) compares the formula to enumeration of all fixed subsets; [independent tester](supplemental/palp_07_06_independent.py) compares traversal and closure plus reverse-degree elimination. Neither relies on the original iterative warm implementation to establish the same aggregate count. Root source identity counts are provenance cardinalities, not effective sample size.

## T07-02 — Exact finite-horizon transfer under state equivalence (v1)

For equivalent admissible sufficient information states x~y (and same finite remaining horizon and governed resources), require:
- equal available terminal actions and equal conditional expected terminal loss for every such action, including allowable review/abstention;
- equal admissible acquisitions or controlled transitions and immediate costs;
- equal induced conditional law for observation and successor equivalence class under each acquisition, with identical feasibility/protected guards;
- separately preserved provenance, scope, replay and protected predicates.

At horizon 0 the terminal minimum is equal by per-action loss equality. If class values at h-1 agree, equality of action costs and induced conditional laws makes each continuation value at h agree, then equal terminal/continuation feasible choices give equal minimum and optimal choice set. By induction values and an optimal class-based policy transfer under these conditions. Approximate transfer needs separate explicit bounds; mere equal action recommendation or embedding similarity is not sufficient. The [fair-bit counterexample](supplemental/lead_context_counterexample.py) has same current optimum action set, perfect observation cost 1, but wrong-terminal loss 1 versus 10. Stop risks 1/2 versus 5; acquisition risk 1 in both. The optimal choice differs. This clarifies, not invalidates, the inherited conditional theorem when 'costs' includes terminal losses.

## Seven invariant families — scope

| Family | Necessary premise of the checked representative | Does not establish |
|---|---|---|
| L1 | Defined logical owner and explicit write boundary | Dynamic actual ownership registry or complete noninterference |
| L2 | Complete predecessor/version metadata and finite specified history predicate | Freshness or exact historical snapshot from no-future bound |
| L3 | Admissible seeds and typed provenance; explicit distinction observed/fictional outcomes | Truth, arbitrary logic, independent root statistics |
| L4 | Modeled atomic guard and defined observation scope | Real enforcement or all paired-trace properties |
| L5 | Authoritative ledger, enforceable finite exposure bound, atomic transitions, definitive settlement | Physical billing or external cost guarantee |
| L6 | Logical commit/reconciliation and explicitly trusted boundaries | Exactly-once external effects, physical distributed atomicity or remote progress |
| L7 | Declared independent gate and protected evaluator assumptions | Human reviewer independence, empirical calibration or complete family independence |

Conditional safety induction requires all admissible initial states and each reachable modeled transition (including faults, recovery and migration) preserve the declared invariants. Edge labels may matter even if states agree. Liveness requires progress and observation assumptions; noninterference is relational across traces and requires a separately specified observable boundary. Seven single-family ablations test representatives, not minimality or mathematical completeness. Existing abstraction boundaries are normative only in the independent design.

## T07-03 — Scope observations and identifiability

A finite no-future bound read<=cutoff is weaker than equality with the latest eligible historical state. A causally closed cut may omit a needed version; closure is not freshness. Distinct fictional histories can present the same no-receipt observation, so definitive outcome cannot be deduced without a distinguishing witness. The same epistemic discipline should be used in Stage 08: mechanism correctness against code and warrant under visible evidence must be separately evaluated. An unknowable hidden mechanism should not be scored as an unjustified omission; a lucky guess is not justified by the evidence.
