# Платформенная плоскость

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `NAV` |
| Статус | NAVIGATION — индекс канонического корпуса |
| Что | Индексирует и делает достижимым канонический корпус вокруг темы «Платформенная плоскость»; сам не создаёт runtime semantics. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает orphan-документы, stale paths и неявный порядок чтения. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **NAV — индекс Developer/Application/Product/Commercial plane**; runtime semantics принадлежат связанным N2 documents и specs.

## Что, как и зачем

Этот каталог определяет расширяемость PALPATINE поверх канонических данных, Ontology, policy и execution contracts.

Плоскость работает через одну Canonical Type System: из неё выводятся schemas, generated clients, SDK/CLI, application/package metadata и compatibility fixtures. Это нужно, чтобы reusable applications и commercial offerings не создавали отдельные трактовки identity, time, policy, uncertainty или Action semantics.

- [Developer, Application and Product](developer-application-product.md) — canonical type system, API/SDK, приложения, reusable packages и installation lifecycle.
- [Commercial Readiness](commercial-readiness.md) — product profiles, deployment modes, metering, SLO, pilot и release gates.

Платформенная плоскость не создаёт параллельную authority: generated clients, UI, applications и packages вызывают те же policy-aware Query, Mutation, Action, Workflow и Automation contracts.
