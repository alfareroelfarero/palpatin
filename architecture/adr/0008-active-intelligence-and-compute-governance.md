# ADR 0008 — Active Intelligence and Compute Governance

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0008 — Active Intelligence and Compute Governance», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: ACCEPTED.

## Decision
Retrieval is extended with an `ActiveIntelligencePlanner` that may propose the next authorized observation, query or capability call based on downstream **decision value**.

When a defensible probabilistic decision/observation model exists, acquisition is grounded in EVSI/value-of-information semantics. If acquisition cost is mapped into the same loss/utility units:

`NetVOI(q) = EVSI(q) - C_U(q)`.

Other heterogeneous concerns such as privacy, authority, deadlines and safety remain hard constraints unless they are explicitly represented in the same declared utility model.

When EVSI cannot be identified or estimated defensibly, the implementation may use a versioned empirical ranking proxy. Such a proxy is `HEURISTIC`; it is not called probability, EVSI or theorem-derived utility and requires benchmark/ablation evidence.

Adaptive computation follows the corresponding Value-of-Computation contract. Mandatory policy/security/review work is never optimized away.

## Constraints
All acquisition/reasoning is bounded by `ResourceBudget`, source authorization, purpose, trust-zone/model-egress policy, privacy/security constraints, deadline and typed stop/abstain conditions.

## Invariant
The planner may propose observations/computation; it cannot grant itself new authority, sources, credentials, budget or Action rights. Authority is an admissibility constraint, never an `authority_penalty` inside a soft score.

## Consequence
PALPATINE can spend information and compute resources where they have demonstrated or modeled downstream value without disguising arbitrary weighted formulas as canonical mathematics.
