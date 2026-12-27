# ADR 0010 — Selective Foresight

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0010 — Selective Foresight», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: ACCEPTED AS GUARDED RESEARCH CAPABILITY.

## Decision
Counterfactual/world-model simulation is not canonical truth and is never mandatory for v1 execution.

Any simulation path is mediated by `ForesightGovernor`:
`Hypothesis -> SimulationRequest -> rollout(s) -> calibration/sensitivity/consistency checks -> PredictionCandidate -> ACCEPT_FOR_ANALYSIS / REJECT / ABSTAIN`.

## Hard rules
- simulated state never overwrites observed state or satisfies observed-Evidence type requirements;
- Prediction uncertainty/calibration is separate from Claim epistemic support;
- broad posterior/credal uncertainty, poor calibration support, strong rollout disagreement, sensitivity failure or relevant distribution shift can force abstention;
- high-impact real Actions cannot be justified solely by simulated outcomes;
- simulator/model identity, version, assumptions and intervention semantics are recorded;
- predictions are later evaluated with proper scoring/calibration methods where probabilistic;
- causal interpretation requires identified causal assumptions/design, not merely a plausible simulation.

## Consequence
PALPATINE can use counterfactual analysis without turning model imagination or an opaque confidence score into world state.
