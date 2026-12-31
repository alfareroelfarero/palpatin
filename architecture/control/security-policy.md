# Identity, Security and Policy

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Identity, Security and Policy» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical security boundary.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Principle
Security is enforced in the substrate, never by prompt compliance.

## Authority algebra
Represent an authority scope as

`A = (subjects, resources, operations, purposes, zones, time, budget, risk_class)`.

Define `A1 <= A2` when every dimension of `A1` is no broader than `A2`.

Effective authority is intersection/meet:

`A_eff = A_actor meet A_application meet A_agent meet A_object meet A_capability meet A_policy`.

An operation is authorized only when the requested scope is contained in `A_eff`.

**Review candidate UO-001 (not yet normative):** interpret effective authority through the formal model's conjunction of restrictions when a meet is undefined. A scope encoding must not overapproximate the admissible set. Where a sound representation or concrete per-request validation is unavailable, deny. This does not change policy precedence, purpose obligations or revocation enforcement.

### Monotonicity invariant
Adding an additional restriction may only preserve or reduce effective authority; it may never expand it.

`A_eff(new_constraint) <= A_eff(previous)`.

Model confidence, utility, urgency and reasoning quality are not authority dimensions and cannot expand `A_eff`.

## Actors
- human user;
- service identity;
- agent identity/version;
- workflow/automation identity;
- external integration identity.

## Information-flow labels
Each protected object has a deployment-specific data/trust label `lambda(x)` in a policy lattice. A context has clearance, purpose and zone restrictions.

Retrieval, context compilation, model egress and external transfer are flows and therefore require explicit policy permission.

Cross-zone lowering/declassification is a governed transfer operation, not an implicit consequence of query access.

## Enforcement points
1. source/connector access;
2. canonical evidence access;
3. ontology query;
4. retrieval/context compilation;
5. model-egress compilation;
6. tool discovery;
7. tool execution;
8. action validation/commit;
9. external side effect;
10. trace visibility.

## Non-interference target
An actor's observable result should not depend on information outside the actor's allowed view except through an explicitly authorized release/transfer channel.

Full formal non-interference may be replaced by a documented validated approximation in compact deployments, but the implementation must state what property is actually tested.

## High-impact Actions
Eligibility is a conjunction of hard predicates, not an opaque scalar risk score:

`Eligible = AuthN AND AuthZ AND Purpose AND Preconditions AND RiskGate AND ReviewGate AND ConflictCheck`.

## Audit
Every consequential allow/deny decision records actor, requested scope, effective scope/policy result, resource versions, time and trace ID.

## Verification
Required property tests include:
- generated child/delegate scopes never exceed parent scope;
- adding a policy restriction never increases accessible resources/operations;
- unauthorized properties never enter ContextSnapshot/model egress;
- cross-zone transfer cannot occur without the explicit transfer capability;
- arbitrary model confidence cannot alter effective authority.

## Proposed refinement: observational confidentiality — review draft

RESEARCH_GATED / non-normative. An authorized result filter is necessary but does not by itself establish confidentiality. For each observer and declared release policy, define low-equivalence of initial states, permitted public inputs, and the complete observable boundary: payload, status/error, object existence, counts, lineage, cache-hit signals, timing classes, quota/billing and other exposed metadata. Compare paired traces under the same public inputs; before any authorized release differentiates them, restricted differences must not produce distinguishable low observations within the declared model. A legitimate release changes the observer's knowledge; revocation blocks new unauthorized disclosures but cannot make previously released information unknown. Post-release guarantees require an explicit release-history equivalence, not simply restarting the comparison.

Partition or protect caches and lineage; evaluate aggregate/differencing risk and data-dependent timing; do not claim constant-time or noninterference without appropriate measurements/proofs. A finite deterministic model is a falsifier for selected channels, not a proof about physical timing, adaptive attackers or distributed workloads. See [information-flow justification](../../research/FOUNDATIONS.md#authority-and-information-flow). Existing QRY-01, SEC-03, PRIV-01..04, AUTH-01, DP-01 and applicable high-assurance cases require scoped review.

