# ADR 0006 — Temporal-Epistemic Kernel

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0006 — Temporal-Epistemic Kernel», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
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
PALPATINE promotes time, evidence type, contradiction and uncertainty into the canonical world-model substrate.

Every material belief-bearing object distinguishes:
- `valid_time` — when a statement applies in the modeled world;
- `system_time` — when PALPATINE stored/revised/retired that belief state;
- source/provenance and observation process;
- Observation vs Claim vs Hypothesis vs Prediction;
- four-valued logical support (`positive`, `negative`, `BOTH`, `UNKNOWN`);
- probabilistic/credal state only when an explicit inference model justifies it;
- heuristic/model scores only under their own labeled type;
- contradiction/supersession links.

## Invariant
`Evidence != Observation != Claim != Hypothesis != Prediction != Decision != Action != Outcome`.

No LLM output silently crosses these boundaries. No generic `confidence` scalar may substitute for logical state, probability/credal uncertainty, provenance quality or calibration.

## Consequence
Historical reconstruction can answer both `what is believed now?` and `what could an authorized actor have known at time T?` without future-knowledge leakage or history rewriting.
