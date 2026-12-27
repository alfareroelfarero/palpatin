# Hierarchical Planning Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «Hierarchical Planning Profile»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: optional orchestration profile; single-agent runtime remains valid baseline.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Planning problem
A planning instance is represented as

`P = (S, A, G, C, R, B, Auth)`

where `S` is state/belief representation, `A` candidate transitions/capabilities, `G` goal predicate, `C` cost model, `R` risk model, `B` hard budget and `Auth` admissible authority.

A plan `pi=(a1,...,an)` is valid only if each action is admissible in the state reached at that step and every hard budget dimension remains within its declared bound.

Planning selects among admissible capabilities; it cannot create authority.

## Structure
`Objective -> Plan -> Subgoal DAG/Tree -> Task -> Tool/RemoteTask/ActionProposal -> Observation -> Replan/Complete`.

## Hierarchical decomposition
For parent authority `A_p` and child authority `A_i`:

`A_i <= A_p`.

For additive hard budget dimensions:

`sum_i b_i + b_reserved <= b_parent`.

Deadlines/concurrency and other non-additive resources use explicit composition rules.

Thus decomposition cannot manufacture compute, tool calls, money, permissions or side-effect ceiling.

## Uncertainty
If plan outcomes are uncertain, ranking must name its decision rule: posterior expected loss, robust/credal worst-case/regret criterion, or explicitly labeled validated heuristic. A generic scalar `quality-risk-cost` score is not canonical mathematics.

## Spawn criterion
Optional specialist decomposition is a meta-decision. Prefer decomposition only when expected benefit in decision quality/information/isolation exceeds coordination cost and added risk under the selected decision model.

## Isolation
Each child receives minimum necessary context/capabilities. Failed branches remain provenance-visible but do not contaminate the active parent path unless explicitly integrated.

## Completion
A plan is not complete merely because an LLM says so. Completion requires the declared goal/postcondition predicate, or a typed partial/abstain result when that predicate cannot be established.

## Verification
Property tests must verify authority attenuation, budget conservation, no unauthorized plan step, bounded decomposition, failed-branch isolation and explicit completion predicates.
