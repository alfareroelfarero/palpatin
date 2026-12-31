# Evolution Governor

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Evolution Governor» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical safety boundary for bounded self-improvement; autonomous production mutation is prohibited.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Constrained promotion problem
Let current approved version be `theta_0` and candidate `theta_1`.

There is **no universal scalar Safety(theta)**. Define instead:

- `I_protected(theta)` — conjunction of hard formal/security/governance invariants;
- `M_k(theta)` — explicitly defined protected quantitative metrics;
- `C_k` — admissible regions/bounds for those metrics, including required statistical uncertainty/support;
- `Rsrc(theta)` — declared resource/deployment constraints.

The admissible candidate set is

`Theta_adm = {theta : I_protected(theta) AND forall k, M_k(theta) in C_k AND Rsrc(theta)}`.

Only inside `Theta_adm` may a declared utility/objective be optimized:

`theta* in argmax_{theta in Theta_adm} U(theta)`.

A utility gain can never compensate for violation of a hard invariant.

## What may evolve
Procedure updates, retrieval/routing strategies, prompts/instructions, tool ranking, context compression, evaluation cases, and provider/model selection inside an approved envelope.

## Evidence separation
Generation/tuning/selection evidence is not automatically independent confirmation evidence. Promotion requires untouched confirmation, a sequential-valid/multiplicity-aware design, or explicitly exploratory status. Protected metrics, estimands and decision rules are versioned before evaluation where feasible.

## Promotion pipeline
`experience/outcome -> candidate -> isolated replay -> benchmark/adversarial evaluation -> statistical/operational comparison -> policy/security review -> approval when required -> canary -> monitored promotion -> rollback if needed`.

## Protected roots
Self-evolution cannot modify identity/permission roots, trust-zone rules, legal/purpose restrictions, audit/retention, emergency controls, action risk-class definitions, signing/attestation roots, source authorization or canonical Evidence history.

## Canary and rollback
Promotion creates a new immutable version. Canary decisions state eligible population, success/protected metrics, monitoring horizon and repeated-look statistical rule. Rollback is a new governed deployment decision; failed history is preserved.

## Verification
Tests cover protected-root mutation attempts, development/confirmation contamination, repeated-search safeguards, protected-metric regressions with uncertainty, canary/rollback, and the invariant that candidate utility cannot expand authority or modify its own admissibility rules.
