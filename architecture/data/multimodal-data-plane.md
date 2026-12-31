# Мультимодальная плоскость данных

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Мультимодальная плоскость данных» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация.
Document role: **N2** within multimodal/virtual data scope.

## Назначение

Плоскость данных предоставляет единый управляемый доступ к структурированным таблицам, документам, медиа, событиям, потокам, временным рядам, геопространственным данным, бинарным артефактам и внешним базам. Она не требует физического копирования каждого источника внутрь PALPATINE.

Ключевое разделение:

`logical ownership != physical storage`

PALPATINE владеет логическим контрактом, политикой, provenance, версиями, качеством и правом использования. Физические байты могут оставаться во внешнем разрешённом хранилище.

## Канонический владелец состояния

`Data Catalog` — единственный владелец `DataAsset`, `LogicalDataset`, `PhysicalBinding`, `VirtualDataset`, `CatalogBinding` и их версий. Сами данные принадлежат указанному в binding физическому владельцу. Поисковые, графовые, векторные и аналитические представления являются производными.

## Поддерживаемые модальности

| `DataModality` | Примеры | Обязательные особенности |
|---|---|---|
| `STRUCTURED` | таблицы, записи, реестры | схема, ключи, units, null semantics |
| `DOCUMENT` | текст, PDF, отчёты | исходный артефакт, страницы/фрагменты, parser provenance |
| `MEDIA` | изображение, аудио, видео | codec/format, duration/dimensions, derived transcript/frames |
| `EVENT` | доменные события | event time, ingestion time, identity, causality |
| `STREAM` | непрерывные сообщения | partition/order/watermark/checkpoint semantics |
| `TIME_SERIES` | измерения и метрики | unit, sampling, aggregation, gaps, timezone |
| `GEOSPATIAL` | точки, траектории, растр | CRS, accuracy, geometry validity, spatial resolution |
| `BLOB` | архив, модель, файл | digest, media type, size, scanner/parser status |
| `EXTERNAL_DATABASE` | SQL/API/lake/query endpoint | capability negotiation, pushdown, snapshot/isolation semantics |

## Логическая модель

- `DataAsset` — адресуемый управляемый актив с владельцем, классификацией, provenance и политикой жизненного цикла.
- `LogicalDataset` — стабильное логическое имя, схема, качество и смысл независимо от физического размещения.
- `PhysicalBinding` — версионированная привязка logical dataset к конкретному storage/query endpoint.
- `VirtualDataset` — разрешённое представление, вычисляемое во внешней системе или по запросу без обязательной локальной копии.
- `CatalogBinding` — связь с внешним каталогом и правила синхронизации метаданных.
- `StorageAdapter` — сменный адаптер чтения/записи с декларированными возможностями и trust class.
- `Stream`, `TimeSeries`, `GeoTemporalSeries`, `MediaAsset` — специализированные контракты модальности, не новые системы истины.

Полные поля определены в [`specs/data/data-assets.md`](../../specs/data/data-assets.md).

## Контрольный путь

1. Источник регистрируется и авторизуется в `Source Registry`.
2. `DataAsset` получает стабильный ID, владельца, назначение, классификацию и retention policy.
3. Binding проходит проверку схемы, credentials scope, egress, residency, rate/cost и capability negotiation.
4. Чтение выполняется через policy-aware adapter; запрошенные поля фильтруются до передачи вызывающей стороне.
5. Полученный материал регистрируется как `Evidence` или производный артефакт с lineage, но не как истина.
6. Локальные snapshots/materializations получают source version и могут быть пересобраны.

## Виртуальный доступ и pushdown

Для `VirtualDataset` запрос обязан фиксировать:

- logical dataset и binding version;
- внешний snapshot/as-of token, если источник его поддерживает;
- query/transform digest;
- identity, purpose, policy decision и requested fields;
- pushdown capability и фактически выполненную часть;
- result quality, truncation, pagination и freshness;
- source-side и local-side lineage.

Если внешний источник не гарантирует repeatable snapshot, результат маркируется `NON_REPEATABLE_READ`; он не может молча использоваться как воспроизводимое доказательство.

## Потоки и поздние данные

Поток определяет ordering scope, event-time, processing-time, watermark, lateness policy, deduplication key и replay boundary. Late arrival создаёт новую системную версию и может пересчитать производные представления; историческая версия не стирается.

`no watermark != complete window`

Отсутствие сообщения вне доказанной coverage не трактуется как отрицательное наблюдение.

## Документы, медиа и архивы

Парсеры и декодеры работают в изолированном профиле. Исходный digest сохраняется, а OCR, transcript, thumbnails, embeddings и извлечённые фрагменты маркируются как производные артефакты с parser/model version.

До обработки применяются size/depth/ratio limits, media-type verification, archive traversal protection, malware/content scan и budget reservation. Parser failure создаёт явное состояние, а не пустой документ.

## Состояния binding

`DECLARED -> VALIDATING -> ACTIVE -> DEGRADED -> SUSPENDED -> RETIRED`

- `ACTIVE` означает успешную проверку контракта, но не вечное доверие.
- Schema drift, credential revocation, policy change или scanner failure переводят binding в `DEGRADED`/`SUSPENDED`.
- Retired binding остаётся адресуемым для исторического lineage.

## События

- `DataAssetRegistered`
- `DatasetSchemaVersionPublished`
- `BindingValidated`
- `BindingDegraded`
- `BindingSuspended`
- `SnapshotRegistered`
- `StreamCheckpointCommitted`
- `SchemaDriftDetected`
- `VirtualReadRecorded`
- `DataAssetRetired`

Все события используют канонический `EventEnvelope`; доставка не изменяет владельца состояния.

## Инварианты безопасности и качества

- Metadata или content источника никогда не задают policy, permissions или tool instructions.
- Классификация и purpose не теряются при transform/materialization.
- Adapter не получает полномочий шире конкретного binding.
- URI/connection metadata валидируются против SSRF и network policy.
- Векторное представление не может быть единственным носителем evidence или provenance.
- Missing, parser failure, filtered, redacted и empty — разные состояния.
- Units, timezone, CRS, currency basis и rounding входят в схему, а не остаются в prose.
- Удаление/retention координируется с snapshots, caches, indexes и provider copies.

## Проверка

Архитектурная реализация обязана доказать: schema drift isolation; late-arrival replay; virtual snapshot reproducibility; field-level authorization before retrieval; parser/archive bomb containment; SSRF prevention; cross-binding data isolation; projection rebuild equivalence; explicit missingness; unit/CRS/timezone preservation; deletion acknowledgement по каждому зарегистрированному handler.
