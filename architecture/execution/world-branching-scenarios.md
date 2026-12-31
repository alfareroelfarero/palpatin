# Глобальное ветвление и сценарное состояние

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Глобальное ветвление и сценарное состояние» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация.
Document role: **N2** within WorldBranch/Scenario semantics.

## Два разных механизма

PALPATINE не смешивает разработку платформы с моделированием альтернативного мира.

| Механизм | Что ветвится | Назначение | Production authority по умолчанию |
|---|---|---|---|
| `WorldBranch` | определения, схемы, transforms, actions, agents, automations, apps, packages | безопасно подготовить согласованное изменение платформы | отсутствует |
| `ScenarioState` | альтернативное operational state | сравнить интервенции/состояния без подмены наблюдаемого мира | отсутствует всегда |

`Scenario != Prediction`. Scenario — изолированная версия состояния. Prediction — калибруемое утверждение о вероятном будущем. Counterfactual result — SimulationArtifact, а не Observation.

## `WorldBranch`

Одна branch может атомарно описывать согласованный change set:

- data schema и bindings;
- transforms/functions;
- Ontology schema;
- Action definitions;
- Agent/Model/Tool configuration;
- Procedure;
- Workflow/Automation;
- Application configuration;
- SolutionPackage/installation overlay;
- policy references, но не protected roots без отдельного governance path.

Branch хранит `base_commit`, immutable resource versions и overlay. Никакой branch не является второй mutable копией canonical state.

## Операции branch

- `fork` — создаёт branch от immutable base commit.
- `diff` — семантическая разница по типам ресурсов, зависимостям, permissions, threats и verification.
- `rebase` — переносит overlay на новый base с повторной validation.
- `conflict` — фиксирует несовместимые schema/behavior/policy/dependency changes.
- `review` — подписывает конкретный immutable branch head и verification evidence.
- `merge` — создаёт governed `MergeProposal`; прямой write в active definitions запрещён.
- `rollback` — публикует новый change set к known-good version; audit/history не стираются.

## Состояния `WorldBranch`

`DRAFT -> VALIDATING -> READY_FOR_REVIEW -> APPROVED -> MERGING -> MERGED`

Альтернативы: `CONFLICTED`, `REJECTED`, `ABANDONED`, `SUPERSEDED`.

Approval привязан к branch head digest, base commit, dependency lock, policy version, verification manifest и expiry. Любой rebase или изменение head делает approval stale.

## Merge gate

Merge возможен только если:

1. base ancestry и branch head подтверждены;
2. schema/type compatibility доказана;
3. dependency/package resolution детерминирован;
4. permission diff и blast radius просмотрены;
5. Action/Automation side-effect changes отдельно классифицированы;
6. migrations имеют rollback или forward-recovery;
7. threat model и verification matrix обновлены;
8. required independent approvals относятся к текущему digest;
9. active Workflows/Actions совместимы с cutover;
10. deployment proposal создаётся отдельно.

Merge branch не исполняет external effects. Он публикует versioned definitions; activation выполняет Deployment lifecycle.

## `ScenarioState`

Scenario форкается от адресуемого `WorldStateSnapshot` и содержит альтернативные state deltas, interventions, assumptions и simulated events. Scenario query всегда возвращает `scenario_id`, base snapshot и epistemic class.

Жизненный цикл:

`CREATED -> READY -> RUNNING -> PAUSED -> COMPLETED | INVALIDATED | ABANDONED`

Scenario может:

- применять simulated Actions к изолированному state;
- создавать несколько competing branches;
- сравнивать outcomes/constraints;
- фиксировать sensitivity и disagreement;
- порождать `DecisionProposal` или `ObservationRequest`.

Scenario не может:

- записывать Observation/Evidence как будто они произошли;
- вызывать production tool/Action endpoint;
- наследовать production credentials;
- автоматически merge state delta в canonical world;
- скрывать assumptions или unsupported variables.

## Из Scenario в реальное решение

Допустимый путь:

`ScenarioResult -> reviewed DecisionProposal -> fresh Evidence/BeliefState -> current authorization/preconditions -> governed Action`

На каждом переходе выполняется revalidation. Scenario result сам по себе недостаточен для high-impact Action.

## Isolation

Branch/scenario IDs входят в storage partition, cache key, query scope, trace и tool policy. Отсутствующий branch scope не означает default production scope. В runtime действует fail-closed: scenario tools используют simulation adapters и synthetic receipts.

## Проверка

Обязательны: stale-base rebase; semantic conflict; stale review; cross-branch cache leak; branch side-effect attempt; scenario credential leak; simulated event mislabeled as observed; cross-scenario contamination; production merge without gate; package/schema incompatibility; rollback history preservation; scenario-to-action forced revalidation.
