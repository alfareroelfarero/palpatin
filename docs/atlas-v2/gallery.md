# Seventeen experiments

[Overview](../../README.md) · [Recount](review.md) · [Русский](gallery.ru.md)

Each fraction has its own denominator. These are counts from finite models. These counts cannot rank real systems or estimate incident rates.

[Memory](#epistemic) · [Concurrency](#readset) · [Time](#normalization) · [Dispatch](#bounded) · [History](#composition) · [Coordination](#joint) · [Invariants](#independence) · [Dependencies](#geometry) · [Planning](#intelligence) · [Allocation](#optimization) · [Visibility](#privacy) · [Deadlines](#liveness) · [Replay](#contract) · [Delegation](#authority) · [Budget](#resource) · [Evaluation](#evolution) · [Storage](#physical)

## epistemic

**Can a conclusion outlive its only source?**

Start again from the previous answer and a cycle can keep two claims alive. Recomputing from surviving sources removes them. Four literals, positive unary rules only.

Unsupported after retraction — **17,668 / 131,072**

```sh
node research/unified-core-epistemic-model.mjs
```

[Source](../../research/unified-core-epistemic-model.mjs) · [Recorded output](../../research/formal-audit/runs/epistemic.stdout.json)

## readset

**Can two valid decisions leave nobody on duty?**

Each operator sees the other on duty. Checking just the record being changed lets both leave. Atomic validation of both records prevents every violation in these six schedules.

Violations with local checks — **2 / 6**

```sh
node research/unified-core-readset-model.mjs
```

[Source](../../research/unified-core-readset-model.mjs) · [Recorded output](../../research/formal-audit/runs/readset.stdout.json)

## normalization

**When does a record become usable?**

A record received before a cutoff may be committed later. Testing both dates gave no mismatches on the four-tick grid.

Premature inclusion by arrival time — **10 / 40**

```sh
node research/unified-core-normalization-model.mjs
```

[Source](../../research/unified-core-normalization-model.mjs) · [Recorded output](../../research/formal-audit/runs/normalization.stdout.json)

## bounded

**Can a blind retry duplicate work?**

Two jobs share one unit. Weakening the budget, dispatch authorization or retry rule separately produces a witness in each variant. The baseline visits 18 states.

Weakened variants with a witness — **3 / 3**

```sh
node research/unified-core-bounded-model.mjs
```

[Source](../../research/unified-core-bounded-model.mjs) · [Recorded output](../../research/formal-audit/runs/bounded.stdout.json)

## composition

**Can a simulated event become a fact by mistake?**

Removing the boundary lets a simulated effect appear as an observation. Two other separate systems test missing causes and future versions. Their composition is untested.

Weakened systems with a witness — **3 / 3**

```sh
node research/unified-core-composition-model.mjs
```

[Source](../../research/unified-core-composition-model.mjs) · [Recorded output](../../research/formal-audit/runs/composition.stdout.json)

## joint

**What breaks when checks interact?**

The guarded run visits 3,408 states and 14,168 edges. Each weakened variant has a counterexample, including a commit without its outgoing event. The model assumes atomic owner updates.

Variants with a failing trace — **10 / 10**

```sh
node research/unified-core-joint-model.mjs
```

[Source](../../research/unified-core-joint-model.mjs) · [Recorded output](../../research/formal-audit/runs/joint.stdout.json)

## independence

**Does one check make another redundant?**

Each disabled group exposes its own monitored violation while the others stay quiet. This isolates selected monitors. One group switches off two checks together.

Groups with an isolated violation — **7 / 7**

```sh
node research/unified-core-independence-model.mjs
```

[Source](../../research/unified-core-independence-model.mjs) · [Recorded output](../../research/formal-audit/runs/independence.stdout.json)

## geometry

**Is the available data a consistent snapshot?**

A visible child may be missing its parent. Keeping only records with their required predecessors matched the subset oracle for 64 forward graphs on four nodes.

Naive cuts that fail — **516 / 1,024**

```sh
node research/unified-core-geometry-model.mjs
```

[Source](../../research/unified-core-geometry-model.mjs) · [Recorded output](../../research/formal-audit/runs/geometry.stdout.json)

## intelligence

**Can a second question change the value of the first?**

Two individually unhelpful answers can jointly resolve a choice. Dynamic programming matched exhaustive decision trees up to depth two in four equiprobable worlds.

Cases where a greedy choice lost — **432 / 32,928**

```sh
node research/unified-core-intelligence-model.mjs
```

[Source](../../research/unified-core-intelligence-model.mjs) · [Recorded output](../../research/formal-audit/runs/intelligence.stdout.json)

## optimization

**What changes when tasks share inputs?**

Three tasks compete for a budget. Exact joint selection with shared inputs beats isolated greedy selection in some cases. Both sharing and selection change, so this cannot isolate the algorithm’s gain.

Joint selection wins — **38,961 / 296,352**

```sh
node research/unified-core-optimization-model.mjs
```

[Source](../../research/unified-core-optimization-model.mjs) · [Recorded output](../../research/formal-audit/runs/optimization.stdout.json)

## privacy

**Can metadata distinguish two hidden states?**

A variant exposing metadata distinguishes paired traces that the guarded observer cannot distinguish. The comparison stops at the first authorized differing release.

Distinguishable pairs with metadata — **3,706 / 14,043**

```sh
node research/unified-core-privacy-model.mjs
```

[Source](../../research/unified-core-privacy-model.mjs) · [Recorded output](../../research/formal-audit/runs/privacy.stdout.json)

## liveness

**When must the caller hear about uncertainty?**

Without a deadline a caller may never receive a timely status. With a trusted supervisor at each tick the guarded rule passes the five-event horizon, even when the effect is unknown.

Traces failing without a deadline — **1,600 / 3,125**

```sh
node research/unified-core-liveness-model.mjs
```

[Source](../../research/unified-core-liveness-model.mjs) · [Recorded output](../../research/formal-audit/runs/liveness.stdout.json)

## contract

**Is the same key always the same request?**

Omitting the scope can turn a new command into an apparent replay. The strict version matches the reference on every sequence of three requests in the finite input alphabet.

Mismatches when scope is omitted — **672 / 4,096**

```sh
node research/unified-core-contract-model.mjs
```

[Source](../../research/unified-core-contract-model.mjs) · [Recorded output](../../research/formal-audit/runs/contract.stdout.json)

## authority

**Can a delegated permission outlive its parent?**

Checking only the child grant can miss a revoked parent. The strict release rule has no observed violations here and assumes an authoritative version and an atomic check at release.

Failing traces with child check alone — **154 / 32,768**

```sh
node research/unified-core-authority-model.mjs
```

[Source](../../research/unified-core-authority-model.mjs) · [Recorded output](../../research/formal-audit/runs/authority.stdout.json)

## resource

**Does a timeout release a reservation?**

A provider may still charge after timeout. Early release exposes unfunded work. The two-job model assumes a hard upper bound on the eventual bill.

Bad transitions with early release — **200 / 332**

```sh
node research/unified-core-resource-model.mjs
```

[Source](../../research/unified-core-resource-model.mjs) · [Recorded output](../../research/formal-audit/runs/resource.stdout.json)

## evolution

**Can different test examples share a source?**

Six traces come from three roots. Splitting by trace ID leaves shared roots across training and testing. Only 216 splits separate the roots. Statistical independence is a separate question.

Splits with shared roots — **386 / 602**

```sh
node research/unified-core-evolution-model.mjs
```

[Source](../../research/unified-core-evolution-model.mjs) · [Recorded output](../../research/formal-audit/runs/evolution.stdout.json)

## physical

**Can a committed update lose its event?**

Splitting the record and its outgoing event creates gaps. The guarded catalogue has zero bad edges in 193 transitions. Each variant has its own reachable state space.

Gaps in the split-commit variant — **67 / 275**

```sh
node research/unified-core-physical-model.mjs
```

[Source](../../research/unified-core-physical-model.mjs) · [Recorded output](../../research/formal-audit/runs/physical.stdout.json)
