# 15 — Feedback Loops

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «15 — Feedback Loops» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical architectural feedback model**.

PALPATINE preserves five feedback loops while separating temporal feedback from causal attribution.

## 1. World-state loop

`source observation -> evidence -> ontology/belief -> decision/action -> world continues/changes -> new observation`

This is the central operational loop. The sequence does not by itself prove that the Action caused the later observation.

## 2. Decision loop

`task -> context -> reasoning/tools -> proposal/action -> outcome observation -> evaluation -> next decision context`

Observed outcome may update predictive/procedural evidence. Causal learning requires a separately identified causal design.

## 3. Data-quality loop

`conflict/anomaly -> review/resolution -> new claim/entity-mastering version -> rematerialization -> better retrieval`

Corrections preserve previous state and provenance.

## 4. Process loop

`event -> workflow -> agent/function/action/human -> process state -> next event/condition`

Process causality inside the workflow state machine is distinct from causal claims about the external world.

## 5. Assurance loop

`trace/prediction/outcome -> evaluation -> candidate policy/config/model/tool/procedure change -> independent validation -> new version -> future executions`

Repeated optimization over the same evaluation evidence is selection-biased; promotion must follow the evaluation design defined by assurance policy.

## Key properties

- Feedback never overwrites historical Evidence, Prediction or execution history.
- Improvement creates new versions while preserving provenance.
- Temporal succession `Action -> Outcome` is not stored as causal effect without identification assumptions.
- Associations learned from feedback remain labeled associational unless causal evidence supports promotion.
- Permissions and protected roots cannot expand through the feedback loop.
