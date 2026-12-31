# Ontology Engine

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Ontology Engine» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация operational semantic layer.
Document role: **N1** within operational Ontology transaction/query/history scope.

## Граница

Ontology — не пассивный knowledge graph. Она задаёт типизированную операционную модель объектов, свойств, связей, событий, интерфейсов, функций, действий, permissions и истории. `Ontology Engine` является единственным путём чтения и управляемой мутации этой модели.

`graph representation != Ontology authority`

## Канонические владельцы

- `Ontology Registry` владеет типами, свойствами, отношениями, интерфейсами, constraints и schema versions.
- `Canonical State Service` владеет версиями object/relationship state.
- `Ontology Engine` координирует query, subscription и transaction, но не создаёт второй store.
- Search/graph/vector/state indexes являются пересобираемыми materializations.

## Операции

### `Query`

Типизированное чтение с object/property-level policy, bitemporal/as-of constraints, consistency/freshness requirements, provenance и bounded result semantics. Query plan не имеет side effects.

### `Subscription`

Долговременная подписка на разрешённые изменения Ontology. Каждая доставка содержит cursor, policy scope и event IDs; permission повторно проверяется при доставке и resume.

### `Materialization`

Версионированное производное представление из canonical snapshot + change cursor. Оно публикуется только после equivalence/coverage validation и всегда сообщает serving version/freshness.

### `Mutation`

Типизированное предложение изменить object/property/relationship через validation, authorization, constraints и optimistic version check. LLM output не является Mutation.

### `Transaction`

Атомарная группа mutations внутри одного canonical owner и одной declared consistency boundary. Cross-owner/cross-zone операция не маскируется под ACID transaction: она использует Workflow/Action с явными partial/compensation/reconciliation states.

### `BatchMutation`

Набор mutations с declared atomicity: `ALL_OR_NOTHING` в одной границе либо `ITEM_ATOMIC_WITH_MANIFEST`. Частичный успех никогда не скрывается.

### `CDC`

Canonical change log с monotonic owner sequence, event IDs, causal parents и resume cursor. CDC — транспорт изменений, не отдельная истина.

### `Snapshot`

Адресуемая версия состояния с schema version, policy context, high-water marks и integrity manifest. Snapshot не утверждает полноту внешнего мира.

### `ObjectHistory`

Восстанавливает object state по valid-time и system-time, включая исправления, retractions и решения entity mastering.

### `SchemaEvolution`

Версионированные changes с compatibility class, migration plan, backfill policy, dual-read/write boundary при необходимости, validation и rollback/forward-recovery.

## Транзакционная семантика

Mutation pipeline:

`PROPOSED -> SCHEMA_VALIDATED -> AUTHORIZED -> CONSTRAINT_VALIDATED -> VERSION_VALIDATED -> COMMITTED | CONFLICT | REJECTED`

Authorization snapshot имеет короткий срок жизни; перед commit повторно проверяются policy version, actor/delegation state, target versions и normalized mutation hash. Stale approval не переносится на изменённый payload.

Canonical commit и публикация CDC/outbox происходят в одной локальной транзакции владельца. Доставка at-least-once; consumers deduplicate по event ID и применяют monotonic aggregate sequence.

## Разрешения

Policy применяется к:

- type и object;
- property и relationship;
- valid/system time range;
- query predicate и aggregation;
- Function/Action;
- subscription delivery;
- mutation field set;
- purpose, classification, tenant и trust zone.

Фильтрация выполняется до Context Compiler и до model invocation. Нельзя выдать запрещённое значение, а затем просить модель его игнорировать.

## Схема и совместимость

Изменение классифицируется: `BACKWARD_COMPATIBLE`, `FORWARD_COMPATIBLE`, `BREAKING`, `SEMANTIC_REINTERPRETATION`. Последний класс запрещает молчаливое переиспользование старых значений: нужна новая property/type version и явная migration lineage.

Functions, Actions, Agents, Applications, Automations и Packages декларируют диапазон совместимых ontology/schema versions. Merge `WorldBranch` блокируется при несовместимости.

## Материализации

Search/graph/state/vector views содержат `source_snapshot`, `change_cursor`, `schema_version`, `policy_partition`, `built_at`, `validated_at`, `freshness`, `coverage`. Stale или partial view не может выглядеть current/complete. При corruption происходит rebuild из canonical state; vector embeddings никогда не являются единственным источником semantics.

## Проверка

Обязательны: property-level denial; stale authorization; optimistic conflict; duplicate/out-of-order CDC; subscription after revocation; snapshot integrity; as-known-at-time replay; schema semantic reinterpretation rejection; partial batch visibility; materialization rebuild equivalence; cross-owner pseudo-transaction rejection; branch/schema compatibility.
