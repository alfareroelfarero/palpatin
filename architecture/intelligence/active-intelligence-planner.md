# Active Intelligence Planner

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Active Intelligence Planner» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical contract; estimator backend is implementation-specific**.

## Mission
Choose whether another authorized observation is worth acquiring because it can improve a downstream admissible decision, not merely because it is novel or informative.

Mathematical basis: [`../data/formal-mathematical-foundations.md`](../data/formal-mathematical-foundations.md) and [`../core/academic-foundations.md`](../core/academic-foundations.md).

## Inputs
- task/decision objective and declared loss/utility when available;
- current `ContextSnapshot` and `BeliefState`;
- unresolved contradictions/unknowns;
- observation/coverage models where relevant;
- authorized sources/tools/capabilities;
- `ResourceBudget`;
- time horizon/deadline;
- action risk/review constraints.

## Decision-theoretic basis
For uncertain state `theta`, admissible action set `A` and loss `L(a,theta)`:

`R(B) = min_{a in A} E[L(a,theta)|B]`.

For acquisition `q` producing observation `o`:

`EVSI(q|B) = R(B) - E_o[min_{a in A} E[L(a,theta)|B,o]]`.

If acquisition cost has been mapped into the **same loss units** as `R`, write

`NetVOI(q) = EVSI(q|B) - C_U(q)`.

Latency, privacy, safety and other risks are either represented inside the declared loss/utility model or enforced as explicit constraints. Heterogeneous units are never silently added/subtracted.

If no defensible decision/observation model exists, a versioned heuristic proxy may rank acquisitions, but it MUST be labeled `HEURISTIC` and MUST NOT be called EVSI/probability.

## Outputs
- `ObserveProposal[]` with decision-value estimate/proxy, assumptions and evidence class;
- `STOP_SUFFICIENT`;
- `STOP_BUDGET`;
- `STOP_POLICY`;
- `STOP_DEADLINE`;
- `ABSTAIN_INSUFFICIENT_EVIDENCE`.

## Acquisition modes
Exact structured query, graph expansion, source refresh, deterministic Function, targeted authorized external retrieval/API, specialist/remote capability, or model-assisted extraction.

## Constraints
The admissible acquisition/action set is established before optimization. No proposal may bypass source authorization, purpose, privacy, trust-zone/model-egress policy, hard budget, deadlines or human-only boundaries.

## Anti-pathology invariants
- novelty/entropy reduction alone is not decision value;
- provenance-dependent copies do not become independent corroboration;
- missing Evidence is not negative Evidence without an observation model;
- causal value is not claimed without identification assumptions;
- uncertainty in EVSI/proxy estimation is exposed;
- configured stop thresholds themselves require derivation, calibration, normative basis or explicit heuristic status;
- research loops are bounded by budget/deadline and typed stop conditions.

## Verification
Evaluate exact/proxy ranking against simulated or historical decision problems with declared loss; report estimator error/uncertainty, ablate acquisition strategies, and property-test that authority/policy/budget constraints cannot be traded for estimated value.
