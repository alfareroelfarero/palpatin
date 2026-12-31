# Materialization and Query Plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Materialization and Query Plane» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED logical query/materialization contract**. Physical engines and ranking algorithms remain declared, replaceable implementation choices.

## Purpose
Canonical state is not necessarily stored in the shape required for low-latency query. Search, graph and current-state surfaces are derived projections, never independent truth owners.

## Logical projections
1. Search/structured-text view.
2. Typed graph traversal view.
3. Current object/state view.
4. Optional domain analytics projections.

They may share one physical store in the compact profile.

## Formal projection contract
For projection version `v`:

`P_v = F_v(X_canonical, config_v)`.

Incremental maintenance operator `IVM_v` is acceptable only when it is validation-equivalent to recomputation:

`IVM_v(P_v, DeltaX) ~= F_v(X_canonical ⊕ DeltaX, config_v)`.

The selected projection defines `~=`, update composition `⊕`, and any tolerated staleness/approximation. Approximate semantic/vector indexes expose their retrieval/evaluation contract rather than claiming exact equivalence when it does not hold.

## Compact profile
Prefer one primary store, native indexes/full-text, typed relationship tables, optional vector extension, and background materialization jobs. Dedicated search/graph/vector/streaming services require measured scale/isolation justification.

## Query path
`actor request -> PolicyDecision -> query plan -> permission filtering -> projection(s)/canonical fallback -> merge/rank -> provenance + WorldStateQuality + projection/checkpoint version -> caller/Context Compiler`.

Authorization/filtering occurs before protected data reaches model context.

## Read consistency
Each query declares or inherits a consistency/freshness contract. Results expose serving projection version/checkpoint when material. A stale projection may be bypassed/refreshed where supported, but may not present itself as canonical current state without quality metadata.

## Ranking
Exact ranking/cost formulas are implementation-specific. Learned/heuristic rankers are `HEURISTIC/STATISTICAL` mechanisms with evaluation, not universal mathematics. Scores from different rankers are not probabilities unless calibrated for that interpretation.

## Rebuild/cutover
Full rebuild and incremental update both exist. Replacement projection validates against canonical inputs before cutover; failed rebuild does not corrupt the currently serving projection.

## Verification
Full-rebuild-vs-incremental differential tests, permission leakage tests, projection version/freshness tests, corruption/rebuild fault injection, ranking evaluation/ablation and complexity/capacity measurements.
