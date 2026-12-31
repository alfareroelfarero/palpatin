# Temporal-Epistemic Kernel

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Temporal-Epistemic Kernel» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical PALPATINE evolution layer**.

## Purpose
The kernel defines what PALPATINE is allowed to call knowledge and how incomplete or contradictory information is represented without fabricated certainty.

The mathematical baseline is [`../data/formal-mathematical-foundations.md`](../data/formal-mathematical-foundations.md).

## Epistemic object ladder

`Evidence -> Observation -> Claim -> Hypothesis -> Prediction -> Decision -> Action -> Outcome`

These are not aliases. Each class has distinct semantics, lifecycle and promotion rules.

**Review candidate UO-029 (not yet normative):** this ladder describes typed relations, not a mandatory sequential pipeline or subtype coercion. Evidence admission, attributed Observation, Claim resolution, Hypothesis/Prediction generation, Decision selection, Action authorization/commit and Outcome admission are distinct owner-governed transitions. Some stages may be absent; no analytical or simulated object becomes observed fact by relabeling, and a Decision is not authority.

### Evidence
Immutable or versioned source-grounded material. Evidence records possession/provenance of an artifact or observation; it does not itself assert truth.

### Observation
A normalized statement that a source/system observed or recorded something at a time under an observation process.

### Claim
A world-model assertion supported/refuted by Evidence and carrying a logical information state plus probabilistic/credal metadata only when an explicit inference model justifies it.

### Hypothesis
A falsifiable explanatory proposition. It may organize Claims but is not canonical observed fact.

### Prediction
A time-bounded probabilistic/distributional or explicitly non-probabilistic statement about a future/counterfactual state, tied to context, model/method version and calibration history.

### Decision
A recorded selection/recommendation with actor, authority, alternatives, context snapshot, loss/utility assumptions where applicable and evidence references.

### Action
A governed proposed/committed state transition or external side effect.

### Outcome
A later observation linked to decisions/actions for evaluation. Temporal linkage does not itself establish that the Action caused the Outcome.

## Bitemporal rule

Belief-bearing objects support valid-world time and system-knowledge time. Evidence may additionally retain event/observed/retrieved/accepted timestamps. Corrections append/revise system-time versions; they never erase what the system previously knew.

Historical as-of reconstruction cannot use evidence acquired after the requested system-time cut.

## Two-layer epistemic state

PALPATINE separates logical information status from probabilistic uncertainty.

Logical status uses four information states:

- supported true;
- supported false;
- `BOTH` — positive and negative support coexist;
- `UNKNOWN/NEITHER` — neither side is established.

These states are not probabilities.

When probabilistic inference is justified, the Claim may additionally carry a posterior distribution or credal interval/set derived from a declared observation/inference model. `BOTH` and `UNKNOWN` are never mapped to arbitrary numeric probabilities merely for convenience.

## Contradiction

Conflicting evidence/claims coexist until explicitly resolved or superseded. Resolution records why a current projection changed; disagreement is never deleted merely to simplify context.

**Review candidate UO-034 (not yet normative):** for a declared finite positive rule profile, support is the least fixed point rooted in currently eligible evidence, with separate positive/negative literals and explicit versioned rules. Cyclic dependencies alone cannot maintain support after the last grounding root is withdrawn. Recompute from roots or prove an incremental algorithm equivalent to that least fixed point. Retraction removes support, not necessarily the proposition's truth; absence of support is not refutation. Other inference semantics require their own explicit model and assumptions. See [epistemic experiment](../../research/unified-core-epistemic-model.mjs).

Contradiction and uncertainty are distinct: strong evidence on both sides can produce `BOTH` even when individual source/model uncertainty is low.

## Missing evidence

Absence of an observation remains `UNKNOWN` unless an explicit observation/coverage model establishes that non-observation is informative. Missingness is not automatically negative evidence.

## Calibration

Numeric predictive probabilities are evaluated using proper scoring rules against later Outcomes. Generic model confidence, retrieval score and evidence strength are not interchangeable quantities.

## Context rule

Context Compiler preserves epistemic class, provenance, relevant time semantics and material uncertainty/contradiction. A model should be able to distinguish observed, inferred, disputed, hypothetical, predicted, stale and authoritative objects.
