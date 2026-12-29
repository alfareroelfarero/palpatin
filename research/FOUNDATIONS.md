# Palpatine — mathematical justification

**Role: research evidence and proposed refinements; non-normative.** This document collects the mathematical rationale for the architecture in one place. The registered semantic owners and contracts remain authoritative. The seven law families are proposed organizing principles, not a proven minimal or complete axiomatization.

The derivations below are conditional on their stated models. Executable bounded checks provide falsification and reference comparisons, not proof of arbitrary production implementations. For exact outputs see [Replay](unified-core-replay-016.json) and [Research results](../docs/RESEARCH_RESULTS.md). The historical consolidation revision is not independently retrievable from the public repository. Current model sources, original result payloads and the public replay are the reproducible anchors. No empirical claim is upgraded by this editorial consolidation.

## 1. Seven invariant families

### 1. Method: synthesis rather than deletion
Extract obligations as predicates with a typed domain, owner, enforcing transition, observation boundary, assumptions, source and falsifier. Distinguish axioms (chosen safety policy), definitions, derived theorems, empirical claims, liveness assumptions and external requirements. Two similarly worded obligations are equivalent only if both implications hold under the same typed domain, authority, failure and time model. A law can be removed only when derived from remaining laws or explicitly rejected with a documented scope change. No owner, failure mode or test disappears merely because a law has been grouped.

### 2. Candidate seven law families
Not a proven minimal independent axiom set. Each family is a bundle until decomposed into atomic obligations. X is logical product state; transition relations may be nondeterministic. Retain all existing owner-specific contracts.

| ID | Law family | Predicate / semantics | Existing source and owner | Candidate falsifier |
|---|---|---|---|---|
| L1 | Identity and ownership | For each durable object d, exactly one authoritative owner at a given schema epoch. Mutation is admitted only by its owner protocol; derived views carry a source fence and cannot mutate the source. | core/canonical-state-ownership.md; data/state-consistency.md lines 23-35; OWN-01 | Two distinct accepted write paths for same d, or mutable projection as source. |
| L2 | Causal and temporal coherence | Accepted causal cut C is downward closed: e in C and p precedes e implies p in C. Historical as-known-at also requires system-time bound; valid time is separate. Coherent projection must declare checkpoint and dependency coverage. | data/temporal-consistency.md lines 36-73; execution/event-catalog.md; TMP-01, PROJ-01 | Read includes dependent B but omits predecessor A; late correction leaks into earlier snapshot. |
| L3 | Epistemic integrity | Type-preserving evidence lineage; admissible promotion requires an explicit resolver and provenance. Simulated result cannot be observed evidence of an actual effect. Missing coverage remains typed, not false. Hash proves artifact identity, not truth. | core/temporal-epistemic-kernel.md; data/formal-mathematical-foundations.md; assurance/memory-learning-security.md lines 67-80; EPI-01, EPI-02 | Prediction promoted to occurred fact, or revoked evidence silently reused. |
| L4 | Authority and information flow | Every consequential transition is authorized at last enforceable boundary, under exact scope, purpose, policy/revocation revision, target versions and obligations. Delegated scope cannot expand; flows including outputs must satisfy policy. | control/iam-zero-trust.md lines 37-57; core/formal-system-model.md sections 4-5; execution/state-machines.md lines 26-44 | Valid old approval bypasses revocation; restricted data leaks through an otherwise authorized tool. |
| L5 | Resource conservation | For each additive hard budget, spent + active reservations <= capacity; each logical reservation is counted once; release/reconciliation cannot mint capacity. Nonadditive limits have separate composition rules; unknown remote billing remains reserved or bounded. | control/resource-budget-ledger.md lines 23-29; core/formal-system-model.md sections 9-10; BUD-01 | Parallel tasks spend same remaining unit; retry produces duplicate charge. |
| L6 | Effect and transition integrity | Owner commit + durable dedup/outbox under declared isolation; distinguish intent, dispatch, external effect and receipt. Unknown effect is not failure; no blind non-idempotent retry. Replay consumes recorded observations, never replays live effects. | execution/functions-actions.md lines 40-110; execution/state-machines.md lines 36-56; data/state-consistency.md lines 35-44; EVT-01 | Crash after external effect before receipt causes duplicate. |
| L7 | Evolution and assurance | A version change is a governed transition preserving protected obligations or an explicit approved migration. Candidate may not self-certify or expand evaluator authority; profile refinement, restore and compatibility require evidence. | core/formal-system-model.md sections 13,15,16; assurance/memory-learning-security.md section Promotion; control/deployment-lifecycle.md; assurance/verification-matrix.md | Candidate rewrites evaluator, or restore/profile migration bypasses protected invariant. |

### 3. Shared algebra of obligations
Let D be a typed command with version, owner, dependencies, fence, authority, purpose, budget, schema and payload identity. T_i is the owner relation. Let Q be admitted queries; Q is not necessarily a mutation of business state (audit remains a separate transition).
An admitted T_i must preserve every relevant predicate L_k and cross-owner J_j, not just local state. Rejected business mutations are stuttering on protected state; audit append allowed if governed. For each transition record a mask of relevant obligations and explicit reason for exclusions. Do not equate authority with truth, temporal causality with causal inference, or version with identity.

