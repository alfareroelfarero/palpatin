# World-State Quality: Freshness, Coverage and Epistemic Support

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «World-State Quality: Freshness, Coverage and Epistemic Support» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical requirement** caused by PALPATINE's dependence on incomplete, delayed and heterogeneous external data.

The mathematical baseline is defined in [`formal-mathematical-foundations.md`](formal-mathematical-foundations.md).

## Problem

PALPATINE cannot possess complete real-time world state. Sources differ in authority, observation process, latency, coverage, granularity, dependence and reliability. The world model must expose these limitations rather than compress them into unexplained confidence.

## Canonical quality object

World-state quality is a vector, not a universal scalar:

`Q_W = (coverage, freshness, provenance_completeness, source_model_quality, dependence_uncertainty, contradiction_state, calibration_support, drift_state)`.

A deployment MAY define a task-specific projection:

`q_task = g_task(Q_W)`

but `g_task` MUST be versioned and declare its domain, thresholds/weights, units, intended decision use and validation evidence. Scores produced by different policies are not comparable by default.

## Required metadata

Important Evidence/Claim/property projections should be able to reference:

- `event_at` where known;
- `observed_at` — when the source observed/recorded the fact/event;
- `retrieved_at` — when PALPATINE acquired it;
- `accepted_at` for derived canonical projections where relevant;
- `valid_from` / `valid_to` where known;
- source and observation-model identifiers;
- freshness state;
- coverage scope / detection assumptions;
- provenance completeness;
- dependence/lineage information;
- logical information state: supported true, supported false, BOTH, or UNKNOWN;
- probabilistic/credal support when an explicit inference model exists;
- supporting and contradicting Evidence references;
- drift/calibration metadata when relevant.

## Negative evidence rule

Missing evidence is not negative evidence by default. Non-observation may update belief only when a declared observation/coverage model makes absence informative, including relevant sensitivity, false-positive and missingness/censoring assumptions.

## Query behavior

A query result must not silently present stale, contradictory or weakly covered state as current certainty. Callers should be able to require freshness/coverage/provenance constraints or receive the quality vector and policy version with the result.

## Agent behavior

The Context Compiler should prefer appropriate primary/recent evidence, preserve provenance diversity and expose material disagreement. The LLM must not infer certainty from missing metadata or count copied downstream reports as independent corroboration.

## Refresh strategy

Sources support one or more modes:

- on-demand fetch;
- scheduled polling;
- incremental/CDC/event update where authorized;
- manual/user upload.

Refresh frequency is an operational decision based on decision value, latency needs, cost, source constraints and policy. High-cost or low-value sources need not be collected continuously.

## Unknown and contradiction are first-class

If evidence is missing or outside justified coverage, canonical state remains `UNKNOWN` rather than a guessed value.

If credible positive and negative support coexist, PALPATINE preserves the contradiction state instead of collapsing it into a single winner solely because one side has a larger opaque score.
