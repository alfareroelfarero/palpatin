# Adaptive Compute Governor

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Adaptive Compute Governor» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical**.

`ResourceBudget` defines hard ceilings. Adaptive Compute Governor decides how much of that budget is worth spending without treating the budget as a target.

Mathematical basis: [`../core/formal-system-model.md`](../core/formal-system-model.md) and [`../data/formal-mathematical-foundations.md`](../data/formal-mathematical-foundations.md).

## Decisions
- deterministic fast path vs model;
- retrieval depth;
- model tier/provider;
- number of reasoning/tool rounds;
- specialist decomposition;
- additional evidence acquisition;
- stop/abstain.

## Inputs
Task class, admissible downstream decisions/actions, epistemic state, deadline, measured calibration/evaluation evidence, model/tool costs, provider health and remaining budget.

## Value of computation
When a defensible downstream utility/loss model exists, let `V(B)` be current downstream decision value. If computation cost is mapped into the **same utility units**, `C_U(r)`, then

`VOC(r|B) = E[V(B_after_r)] - V(B) - C_U(r)`.

A natural decision value is

`V(B) = - min_{a in A_admissible} E[L(a,theta)|B]`.

Privacy, safety, authority, deadline and other heterogeneous constraints are not silently subtracted as arbitrary scalars; they are represented in the loss model only when a justified common utility mapping exists, otherwise as explicit admissibility constraints.

If exact VOC is not estimable, a versioned empirical proxy is allowed only with `HEURISTIC` status, uncertainty/evaluation evidence and ablation against simpler baselines.

## Invariants
- optimization is inside policy/security/authority constraints;
- hard `ResourceBudget` is never exceeded;
- mandatory validation, authorization, audit and review cannot be pruned by VOC;
- exact deterministic work is preferred when it satisfies the required decision/task contract;
- negative or insufficiently supported marginal value permits typed stopping/abstention;

  **Review candidate UO-008 (not yet normative):** a negative one-step marginal value alone is not a certificate of optimal stopping over multiple steps. Complementary observations/computations can have positive joint value. Use bounded admissible lookahead when justified, an admissible upper bound on remaining benefit when available, or explicitly label a myopic/heuristic stop. Hard deadline, budget, authority and abstention remain valid stopping conditions. See [adaptive planner](../intelligence/active-intelligence-planner.md) and [adaptive intelligence justification](../../research/FOUNDATIONS.md#5-constrained-adaptive-intelligence).
- no unclassified magic threshold is canonical.

## Verification
Measure cost-quality/decision-value curves on declared tasks, validate proxy ranking error where proxies are used, and property-test that no estimated compute value can bypass hard authority, budget, deadline or review constraints.
