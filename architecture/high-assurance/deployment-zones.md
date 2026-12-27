# High-Assurance Trust Zones

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «High-Assurance Trust Zones»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: обязательный контроль для deployment-профилей с повышенными требованиями к приватности, критичности, изоляции или регулированию.

## Принцип

PALPATINE не использует один плоский trust domain. Разные категории данных и процессов получают разные правила доступа, хранения, model egress и действий.

Classification прикрепляется к resources, Evidence, properties, sessions, tools, actions и traces. Session видит только пересечение actor rights, purpose, zone, project и policy.

## Zone O — OPEN

Для публичных и низкорисковых данных.

- external LLM разрешён по policy;
- context minimization и provenance обязательны;
- secrets и non-public identifiers удаляются до egress;
- multi-provider fallback допустим.

## Zone R — RESTRICTED / INTERNAL

Для внутренних, персональных или регулируемых данных.

- external-model use только по явной policy;
- canonical storage остаётся в контролируемом deployment-контуре;
- self-hosted/controlled inference должен быть поддержан архитектурно;
- property-level classification, purpose binding, DLP/redaction, retention и audit обязательны.

## Zone C — CRITICAL

Для operational state и данных, где ошибка integrity/availability может иметь высокий ущерб.

- внешний model provider не является обязательной зависимостью critical path;
- agent advisory/read-only по умолчанию;
- действия требуют deterministic validation, strong authorization и explicit operational ownership;
- manual operating mode и независимый incident/recovery path обязательны.

## Zone S — ISOLATED

Для данных и процессов, которые допускаются только внутри отдельно утверждённого изолированного environment.

- никакого внешнего model egress без explicit deployment approval;
- no implicit bridge к другим зонам;
- telemetry, support, analytics и update channels подчиняются отдельной policy;
- classification не понижается автоматически моделью.

## Cross-zone exchange

Межзоновый перенос — first-class `TransferRequest`, а не обычный query.

```text
source object/evidence
 -> classify requested fields
 -> resolve destination zone
 -> purpose / policy check
 -> minimize / redact / aggregate
 -> approval when required
 -> immutable transfer manifest
 -> transfer approved representation
 -> destination validation
 -> bilateral lineage
```

## Model egress matrix

| Zone | External LLM | Controlled/self-hosted LLM | Deterministic/query mode |
|---|---|---|---|
| O | разрешён по policy | разрешён | fallback |
| R | explicit approval | предпочтителен | обязательный fallback |
| C | не critical-path dependency | после security qualification | обязателен |
| S | только по explicit approval | внутри approved environment | обязателен |

## Data-plane rules

- Canonical state должен иметь controlled storage option.
- Identity, authorization policy, audit lineage и signing keys не делегируются исключительно внешнему SaaS.
- Каждый data product раскрывает owner, source, classification, retention, freshness и integrity state.
- Публичность отдельных записей не означает безопасность их неограниченного агрегирования.
- Derived claims наследуют наиболее строгие релевантные ограничения источников до explicit policy decision.
- Model output не меняет classification самостоятельно.

## Failure behavior

Потеря внешней связности уменьшает capability, но не correctness. Restricted/Critical/Isolated зоны сохраняют canonical queries, operational state, deterministic functions, audit, manual workflows и recovery operations.
