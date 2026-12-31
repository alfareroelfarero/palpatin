# Entity Resolution and Mastering

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Entity Resolution and Mastering» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical logical layer; inference/scoring backend is implementation-specific**.

## Purpose
Connect source records that refer to the same real-world entity without destroying uncertainty, provenance or global consistency. Mathematical baseline: [`formal-mathematical-foundations.md`](formal-mathematical-foundations.md).

## Core rule
Independent pairwise match decisions are insufficient for canonical mastering because they can violate transitivity.

Pairwise similarity/evidence itself is not transitive: A approximately B and B approximately C do not prove A approximately C. Only the committed cluster-membership relation is an equivalence relation, and it is created after cluster-level validation of must-link/cannot-link, stable identifiers, temporal impossibility and domain constraints. Connected-components over pair scores is forbidden.

For records `R={r_1,...,r_n}`, canonical identity state is a partition

`Pi={C_1,...,C_K}`

where each cluster represents one hypothesized real-world entity. Inference targets

`P(Pi | R, E_id, M_er)`

or a versioned approximation. A committed mastering state MUST define an equivalence relation: reflexive, symmetric and transitive.

## Pipeline
`candidate generation -> feature/Evidence construction -> partition inference/constrained clustering -> expected-loss decision -> proposed merge/split/link -> optional review -> commit mastering decision -> downstream rematerialization`.

## Candidate generation
Signals may include stable identifiers, names/aliases, lawful registry/contact identifiers, temporal/location consistency, typed relations, source keys and model-assisted similarity. Blocking is computational optimization only; a blocked-out pair is not automatically `DIFFERENT_ENTITY`.

LLM similarity may assist extraction/candidate generation/explanation but is not authoritative identity evidence by itself.

## Decisions
`SAME_ENTITY`, `DIFFERENT_ENTITY`, `POSSIBLE_MATCH`, `MERGE`, `SPLIT`, `SUPERSEDE`, `UNEVALUATED`.

Every decision records Evidence references, partition/model version, relevant features, posterior/credal uncertainty or explicitly labeled heuristic score when available, decision loss/policy, actor/reviewer and time.

## Decision loss
False merges and false splits need not have equal cost. A deployment defines a versioned loss function and review/abstention rule appropriate to entity class/impact. Thresholds require derivation, statistical calibration, normative policy or explicit heuristic status.

## Provenance and reversibility
Canonical identity is a governed decision layer above immutable source records. Source records survive merge/split. Later mastering revision creates a new version and rematerializes dependent projections.

ResolutionSnapshot records members, source identity map, property assertions and relationships. MergePlan/SplitPlan records before/after allocation, aliases, downstream projections and inverse reconciliation. Historical Decision/Action retains the exact resolution snapshot used at execution time. High-blast-radius merge requires explicit review.

## Required invariants
1. Partition consistency.
2. Evidence preservation.
3. Uncertainty preservation.
4. Blocking honesty.
5. Reversibility/versioned mastering.
6. Model score/posterior cannot bypass mastering/review authority policy.

## Verification
Partition-invariant property tests, non-transitive triangle/cannot-link conflicts, cluster-collapse attacks, temporal impossibility, blocking-recall measurement, held-out/synthetic linkage evaluation, false-merge/false-split and blast-radius analysis, threshold calibration where used, concurrent merge conflict, and merge→relationship/action→split replay tests.
