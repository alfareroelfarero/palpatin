# Плоскость вычислений

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Плоскость вычислений» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация.
Document role: **N2** within compute admission/placement/job/artifact scope.

## Назначение

Плоскость вычислений отделяет семантику `Function` от места и способа её выполнения. PALPATINE определяет contract, identity, policy, lineage, budget и acceptance; физический backend остаётся сменным.

`Function != ComputeRuntime != ComputeJob`

## Канонический владелец состояния

`Compute Control Plane` владеет `ComputeCapability`, `ComputeRuntime`, `ComputeProfile`, `ComputeJob`, admission/reservation и reported state. `Artifact Registry` владеет `ComputeArtifact`. Backend владеет только наблюдаемым исполнением и не может самостоятельно объявить результат каноническим.

**Review candidate UO-063:** job admission and reservation references specialize the owner and recovery rule in [ResourceBudget Ledger](resource-budget-ledger.md). The Compute Control Plane does not own the canonical budget balance or reservations; no assumed distributed atomic transaction.

## Логические объекты

- `ComputeCapability` — тип вычисления и требования к входам/выходам.
- `ComputeRuntime` — зарегистрированный сменный backend с identity и attestation.
- `ComputeProfile` — ограничения CPU/GPU/memory/time/network/data locality.
- `ComputeJob` — конкретный versioned запуск с frozen inputs, policy и budget.
- `ComputeArtifact` — immutable output/checkpoint/log bundle по digest.
- `ComputePolicy` — допустимые runtime, data classes, egress и side effects.
- `ComputePlacement` — решение о размещении и его основания.

Поля контрактов определены в [`specs/control/compute-workload.md`](../../specs/control/compute-workload.md).

## Поддерживаемые execution classes

| Класс | Назначение | Ключевой контракт |
|---|---|---|
| `LOCAL` | компактный runtime | process isolation и hard budget |
| `INTERACTIVE` | низкая задержка | deadline, cancellation, bounded result |
| `BATCH` | длительное воспроизводимое задание | checkpoint, retry, immutable inputs |
| `STREAMING` | непрерывная обработка | watermark/checkpoint/exact logical effect |
| `CONTAINERIZED` | изолированный workload | image digest, runtime identity, network policy |
| `REMOTE` | внешний разрешённый compute | attestation, `EFFECT_UNKNOWN`/reconciliation semantics |
| `PUSHDOWN` | вычисление у владельца данных | capability negotiation, query digest, result receipt |

PALPATINE не проектирует собственный оркестратор контейнеров. Контракт может быть реализован локальным worker, batch service, контейнерной платформой или разрешённым внешним движком.

## Admission и placement

До запуска выполняются:

1. schema/type validation;
2. identity, purpose и policy evaluation;
3. classification/data-locality/egress check;
4. runtime capability + attestation check;
5. atomic budget reservation;
6. dependency/artifact digest resolution;
7. placement decision;
8. immutable `ComputeJob` commit;
9. dispatch.

Параллельные jobs не могут превысить budget через race: reservation выполняется canonical owner до dispatch.

## Состояния job

`SUBMITTED -> VALIDATING -> ADMITTED -> PLACED -> DISPATCHED -> RUNNING -> SUCCEEDED | FAILED | CANCELLED | EFFECT_UNKNOWN`

Дополнительные состояния: `CHECKPOINTING`, `PAUSED`, `RECONCILING`, `TIMED_OUT`.

Timeout локального ожидания не доказывает остановку remote runtime. Пока статус не подтверждён, состояние `EFFECT_UNKNOWN`; повторный запуск разрешён только при доказанной идемпотентности или новом независимом job с явным duplicate-risk decision.

## Детерминизм и воспроизводимость

Job фиксирует input refs/versions, function version, runtime digest, environment/artifact digests, seeds где применимо, locale/timezone, precision mode и dependency manifest. Недетерминированное вычисление обязано объявить источник недетерминизма и acceptance method.

Результат не становится Evidence или canonical mutation автоматически. Он входит как typed artifact/Observation и проходит соответствующий promotion path.

## Side effects

Compute по умолчанию `PURE_OR_DECLARED_OUTPUT`. Network, filesystem, secret access и внешние side effects выдаются как отдельные capabilities. Последствия вне artifact store проходят `Action` protocol; скрытая мутация из Function запрещена.

## Failure и recovery

- Checkpoint адресуется digest и input lineage.
- Retry создаёт новый attempt под тем же logical job, не переписывая историю.
- Backend loss не теряет canonical job state.
- Orphaned workload обнаруживается через lease/heartbeat и reconciler.
- Partial artifact не публикуется как completed result.
- Provider outage активирует допустимый degraded runtime или typed abstention, но не ослабляет policy.

## Проверка

Обязательны: atomic budget race; placement/classification denial; runtime attestation failure; immutable input replay; cancellation ambiguity; remote timeout reconciliation; checkpoint resume; artifact substitution; dependency confusion; network/filesystem escape; hidden side-effect detection; provider outage; precision/unit reproducibility.