The state-machine safety theorem (conditional): if I(X0) and for every reachable transition (including environment, fault, recovery and migration) I(X) implies I(X'), then every finite reachable prefix satisfies I. Proof: base at X0; induction on prefix length. This proves no implementation until T and predicates are actually specified and preservation discharged. Liveness needs additional fairness/availability assumptions. Hyperproperties such as noninterference compare multiple traces, not just individual states; extend verification accordingly.

For owner-local proof, each component declares assumptions A_i on its environment and guarantees G_i. Composition requires other components plus allowed external environment to establish A_i (and preserve all cross-owner obligations). Cyclic assumptions need a sound inductive rule; a circular assertion is not evidence. Physical profile refinement alpha must preserve required observable traces, not only final business state.

### 4. Why these concerns cannot simply be merged away
Witness sketches show logical separability of individual properties, not formal independence of the seven families:
- Unique writer does not entail historical truth: a single owner can accept a future correction into a past view.
- Causally closed history does not entail epistemic truth: a correctly ordered false claim remains false or unsupported.
- Valid evidence does not confer authority to disclose or act.
- Authorization does not conserve shared budget: two authorized tasks can both reserve the last unit absent atomic admission.
- Budget conservation does not provide external effect deduplication.
- All normal-operation invariants may hold while migration changes a schema meaning or evaluator illegally.
- Safety cannot establish progress: a system that denies everything can preserve many invariants while being useless.

### 5. Executable micro-models
See unified-core-composition-model.mjs. Three finite models test causal cut closure, historical cutoff and scenario/real evidence separation; negative controls disable one guard. Alongside RFC 001 models, these are counterexample generators, not proofs of L1-L7 nor integration tests. They omit real databases, authorization services, time skew, external endpoints and liveness. Next model: combine owner CAS/outbox, projection checkpoints, authority fences, shared reservations and external effect lifecycle in one bounded product, with explicit environmental assumptions.

## 2. Composition and preservation

### 1. Synthesis: separate the meaning of an operation from its physical execution
Three common interfaces are candidates, not new state owners:
- Observe(q, C, authority): returns a typed result with causal cut, time bound, provenance, coverage and policy scope. A read may return degraded/denied/unknown; it must not silently imply freshness. Audit is a governed separate effect.
- Propose(op, versions, C, scope, reservation, provenance): constructs an immutable intent. Neither a proposal nor a model output can confer authority or change target business state.
- Commit/dispatch(intent, fresh guards): owner-local atomic commit with dedup and outbox, or controlled external dispatch with a durable intent and explicit receipt/reconciliation protocol. Not a universal distributed transaction.
The three interfaces are semantic families. Their typed variants remain distinct. Knowledge resolution, memory write, scenario merge, workflow execution, model invocation and schema promotion have different predicates and lifecycles; grouping never erases them. External environmental events enter as typed observations/receipts, not trusted commands.

### 2. Composite guard and preservation obligations
For a proposed operation u, bind D(u) = (owner, identity, schema, target version, causal dependencies, purpose, authority/policy revision, reservation, payload identity, approval, provenance). The admitted physical transition must refine its typed logical relation. Relevant checks include identity, provenance, causal coherence, policy freshness, version match, resources and effects. Each check has a defined enforcement boundary; not all can be made globally atomic. Admission may be denied, suspended, re-proposed or explicitly degraded.

Let I(X) be conjunction of state invariants; let J(X,u,X') be transition invariants; let H be trace properties such as noninterference or replay equivalence. If I(X0) holds and all modeled steps preserve I and satisfy J, every finite modeled prefix satisfies I and all adjacent steps satisfy J (induction on prefix length). H requires separate relational/trace reasoning; liveness requires progress assumptions. Do not treat all properties as a Boolean guard or assume a general proof from finite execution.

#### Cross-layer consequences
1. A causal and authorized read can still be stale for mutation: target/version, policy and schema are revalidated at the consequential boundary.
2. Revocation after controlled dispatch is not equivalent to cancellation of a remote effect. Receipt and reconciliation remain possible after revocation under separately authorized observation/recovery capability.
3. Reserving capacity before intent is necessary in this profile, but capacity accounting and effect identity are different invariants. Cancellation before dispatch releases the reservation; unresolved dispatch consumes its modeled unit.
4. A schema upgrade is itself governed, and invalidates outstanding intents compiled against a previous schema in this profile; a production compatibility rule could permit explicit revalidation instead.
5. Hypothetical and actual worlds share types but not authority or observation promotion. Scenario evidence is not an authoritative external receipt.
6. Derived projections can advance independently, but a decision cannot silently consume a cut missing its causal predecessor.
7. Atomically recording state and outbox creates a durable basis for replay; it does not by itself guarantee delivery, availability or physical exactly-once effect.

### 3. Executed finite-state experiment
Run `node research/unified-core-joint-model.mjs`. BFS explores all reachable baseline states, checking state and edge properties; history queries include stuttering transitions. Mutation searches stop at first counterexample. Results generated during the research session with the same JavaScript function saved in the model; not a CI run.

| Variant | Discovered states at stop | Evaluated edges | Outcome |
|---|---:|---:|---|
| Baseline | 3408 | 14168 | No violation |
| outbox | 1 | 1 | Owner commit/outbox diverged |
| causal | 56 | 110 | Read missing predecessor |
| history | 17 | 24 | Future evidence leaked |
| budget | 157 | 482 | Shared budget exceeded |
| auth | 352 | 1152 | Revoked authority at dispatch |
| target | 305 | 988 | Stale target version |
| epoch | 515 | 1649 | Stale schema epoch |
| retry | 562 | 1770 | Blind retry after unresolved dispatch |
| simulation | 15 | 22 | Hypothetical effect promoted |
| migration | 4 | 4 | Promotion without review |

All ten single-guard negative controls detected. Retry negative control is caught at forbidden second dispatch, before a second effect; the earlier bounded-model demonstrates a duplicate effect in its simpler abstraction. Numbers are graph enumeration counts, not coverage percentages or probabilities.

### 4. Example cross-owner counterexamples
- Read A1+B, owner commits A2, reserve/commit intent against A1, attempt dispatch: target check prevents stale mutation (no unconditional freshness guarantee for the earlier read).
- Reserve from valid read, revoke authority, commit intent, attempt dispatch: deny at controlled boundary even though earlier reservation was valid. Intent recording here is not target mutation; its own authorization requirements remain separately modeled in production.
- Independent review approves schema change, reserve under epoch 0, promote epoch 1, attempt old dispatch: require re-proposal/revalidation.
- Dispatch, timeout, lose confirmation: unknown effect remains unresolved; environment can still apply it. No blind resend.
- Commit dependent B, projection B arrives before A: no accepted decision cut with missing A.

### 5. Boundaries and actual gaps
Two task slots, one unit of abstract dispatch budget, two evidence versions, one revocation and one schema migration. Read fence captures a scalar target and one dependency; not a general vector clock or multi-owner snapshot algorithm. Owner/outbox atomicity is modeled as a single step; real transactional implementation not verified. Controlled dispatch is atomic in the abstraction; actual policy cache, leases, TOCTOU, network delays and remote endpoint enforcement not verified. Endpoint confirmation and definitive no-effect closure are trusted assumptions; a general external system cannot guarantee these. No-effect closure is not a timeout. No monetary reconciliation, reusable slots, dynamic scopes, privacy hyperproperties, concurrency of multiple writes to same owner, actual deletion, cryptographic proof, independent reviewer integrity, or progress/fairness model. Independent review is a Boolean abstraction, not independent human attestation. The model tests subsets of all seven families, not their complete semantics or independence. Historical reads test returned abstract version, not a physical query. No semantic audit of all 188 documents yet.

## 3. Law independence and transition algebra

### 1. Minimality criterion
For a fixed domain D of transition systems and precisely defined trace properties P1,...,Pn, Pi is independent of the other properties relative to D if there exists a system M_i in D such that M_i satisfies every P_j for j != i but does not satisfy Pi. This is a semantic non-implication witness, not a count of prose laws. D, initial states, environment and observation semantics must be fixed; replacing the domain or hiding a trace invalidates the comparison. A complete family L_i is a conjunction of atomic obligations, not an atomic predicate. Independence of selected representatives does not establish independence or completeness of full families. Combining conjunctions into one named law does not reduce semantic complexity.

### 2. Full-graph ablation experiment
Run `node research/unified-core-independence-model.mjs`. The historical revision is not independently retrievable from the public repository; see the [public reproduction notes](REPRODUCTION.md).
For each variant, all reachable states and edges are explored; monitor every representative even after violations. Every negative variant disables only one family of guards (L2 disables two checks). The fixed domain is the bounded model described in the script. Monitor checks independently inspect the transition labels or successor state. The model was executed in the research tool, not in GitHub CI.

| Variant | States | Edges | Violating monitored families | Violating edges for that family |
|---|---:|---:|---|---:|
| Baseline | 3408 | 14168 | none | 0 |
| L1 | 3408 | 14956 | L1 | 788 |
| L2 | 6008 | 25384 | L2 | 4476 |
| L3 | 4784 | 20832 | L3 | 6336 |
| L4 | 3408 | 14240 | L4 | 72 |
| L5 | 14800 | 75664 | L5 | 54152 |
| L6 | 6360 | 26744 | L6 | 3016 |
| L7 | 5280 | 23720 | L7 | 7680 |
Total 47,456 states counted across separate variants and 215,708 edges; overlapping states across variants count repeatedly. Violating edges are not independent incidents, probabilities or real security vulnerabilities.

Witnesses: L1 B writes A's evidence through wrong owner protocol; L2 historical query at cutoff 1 returns version 2; L3 hypothetical simulation promoted without actual confirmation; L4 reserve, revoke, intent, dispatch; L5 two tasks reserve one unit; L6 dispatch, timeout, blind resend; L7 promotion without review. Full traces are emitted by the script. Other monitored properties hold throughout each mutated finite graph, giving non-implication witnesses relative to this model class. L1 does not verify a dynamic ownership registry. L4 does not verify information-flow noninterference. L7 assumes a trusted independent review bit. L5 is a logical admission unit, not monetary settlement. L6 is capped at two attempts. No full-family independence, liveness, real storage, real endpoint or complete semantic corpus coverage has been established.

Decision: retain seven law families provisionally; do not remove or add canonical axioms based on this evidence. Next extract atomic obligations with source references and test cross-family implications. Some sub-obligations can be derived under assumptions (e.g. transitivity of delegated scope under a transitive partial order) without removing their enforcement requirements. No need for seven separate runtime engines.

### 3. Transition algebra: semantic footprints, not global locks
Represent a typed operation t as a partial transition with declared semantic read set R_t (including guard inputs), write set W_t, and observable effects E_t. Footprints include range/predicate dependencies, version and policy fences, budgets, audit/effect identity where relevant, not just row IDs. Physical keys alone are insufficient.

Sufficient commutation condition for deterministic internal operations t and u:
W_t intersect (R_u union W_u) = empty and W_u intersect (R_t union W_t) = empty;
both are enabled in initial state; declared read sets are complete, writes confined to their sets, no hidden shared guard/state, and their external observations either absent or equivalent under the declared partial-order observation semantics.
Then t does not change inputs/guards of u, and conversely. Each remains enabled after the other, writes disjoint sets and obtains the same local update in either order. Therefore t(u(X)) = u(t(X)) on canonical state. Equality of full histories does not follow if an observer distinguishes independent event order; require trace equivalence up to swapping independent events. If each preserves a global invariant individually for all admissible states, their serial composition preserves it by induction. This is a sufficient condition, not necessary: some overlapping operations commute algebraically. It gives a principled route to parallelism without a global lock.

For operations with overlapping footprints or shared invariant dependencies: use a suitable owner transaction, serializable predicate/range validation, shared atomic coordinator/reservation, or explicitly weaker saga semantics with intermediate states. Do not claim serializability for a distributed non-atomic check followed by commit. Outbox and receipts handle effects, not magically global transactions.

### 4. Executed cross-owner write skew example
Run `node research/unified-core-readset-model.mjs`. The historical revision is not independently retrievable from the public repository; see the [public reproduction notes](REPRODUCTION.md).
Two owners A and B each manage an active unit; global invariant A OR B. Each may deactivate its unit only if the other remains active. Both propose using initial (true,true). Owner-local compare-and-set (CAS) validates only its own version. Both changes commit; final (false,false). Thus single ownership plus local version validation does not imply preservation of a cross-owner invariant. Full read-set validation with atomic check-and-commit makes the second proposal stale.

| Protocol | Schedules | Violations | Stale proposals |
|---|---:|---:|---:|
| Owner-only CAS | 6 | 2 | 0 |
| Complete read-set CAS | 6 | 0 | 2 |

Exhaustive only for three admissible initial Boolean states, two orders, proposals captured once. This validates the example, not general concurrency correctness. Complete read-set validation assumes the versions accurately represent all dependencies and atomically constrain the commit. A distributed deployment requires a real mechanism and measured tradeoffs; predicate phantoms, liveness, fairness, retries and external effects are not covered.

### 5. Architectural consequences and mapping
- L1 owner registry plus L6 atomic owner commit alone is insufficient for J_cross; add dependency-closed transition footprint declarations to existing Contract Standard rather than new canonical ownership.
- L2 causal coherence is not freshness and not serializability. WorldReadFence must distinguish observation cut from mutation validation dependencies.
- L4 policy/revocation revision, L5 shared reservations, L7 schema epoch and L3 evidence admissibility are semantic reads/constraints for affected transitions.
- Preserve independent audit, external effect boundary and no blind retry. Never place all authority into one runtime for convenience.
- Map candidate checks to existing formal-system-model, canonical-state-ownership, data/state-consistency, data/temporal-consistency, execution/functions-actions, specs/contract-standard and assurance/verification-matrix; no new canonical IDs yet.

## 4. Typed information geometry

### 1. Unified logical graph, not universal physical graph store
Represent a declared world fence by a typed attributed multigraph G_F=(V,E,tau,omega,nu,lambda). Vertices refer to existing versioned canonical objects and event IDs; tau is a type, omega a registered owner (or DERIVED marker), nu version/time/branch metadata, lambda classification/purpose labels. Edges themselves can be versioned, owned and classified. The graph is a semantic view over owner states, not a second ontology, write authority, or mandatory graph database. Preserve existing record families and distinct IDs. An edge has a typed domain/range, semantic owner, validity, provenance and authorized observation contract. Redaction/tombstone is explicit; never infer a missing hidden node is nonexistent.

| Edge family | Meaning | Permitted operation / prohibited inference |
|---|---|---|
| CAUSAL_PARENT | committed happens-before dependency | DAG/cut closure; does not establish real-world causal effect |
| DERIVED_FROM / REQUIRED | provenance and mandatory dependency | dependency re-evaluation; not itself truth or statistical independence |
| SUPPORT / REFUTE | typed epistemic justification | explicit rule, source roots and uncertainty; not transitive generic reachability |
| SEMANTIC_RELATION | ontology object relationship | ontology-specific traversal; may contain cycles; not permission or causal ordering |
| AUTH_SCOPE / DELEGATION | permission/delegation relation | evaluate policy and attenuation; graph reachability is never authorization by itself |
| SUPERSEDES / VERSION | typed history/correction | version-resolving queries under declared time semantics; no erasure of old meaning |
| EFFECT / RECEIPT / OUTCOME | action and observed result linkage | reconciliation and evaluation; action linkage is not causal attribution |
| BRANCH / SCENARIO | base and hypothetical overlay | branch-local evaluation; no actual evidence promotion |
| EVAL / PROMOTION | evaluation and approved version dependency | independent gate; no self-certification or candidate evaluator mutation |

A cycle can be valid in semantic relations; causal event graph must be acyclic; provenance/support rules need an explicit cycle/fixed-point policy. Never take unrestricted transitive closure across all edge types. Embedding distances are optional derived heuristic views, not geometry of truth, permission or causality. No universal metric is assumed.

### 2. Causal cuts: exact algorithm and conditional theorem
For a finite event DAG (V,prec), a consistent cut is a down-set: for all v in C and p prec v, p in C. Let A be the available, eligible, retained event IDs for a *declared internal strict-cut profile*; all required predecessor metadata is known. A can incorporate owner high-water marks and a system-time ceiling. It is not simply a set of visible user payloads. Complete historical reconstruction may need older superseded versions and tombstones; valid-world time is a separate predicate on version selection, not a filter removing arbitrary causal predecessors.

Define C*(A) = union of all down-sets C subseteq A. Union of down-sets is a down-set: any member and all its predecessors occur in at least one of the sets. C*(A) is therefore the unique greatest eligible cut by inclusion. Intersection of cuts is a cut as well. If A subseteq B, C*(A) subseteq C*(B); and C*(C*(A))=C*(A). These statements do not imply maximum cardinality of a business answer, freshness, transaction serializability, or completeness of a domain query.

Algorithm: process vertices in topological order; include v iff v in A and every immediate causal predecessor is included. Induction: every accepted vertex has accepted predecessors and hence the output is a down-set. For any feasible cut D, if v in D, then each predecessor belongs to D; by induction all have been included, so v is included. Thus D subseteq output; output=C*(A). With adjacency lists/topological order this is O(|V|+|E_c|) time and O(|V|+|E_c|) representation space, not the intentionally small reference script's repeated-scan complexity. Unknown/missing predecessors are represented as unresolved dependencies, not silently omitted. Invalid cyclic causal metadata is rejected/quarantined.

If a requested fence or read-your-writes lower bound is not contained in C*, do not return C* as success with a stronger guarantee: wait, use a canonical fallback, or return typed inconsistent/degraded/denied. A lower eligible cut may be useful only when request permits weaker freshness. Multiple independent owners can have incomparable event cuts; no total wall-clock ordering inferred. Policy may authorize a projected answer without disclosure of confidential predecessors; validate complete causal metadata inside the trusted boundary, then apply output/metadata policy. Strict visible-payload closure is not a universal authorization rule. Existence/timing/lineage can leak information; noninterference is separately verified.

### 3. Typed invalidation and re-evaluation
A corrected/revoked source is a new versioned event, not retroactive deletion of history. Define D as the relevant mandatory/alternative support dependency graph. Let changed set S include changed source IDs and changed rule/policy/schema dependencies when modeled. Impact A(S) is the descendants reachable through *declared invalidation edges*, including S. It is a conservative re-evaluation frontier, not a set of automatically false or unauthorized claims.

For the positive acyclic fragment used in the test, node i is valid iff:
available_i AND (AND validity of mandatory parents) AND (no alternative group OR at least one alternative parent valid).
Here 'valid' means eligible under this toy Boolean support rule, not truth. The empty mandatory conjunction is true; absent alternative group imposes no condition. Production requires typed logical support TRUE/FALSE/BOTH/NEITHER, explicit inference model, provenance roots, probabilistic dependence, policy and uncertainty. Multiple alternative groups/negative inference/cyclic rules need separate semantics. A revoked source can remove support without making a claim false; another independent basis may remain, and different source IDs do not prove statistical independence.

For a fixed DAG and pure deterministic local rules whose complete inputs are declared, updating only A(S) in topological order is equivalent to full recomputation: outside A(S), neither the local inputs nor any transitive dependency changed, so old results remain correct (induction). Inside A(S), all changed predecessors precede their children and have been recomputed; unchanged predecessors already equal full results. Evaluating the same rule gives the full value. This proves correctness under complete dependency capture and no hidden reads. Affected subgraph traversal and re-evaluation can cost O(|V_A|+|E_incident_A|) given reverse/forward adjacency, relevant incoming edges and existing topological ranks with suitable traversal/scheduling; sorting may add overhead. Worst case whole graph. Cache, indexes, memory, evaluations, action eligibility and context share this *protocol*, not necessarily identical rule semantics.

Retraction from current serving state and historical read are separate. After policy revoke, deny affected disclosure immediately at the enforceable boundary or mark derived artifacts unavailable until validated; asynchronous recomputation must not serve stale prohibited data. A historical decision remains a historical record if retention allows, with retraction/coverage disclosure; do not mutate history to claim it was never made. Incomplete replay yields existing typed replay modes. Any consequential action compiled from invalidated dependencies needs appropriate fresh guard/review per existing Action contract. Already dispatched remote effects cannot be undone by graph invalidation.

### 4. Executed finite reference comparisons
Run `node research/unified-core-geometry-model.mjs`. Executed during research, not CI.

| Experiment | Domain | Comparisons | Mismatches |
|---|---|---:|---:|
| Greatest cut vs exhaustive down-set enumeration | 64 four-node forward DAGs x 16 eligibility masks | 1024 | 0 |
| Incremental dependency update vs full recomputation | 4096 four-node typed forward graphs x 16 availability masks x two directions | 131072 | 0 |

All forward edge assignments for a fixed four-node topological order are enumerated (not all labeled DAGs with arbitrary vertex order). Cut oracle independently enumerates subsets and unions feasible cuts. Update oracle is full topological recomputation with the same local rule evaluator; this validates update scheduling/impact closure, not correctness of business rules. Revoke/restoration pairs are all-present -> mask -> all-present, not all possible arbitrary successive changes. No actual storage, query engine, timing benchmarks, deletion, negative inference, complex rules or privacy hyperproperties tested.

Negative controls (counts are finite test cases, not real-world frequencies):
- Returning raw available set instead of closed cut fails 516 of 1024 cases. Witness: A->B, available only B, correct eligible cut empty.
- Blanket invalidating every affected node fails 2362 of 65536 retraction cases: surviving alternative support can maintain eligibility. Witness: two alternative parents A,B of C; revoke B, keep A, C remains eligible.
- Treating semantic links as invalidation dependencies and blanket-invalidating yields 12403 additional failures among retraction cases where typed blanket invalidation otherwise matched the oracle. Witness: A semantically linked to B, revoke A, B does not depend on A under its rule. A business-specific semantic relationship may deliberately be a dependency only when declared as such.
- Restoring availability in the toy model is not restoring revoked permission or deleted payload automatically. Production restoration must be separately authorized and sourced.

### 5. Relation to the seven laws / existing owners
L1: versioned references and graph view remain non-owning (canonical-state-ownership, ontology-world-model).
L2: causal down-sets and system-time fences (temporal-consistency, materialization-query-plane).
L3: typed support/refute and provenance with dependence (temporal-epistemic-kernel, formal-mathematical-foundations, specs/domain/provenance).
L4: graph disclosure and authorization separate, not graph reachability (iam-zero-trust, security-policy).
L5: budget reservation is an explicit transition dependency, never extra resource created by graph traversal (resource-budget-ledger).
L6: operation footprints derive from declared complete dependencies; external effect linkage remains typed (functions-actions, state-consistency).
L7: schema/inference/policy/evaluator changes invalidate appropriate projections through governed version dependencies (memory-learning-security, deployment-lifecycle).
Existing verification anchors: TMP-01, PROJ-01, EVD-01, OBS-01, ONT-02, ER-02 and relevant authorization/action cases. Exact mapping and admission through existing Verification Matrix remain pending. No new normative law or owner.

## 5. Constrained adaptive intelligence

### 1. Intelligence as a constrained adaptive policy over typed knowledge
The graph G_F is a representation, not an intelligent agent by itself. A task defines an objective, terminal outcomes, admissible actions, authorized observation kernels, costs in declared utility units, hard budget/deadline and abstention/review policy. A sufficient decision state S may contain belief/credal model B, logical support, source coverage, graph/version fence F, policy revision P, budget b, task history h and eligible actions/acquisitions. In general B alone is NOT Markov; include remaining dependencies, resource, review state and history or retain a history-dependent policy. If no defensible probabilistic model exists, use a labeled heuristic or robust profile with assumptions, not fabricated probabilities.

A single loop with distinct typed transitions:
1. Observe: acquire an authorized coherent graph slice; retain evidence status, provenance roots, contradictions, coverage, policy and version fence. Query/compute results are not permission or truth by themselves.
2. Propose: deterministic solver, model, human, scenario or planner generates candidate decisions, observations or review requests. All are proposals, not target state mutation.
3. Choose: enforce hard admissibility before utility optimization; compare terminal decision, further observation/compute, review, or abstention. Noncompensable safety/privacy/authority cannot be traded for score.
4. Commit/dispatch: owner-specific guarded transition using complete semantic footprint, revalidate relevant dependency/policy/schema/reservation at last enforceable boundary. External effects use intent and separate receipt/reconciliation.
5. Learn: Outcome is distinct from Action and causal attribution. Update permitted belief/model/calibration state and evaluate candidate procedures under independent gate. A trajectory is not authorization or independent held-out evidence.
Replan after new evidence, revocation, schema change, deadline or ambiguous effect. Keep immutable decision context subject to lawful retention; replay recorded artifacts, not live model/tool actions. Model is replaceable candidate generator, not the owner of the state, objective, authority, evaluation or budget.

### 2. Finite adaptive acquisition and stopping theorem
Assume finite state space, known conditional observation/transition kernels, finite actions, a fixed loss scale, bounded horizon and sufficient information state. Let R(S)=min over admissible terminal actions of expected loss, including review/abstention where justified. If no terminal action is allowed, encode a declared safe stop/escalation or infeasible state, not forced action. Let Q(S) be currently admissible acquisitions with positive cost c(q,S), feasible reservation and deadline; horizon h decreases on each acquisition. For the simplified information-only profile with no unmodeled world change:
V_0(S)=R(S)
V_h(S)=min{R(S), min_{q in Q(S)} [c(q,S)+ E_{o|S,q} V_{h-1}(Update(S,q,o))]}.
Update includes consumed budget and availability; branch-specific authority checks remain mandatory. If acquisitions alter the environment, use the appropriate controlled transition kernel, not this information-only formula. Robust multi-step ambiguity requires justified dynamic consistency/rectangularity or history-level optimization; do not mechanically substitute worst-case expectations into a Bayesian recursion.

Proof (finite horizon): base h=0 allows only terminal choices. Induction: every admissible policy either terminates or chooses an admissible first acquisition; conditional on its outcome the remaining subpolicy has loss at least V_{h-1} by induction. Selecting a minimizing first choice and optimal continuation in each reachable branch attains the bound, assuming minima exist and states contain sufficient information. Hence recursion computes optimal admissible expected loss within the declared model class, not universal intelligence. Immediate stopping is always an option, so V_h<=R; if the same feasible smaller-horizon policies remain available, V_h<=V_{h-1}. A one-step greedy policy is included among feasible finite-horizon policies, so the exact policy is no worse under its own objective/assumptions. Complexity grows with reachable information states and observations; memoization helps repeated states but no general efficient planner or submodularity is implied. Practical lookahead/beam approximations need explicit compute budget and empirical decision-loss comparison.

### 3. Complementary observations: why myopic stopping can fail
Let two independent fair bits x,y determine binary target z=x XOR y. Two authorized deterministic acquisitions reveal x or y; each costs 1 unit on the same scale as terminal loss. Wrong terminal prediction costs 10; correct prediction costs 0. No observations: optimal expected loss 5. One observation leaves z fair, so total expected loss 6; each individual acquisition has zero gross immediate decision value. Both observations determine z exactly, with total loss 2. Greedy one-step policy stops at 5; depth-two policy obtains 2. This is a 60% reduction in total expected loss for this constructed problem, not an empirical improvement in general model intelligence. If either observation is prohibited, optimum is 5, not 2. Nonpositive one-step value cannot justify global stopping without additional assumptions; complementarities can matter. No policy relaxation for information gain. Use authorized joint acquisition proposals or explicit finite lookahead when justified, otherwise bounded heuristics and typed stopping.

### 4. Executed finite study
All 14 nonconstant target masks x 14 nonconstant first binary test masks x 14 second test masks x 4 eligibility masks x 3 depth budgets = 32,928 configurations. Four equiprobable latent states, deterministic tests, unit acquisition loss, terminal error loss 10. Exact integer arithmetic in unnormalized branch mass. DP compared against independently enumerated allowed decision-tree shapes, including redundant tests; oracle and DP share the declared problem loss. Greedy uses immediate terminal-risk improvement minus cost and stops on ties. Results executed in research tool, not CI.

| Comparison | Count |
|---|---:|
| Configurations | 32928 |
| DP vs policy-tree oracle mismatches | 0 |
| First-choice eligibility/budget violations | 0 |
| Greedy strictly worse | 432 |
| Greedy equal | 32496 |
| Cases where relaxing acquisition mask would reduce optimum | 6592 |
| Maximum observed expected loss gap | 3 |

The last but one count illustrates that constraints can have opportunity cost; no relaxation executed in the constrained planner. Counts are exhaustive over this small grid, not samples from real-world tasks. Mask complement symmetry produces repeated equivalent cases. Fixed permissions and budget; no real endpoints, stochastic noise, acquisition side effects, adaptive permissions, model errors, human review, liveness or learning. First-choice monitor is not independent proof of all branch safety; recursion structurally restricts each branch to its remaining eligible mask and decremented budget. No wall-clock speed or vendor superiority measured.

### 5. Decision-sufficient context contract
For a declared finite family of downstream decisions D and protected predicates H, two authorized states X and X' may be identified by a compression C only if C(X)=C(X') implies equivalence of D(X),D(X') and all material H, with provenance/replay obligations separately preserved. For exact finite-horizon sequential planning, require equality of the expected loss for every admissible terminal action, equivalent eligible action/observation sets, equal immediate acquisition costs, remaining horizon and governed resources, and equal induced conditional distributions of observations and next-state equivalence classes for each acquisition or controlled transition. A separate approximate loss bound is required if exact equivalence is relaxed. See [Stage 07 assumptions and counterexample](formal-audit/theorem_assumptions.md). Equal current recommended action alone does not ensure equal optimal next observation. This is a sufficient condition for exact policy transfer by induction on finite horizon, not a practical universal compressor. Context omission should therefore be evaluated against decision and acquisition loss, protected constraints, source roots, contradiction and UNKNOWN, not merely semantic similarity. When no guarantee exists, differential tests or conservative full-context fallback for material decisions.

### 6. Learning and causal discipline
Reuse existing provenance roots and typed outcome eligibility. Belief updating is not procedure promotion. Proper scores measure prediction quality under the stated outcome distribution, not authority or causal effect. Learning from historical actions needs support/overlap and explicit identification assumptions for causal or policy-value claims; otherwise report association/partial identification or unsupported counterfactual. Separate training/selection and held-out root groups, protect evaluator, retain versioned baseline, test canary and rollback. Hard gates apply before soft utility; no utility improvement excuses an invariant failure. Updating an inference rule or procedure invalidates the dependent frontier under synthesis 004, not the entire graph and not historical decisions.

### 7. Trace to existing owners
This synthesis combines existing active-intelligence-planner (EVSI), formal-mathematical-foundations (decision/uncertainty), agent-runtime (deterministic shell), context-retrieval and context-decision-fidelity, robust-decision-profile, foresight-governor, outcome-calibration, causal-policy-evaluation, trajectory-evaluation, and memory-learning-security. No new canonical owner; propose a coordinated update to existing contracts only after full mapping and review. Exact verification-case mapping remains pending.

## 6. Semantic reuse and allocation

### 1. Objective and constraints
Optimize over admissible execution plans, not over the seven protected law families. Candidate plan P includes authorized observations, operations, data movement, reusable artifacts, schedule, reservations and validation gates. Hard constraints include authority/information flow, ownership, causal/version consistency, mandatory validation and audit/review, resource ceilings and external-effect semantics. Optimize declared downstream loss, compute cost, memory, communication, latency and operator burden as a vector; choose a scalar only with justified common utility units or a declared lexicographic/epsilon-constraint profile. A Pareto improvement in the modeled objectives is not necessarily a production improvement. Mandatory work is never optional because of low expected utility. Feasible safe abstention/degradation is explicit.

### 2. Safe semantic reuse
For deterministic pure function f and complete semantic envelope e, define equivalence of requests only when their outputs and protected observables are equivalent under a declared observation contract. A cache key K may be used if K(e)=K(e') implies that equivalence for eligible requests, and dependency versions, policy/retention/freshness, function/runtime/precision and required provenance remain valid. Sufficient condition in a pure deterministic profile: same function semantics and complete input equivalence, no hidden mutable reads; execution produces no external effects. Recheck each caller's authority, purpose, scope, output disclosure and artifact validity before lookup/release as applicable; cache hit does not confer authority. Use separate cache namespaces or protected metadata access to avoid unauthorized existence/timing signals; cross-scope reuse requires explicit proof/policy, not equal text alone. Hash equality is subject to collision model and full identity validation. No reuse of stochastic LLM output as a fresh independent sample; reusing recorded result is explicitly replay under its own fidelity contract. External effect deduplication remains Action protocol, not a pure cache.

Conditional proof: if the first eligible computation produced a valid artifact equivalent to f(e) under the contract, and subsequent request e' is independently admitted and satisfies key equivalence, then reuse yields equivalent semantic output. Induction across requests establishes output equivalence to uncached execution for this profile, including invalidation/fallback as governed transitions. It does NOT prove equal timing, audit trace or privacy noninterference; those must be separately specified/tested. Keep one logical request record per caller, separate from shared physical work and cost attribution. Reuse must never accidentally suppress mandatory validation/audit.

For a fixed finite batch of eligible pure requests, unlimited valid cache and zero cache overhead, at least one evaluation per distinct equivalence class is necessary *within an evaluation-or-reuse execution model with no preexisting artifact or alternative algorithm*. One evaluation per class attains that lower bound. It is not a universal computational lower bound; a closed-form alternative, materialized artifact or shared subexpression may avoid an evaluation. Physical cache storage, invalidation, keying, accounting and scheduling overhead may outweigh savings.

### 3. Shared-dependency allocation
Given eligible optional tasks i, nonnegative additive utilities u_i and reusable artifact dependency sets D_i, let cost of artifact a be c_a >= 0. For a selected set S:
C(S)=sum_{a in union_{i in S} D_i} c_a
U(S)=sum_{i in S} u_i.
Select S maximizing U(S) subject to C(S)<=B and all required policy/compatibility/fidelity constraints. Artifacts are prequalified in the toy model. In production include task-specific costs, mandatory work, precedence, concurrency and other capacities, expiry, failure, cost of sharing, and independent admission/reservation by Budget Ledger. Unknown costs use conservative upper bounds or typed rejection, not zero. Nonadditive utility must be modeled explicitly.

Coverage cost C is monotone submodular for fixed nonnegative artifact costs: marginal cost of adding i to S is sum of costs in D_i minus already present union; if S grows, remaining set shrinks. Thus marginal cost is nonincreasing. This does not imply a greedy utility/cost ratio is globally optimal or give a generic approximation bound. The problem contains 0-1 knapsack as a special case (disjoint unique task prerequisites and arbitrary costs). Use exact enumeration/DP/MIP on bounded problems, qualified heuristic or decomposition for large problems, with explicit gap/bound or empirical comparison. The adaptive decision-value policy from 005 and shared-resource allocation must preserve hard gates; positive acquisition value does not guarantee immediate capacity. Do not equate resource sharing with cross-tenant information sharing.

For fixed artifact costs and identical eligible optional tasks, any feasible isolated per-task selection is feasible under ideal shared accounting, since cost of union <= sum of individual costs. Thus optimum under shared accounting is at least the utility of any such isolated selection, conditional on no sharing overhead and complete equivalence. Actual scheduling/parallel latency, fairness, admission, energy and availability remain separate measured objectives.

### 4. Executed finite reference comparisons
Run `node research/unified-core-optimization-model.mjs`. Executed during research, not CI.

#### 4.1 Deterministic cache
16 request types (two scopes, two versions, two policy epochs, allow/deny), every length-four sequence: 65,536 traces. Synthetic output exactly encodes scope/version/policy; authorized requests have unit computation cost. No eviction, physical storage, network or time-based changes besides request metadata. Uncached baseline 131,072 computations, no errors. Exact cache 119,288 computations, 11,784 saved (8.9905% approximately), no output mismatch and zero denied lookups. Each omitted key dimension (scope, version, policy) causes 11,296 wrong results in 10,664 traces per mutant. Skipping authorization yields 131,072 wrong results and denied lookups, 61,440 affected traces. These are counts of abstract wrong responses, not actual vulnerabilities in deployed software. Exact cache hits are not a proof of noninterference or real IAM.

#### 4.2 Shared allocation
Three optional tasks, each needs a nonempty subset of three distinct unit-cost pure artifacts. Utilities each 1..3, 8 eligibility masks, budgets 0..3. 7^3 * 3^3 * 8 * 4 = 296,352 configurations. Enumerate all eligible task subsets using union cost; compare against an independent enumeration of funded artifact subsets (all eligible tasks whose prerequisites are funded are selected since utility is positive). Both implement the same synthetic objective. Zero mismatches. Compare against a local utility/standalone-cost greedy baseline which charges each task separately and does not share work. Global objective strictly better in 38,961 configurations; equal in 257,391; never worse. Largest absolute gap 6 utility units: all three tasks require same artifact, each utility 3, all eligible, budget one. Shared plan delivers 9 vs isolated baseline 3. This is a joint effect of shared accounting and exact subset choice, not a comparison isolating optimizer quality, and not a vendor benchmark. No general 3x speed or utility guarantee.

### 5. Candidate unified optimizer architecture
- Dependency graph / typed semantic footprints (003/004) declares prerequisites, eligible reuse, affected derived outputs, required versions/authorizations and write conflicts.
- Adaptive intelligence (005) generates bounded observation/computation proposals and stopping options; objective expressed in decision loss/utility where defensible.
- Existing Compute Control Plane evaluates feasible placements and pure artifact reuse, while existing ResourceBudget Ledger atomically reserves actual charge and governs accounting. A plan is not a reservation or authorization. Shared artifacts need defined sponsor/tenant charge, cancellation/refcount, budget impact and replay lineage. Unknown remote usage remains reserved/reconciled.
- Existing scheduler allocates actual shared capacity with deadline/fairness/queue constraints; use conflict-free parallelism only under complete footprints. Mandatory review, audit, revalidation cannot be shared away. Cache hits remain individually attributable.
- Existing context/compiler and materialization owners preserve decision fidelity, epistemic types and authorized disclosure; invalidate/re-evaluate affected dependency frontier, not blanket delete. No single global optimizer owns all business state or can bypass owners.
- Existing assurance gates measure correctness, false reuse, privacy, stale artifacts, actual CPU/memory/token/egress/latency, queue starvation, cost and decision quality. Benchmark on held-out workloads with baseline parity, repeated trials, disclosed hardware, seed and overhead. No aggregate speed claim without measurement.

## 7. Additional conditional results and falsifiers

### Grounded epistemic inference
In a finite signed-literal domain, let F(S) = E union {conclusions of declared positive rules whose premises are in S}, where E is eligible grounded evidence. F is monotone. Iterating from the empty set gives an increasing sequence which stabilizes in finite time. Every fixed point contains each iterate by induction, so the stabilized set is the least fixed point. For unary positive rules this equals reachability from E. A previously computed fixed point may contain unsupported cycles after retraction; recompute from eligible roots or use an algorithm proved equivalent. Separate positive and negative support and provenance root sets. No unrestricted contradiction explosion or probabilistic independence follows. See [epistemic model](unified-core-epistemic-model.mjs).

### Authority and information flow
For a concrete request, intersect the sets of operations permitted by each applicable restriction; adding a restriction cannot enlarge the intersection. This does not imply every encoded scope admits a representable meet or that arbitrary textual policy intersection respects precedence. At the last controlled boundary, require applicable explicit deny precedence, current grant/policy versions, purpose and pre-effect obligations. For a deterministic stepwise information-flow model, equality of all declared low observations is preserved inductively if the initial states are low-equivalent and every step preserves low equivalence and low outputs except explicitly authorized releases. The observer boundary must be complete; bounded privacy models do not establish physical timing, stochastic or adaptive-attacker guarantees. See [authority](unified-core-authority-model.mjs) and [privacy](unified-core-privacy-model.mjs).

### Outstanding resource exposure
For a nonnegative additive cumulative-cost dimension, enforce C + sum(H_j) <= B, where C is posted cost and H_j covers the entire remaining unsettled exposure of attempt j. If every admitted attempt has an enforceable conservative maximum, owner-local ledger transitions are atomic, and settlement reduces the bound only by proven amounts while preserving remaining coverage, induction on admission/dispatch/settlement/closure preserves the inequality. A local timeout or lease expiry does not establish closure. Without a reliable maximum the actual external-spend guarantee is unavailable. Concurrency and time are separate dimensions. See [resource model](unified-core-resource-model.mjs).

### External uncertainty and local reporting
An applied effect with lost receipt and an unapplied effect can present identical local observations. No decision based only on these observations can guarantee a correct definitive outcome in both worlds. Preserve an explicit uncertain state and reconcile; a local reporting deadline can be bounded only under declared supervision and clock assumptions, not as a guarantee of external completion. Scoped retry identity and atomic inbox/mutation protect only their declared boundaries. See [liveness](unified-core-liveness-model.mjs) and [contract](unified-core-contract-model.mjs).

### Governed evolution
Candidate admission is the conjunction of all required protected PASS conditions, applicable qualified evidence, independently governed evaluator and exact-version approval, applicable canary and soft acceptance criteria. An indeterminate hard gate cannot be replaced by a high utility score. Distinct trace IDs do not imply distinct source roots; root-disjoint groups alone do not prove statistical independence. Repeated adaptive selection requires its own valid evaluation design. See [evolution model](unified-core-evolution-model.mjs).

### Physical refinement
Logical owner boundaries can coexist within a compact physical profile, provided each authorized transition, versioned observation, denied operation and failure is preserved according to the declared refinement relation. A primary-store and outbox watermark model does not prove a real transaction, role separation or independent per-request audit. The [physical model](unified-core-physical-model.mjs) exercises only the declared abstract boundaries.

## 8. Scope and admission

The [obligation registry](unified-core-obligations-009.json) contains 98 selected source-anchored records, including 45 proposed refinements; 28 apply in whole or part to the selected experimental V0 and 17 concern disabled future capabilities. This is not exhaustive semantic verification. Independent review, compatibility and actual implementation evidence remain required. See [V0 profile](../architecture/implementation/v0-profile.md).
