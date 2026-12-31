# Retrieval and Context Compilation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Retrieval and Context Compilation» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED PALPATINE retrieval/context contract**.

## Responsibility
Construct a bounded, permission-safe, epistemically typed world-state slice for one reasoning step while preserving provenance and material uncertainty.

## Inputs
Actor/authorization/purpose, task, AgentVersion, session state, ontology objects/links, Evidence/Claims, Function/tool observations, process state, `WorldStateQuality`, provider/context constraints and `ResourceBudget`.

## Candidate generation
Baseline works without embeddings: exact lookup, structured filters, typed graph neighborhood, lexical/full-text and explicit function retrieval. Semantic/vector retrieval is optional candidate generation.

## Pipeline
`task -> candidates -> authority/purpose filter -> temporal/Q_W constraints -> provenance/dependence enrichment -> epistemic-type/contradiction preservation -> deduplication -> ranking -> bounded packing -> immutable ContextSnapshot`.

There is no generic `confidence check`. The compiler handles separately: logical support (`BOTH/UNKNOWN`), posterior/credal uncertainty where modeled, provenance/dependence, freshness/coverage/drift, and heuristic retrieval scores.

## Context selection model
Context packing is a constrained selection problem. Let candidate set be `C`, hard token/size budget `B_ctx`, and mandatory evidence/coverage constraints `H`. A selected set `S subseteq C` must satisfy `Cost(S)<=B_ctx` and `H(S)=true`.

The optimization objective is deployment/task-specific. Knapsack/submodular or learned heuristics may be used only when their assumptions apply. Any heuristic utility/reranker is versioned, ablation-tested and not mislabeled as probability or VOI.

## Reproducibility
A `ContextSnapshot` is immutable/versioned and contains canonical references plus enough retained/reconstructable content identity for its declared replay level. A hash without retrievable/reconstructable content does not by itself guarantee replay.

## Quality behavior
Stale/weakly covered state is not presented as current certainty. Material contradictions, UNKNOWN and provenance dependence are preserved when decision-relevant. Summaries retain source references and epistemic type.

## Lifetime
Per-turn context, session-attached context and activated tool definitions are working state, distinct from durable world/decision memory.

## Verification
Permission/non-interference tests, retrieval recall/precision and omission tests, provenance/epistemic preservation, replay tests, context contamination/adversarial tests, heuristic ablation and token/latency complexity measurements.
