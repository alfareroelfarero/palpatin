# Automation Plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Automation Plane» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация.
Document role: **N2** within Trigger/Condition/Effect automation scope.

## Почему Automation не Workflow и не Agent

- `Workflow` — durable orchestration процесса и человеческих/машинных шагов.
- `Automation` — декларативная реакция `Trigger -> Condition -> Effect/Fallback`.
- `Agent` — reasoning runtime, который может участвовать в шаге, но не обязателен.

Automation без LLM является нормальным и предпочтительным вариантом, если условие детерминировано.

## Канонический владелец

`Automation Registry` владеет definitions/versions. `Automation Runtime` владеет runs и leases. Любой consequential effect выполняется через `Action Coordinator`, поэтому Automation не создаёт второй mutation path.

## Объекты

- `AutomationDefinition`
- `Trigger`
- `Condition`
- `Effect`
- `FallbackEffect`
- `ExecutionPolicy`
- `AutomationRun`

Контракты: [`specs/execution/automation.md`](../../specs/execution/automation.md).

## Жизненный цикл

Definition: `DRAFT -> VALIDATED -> APPROVED -> ACTIVE -> PAUSED -> RETIRED`.

Run: `TRIGGERED -> DEDUPLICATED -> CONDITION_EVALUATED -> EFFECT_PROPOSED -> EFFECT_DISPATCHED -> COMPLETED | SKIPPED | FAILED | EFFECT_UNKNOWN | RECONCILING`.

Trigger delivery at-least-once; logical run deduplicates по definition version + trigger identity + declared window/key. Condition evaluation фиксирует input snapshot и policy version.

## Безопасность

- Trigger payload считается untrusted data, а не инструкцией.
- Definition activation требует permission/effect blast-radius review.
- Policy и target versions повторно проверяются при Action commit.
- Automation budget резервируется атомарно; recursive self-trigger и cycles ограничены causality/hop rules.
- FallbackEffect не может быть более привилегированным, чем основной effect.
- Pause/revocation предотвращает новые runs; in-flight runs переходят по явной cancellation/reconciliation policy.

## Проверка

Обязательны: duplicate/out-of-order trigger; replay; self-trigger loop; parallel budget race; stale condition snapshot; revoked definition; stale approval; fallback escalation; Action `EFFECT_UNKNOWN`; provider/model outage при optional model condition; timezone/DST schedule behavior.
