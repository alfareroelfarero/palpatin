# Model Gateway

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Model Gateway» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED PALPATINE model boundary**.

## Principle
External model providers are replaceable stochastic/nondeterministic capabilities, not owners of PALPATINE state, identity, policy or memory.

## Interface
A ModelProfile declares provider/model identity, context/output limits, supported modalities/tool-call schema, data-egress eligibility, measured availability/latency/cost metadata and task-specific evaluation/calibration artifacts where available.

## Invocation
`Agent Runtime -> Model Gateway -> eligibility/policy -> provider adapter -> typed provider result -> parser/validation -> Agent Runtime`.

Provider output is never canonical Evidence or Action merely because the API call succeeded. Model-reported confidence/logprobs, if exposed, remain model-specific probabilistic/scores with their own calibration status.

## Routing
Routing uses only policy-eligible profiles and follows `model-routing-degraded-mode.md`. Learned/heuristic routing is evaluated as such and cannot expand data/action authority.

## Failure isolation
Timeout/rate limit/provider outage/content-filter response/schema failure are typed. Retry/fallback is bounded and recorded. Provider-side memory is not required for continuity.

## Reproducibility
Record provider/model version or stable identity when available, request/context identity, relevant parameters/config, output/artifact identity and provider nondeterminism limitations. Exact output replay is not promised when provider nondeterminism cannot be controlled.

## Verification
Contract/schema tests, provider-substitution tests, policy/egress tests, outage/rate-limit fault injection and checks that no provider output can directly mutate canonical state.
