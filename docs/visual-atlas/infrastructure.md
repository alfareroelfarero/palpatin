# Infrastructure and delivery / Инфраструктура и доставка

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## I01

### Software delivery is not a business action / Доставка ПО не равна бизнес-действию

Plans and observed deployment state are documented; rollback internals and universal target version are not established.

Планы и наблюдаемое состояние документированы; внутренняя реализация отката и единая целевая версия не установлены.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/I01-dark.svg">
  <img src="atlas_light_dark/I01.svg" width="100%" alt="I01. Software delivery is not a business action. Plans and observed deployment state are documented; rollback internals and universal target version are not established. Text labels encode knowledge kind, origin and review status. I01. Доставка ПО не равна бизнес-действию. Планы и наблюдаемое состояние документированы; внутренняя реализация отката и единая целевая версия не установлены. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/I01.svg) · [SVG dark](atlas_light_dark/I01-dark.svg) · [Editable data](atlas_sources/I01.json)

**Scope / границы:** Civilian software-release concepts. Public O-004 describes a contract, not actual internal topology; O-074 and O-078 remain proposed source observations. PALPATINE lifecycle is independent.

**Text transcript / текстовая версия**

- **Release inputs / Входы релиза** — Catalog and environment constraints / Каталог и ограничения среды. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [S-052](../../evidence/source-index.json), [O-004](../EVIDENCE_MAP.md#o-004), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Hub plan / План Hub** — Select admissible plan / Выбор допустимого плана. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [S-052](../../evidence/source-index.json), [O-004](../EVIDENCE_MAP.md#o-004).
- **Spoke / Spoke** — Execute plan; report state / Выполнить план; сообщить состояние. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [S-052](../../evidence/source-index.json), [O-004](../EVIDENCE_MAP.md#o-004).
- **Release boundary / Граница релиза** — Dev/test/prod; supported branches / Dev/test/prod; поддерживаемые ветки. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [S-088](../../evidence/source-index.json), [O-074](../EVIDENCE_MAP.md#o-074), [S-092](../../evidence/source-index.json), [O-078](../EVIDENCE_MAP.md#o-078), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Rollback internals / Детали отката** — Artifact store and transaction unknown / Хранилище артефактов и транзакция неизвестны. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-10](../../reconstruction/UNKNOWNS.md#u-10--artifact-store-and-rollback), [C-019](../EVIDENCE_MAP.md#c-019), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Our release rules / Наши правила релиза** — New governed rollback decision / Откат — новое управляемое решение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [deployment-lifecycle.md](../../architecture/control/deployment-lifecycle.md), [deployment-manifest.md](../../specs/control/deployment-manifest.md).

**Directed relationships / направленные связи (not actual network calls):**

- Release inputs → Hub plan: Constraints / Ограничения. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json).
- Hub plan → Spoke: Plan / План. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json).
- Spoke → Hub plan: Reported state / Состояние. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json).
- Release boundary → Release inputs: Release versions / Версии релиза. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Context: [O-074](../EVIDENCE_MAP.md#o-074), [O-078](../EVIDENCE_MAP.md#o-078), [S-088](../../evidence/source-index.json), [S-092](../../evidence/source-index.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## I02

### Public tools are not runtime topology / Публичные инструменты не равны топологии

Pinned libraries and live API documentation identify interfaces, not an installed vendor dependency graph.

Закреплённые версии библиотек и актуальная документация API описывают интерфейсы, а не граф внутренних зависимостей.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/I02-dark.svg">
  <img src="atlas_light_dark/I02.svg" width="100%" alt="I02. Public tools are not runtime topology. Pinned libraries and live API documentation identify interfaces, not an installed vendor dependency graph. Text labels encode knowledge kind, origin and review status. I02. Публичные инструменты не равны топологии. Закреплённые версии библиотек и актуальная документация API описывают интерфейсы, а не граф внутренних зависимостей. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/I02.svg) · [SVG dark](atlas_light_dark/I02-dark.svg) · [Editable data](atlas_sources/I02.json)

**Scope / границы:** Civillian public transport and development tooling only. O-095, O-110, O-111 remain proposed records; no connected instance or deployment adoption inferred.

**Text transcript / текстовая версия**

- **Conjure / Conjure** — Published API definition and generators / Публичное описание API и генераторы. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-110](../EVIDENCE_MAP.md#o-110), [S-127](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Dialogue / Dialogue** — Published HTTP RPC client library / Публичная клиентская библиотека HTTP RPC. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-111](../EVIDENCE_MAP.md#o-111), [S-128](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Subscription contract / Контракт подписки** — Requests, acknowledgments, updates / Запросы, подтверждения, изменения. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-095](../EVIDENCE_MAP.md#o-095), [S-110](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Runtime adoption / Внедрение в runtime** — No verified concrete dependency / Конкретная зависимость не установлена. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-08](../../reconstruction/UNKNOWNS.md#u-08--internal-event-topology), [C-012](../EVIDENCE_MAP.md#c-012), [C-014](../EVIDENCE_MAP.md#c-014), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## I03

### Synchronization leaves merge open / Синхронизация не определяет слияние

Cross-enrollment peering and optional offline sync have different scopes. Neither establishes the conflict-resolution algorithm.

Межсредовой обмен и опциональная автономная синхронизация имеют разную область. Они не устанавливают алгоритм разрешения конфликтов.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/I03-dark.svg">
  <img src="atlas_light_dark/I03.svg" width="100%" alt="I03. Synchronization leaves merge open. Cross-enrollment peering and optional offline sync have different scopes. Neither establishes the conflict-resolution algorithm. Text labels encode knowledge kind, origin and review status. I03. Синхронизация не определяет слияние. Межсредовой обмен и опциональная автономная синхронизация имеют разную область. Они не устанавливают алгоритм разрешения конфликтов. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/I03.svg) · [SVG dark](atlas_light_dark/I03-dark.svg) · [Editable data](atlas_sources/I03.json)

**Scope / границы:** Documented civilian object references and offline PWA concepts; O-005 is a reviewed public contract, O-073 proposed. No actual network, merge algorithm, universal consistency, or real transaction.

**Text transcript / текстовая версия**

- **Peering / Межсредовой обмен** — Object/link mappings across enrollments / Соответствие объектов/связей между средами. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-005](../EVIDENCE_MAP.md#o-005), [S-113](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Offline subset / Автономное подмножество** — Configured local sync and reconnect / Настраиваемая локальная синхронизация. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-073](../EVIDENCE_MAP.md#o-073), [S-087](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Alternative explanations / Альтернативные версии** — Candidate offline control loop / Гипотеза автономного контура. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-020](../EVIDENCE_MAP.md#c-020), [O-073](../EVIDENCE_MAP.md#o-073), [CLAIMS.json](../../reconstruction/CLAIMS.json), [S-087](../../evidence/source-index.json).
- **Merge policy / Политика слияния** — Conflict resolution not established / Разрешение конфликтов не установлено. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-09](../../reconstruction/UNKNOWNS.md#u-09--edgelocal-merge), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## I04

### Concurrency is not a cost cap / Лимит параллельности не равен лимиту затрат

Documented usage and queues describe allocation constraints, not private optimizer, scheduler or a measured spend guarantee.

Документированные учёт использования и очереди задают ограничения, а не внутренний оптимизатор, планировщик или измеренную гарантию затрат.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/I04-dark.svg">
  <img src="atlas_light_dark/I04.svg" width="100%" alt="I04. Concurrency is not a cost cap. Documented usage and queues describe allocation constraints, not private optimizer, scheduler or a measured spend guarantee. Text labels encode knowledge kind, origin and review status. I04. Лимит параллельности не равен лимиту затрат. Документированные учёт использования и очереди задают ограничения, а не внутренний оптимизатор, планировщик или измеренную гарантию затрат. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/I04.svg) · [SVG dark](atlas_light_dark/I04-dark.svg) · [Editable data](atlas_sources/I04.json)

**Scope / границы:** Current vendor-authored proposed descriptions and separate independent resource-budget ledger. No performance numbers, production costs, or optimizer implementation asserted.

**Text transcript / текстовая версия**

- **Usage attribution / Учёт использования** — Project and usage-account hierarchy / Иерархия проектов и учётных записей. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-102](../EVIDENCE_MAP.md#o-102), [S-118](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Resource queues / Очереди ресурсов** — Bound concurrent use for scoped jobs / Ограничение параллельности в заданной области. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-103](../EVIDENCE_MAP.md#o-103), [S-119](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Compute accounting / Учёт вычислений** — Use and minimum overhead concepts / Использование и минимальные накладные расходы. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-092](../EVIDENCE_MAP.md#o-092), [S-107](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Private optimizer / Внутренний оптимизатор** — Statistics and caches unresolved / Статистика и кэши не установлены. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-03](../../reconstruction/UNKNOWNS.md#u-03--optimizer-statistics-and-caches), [C-010](../EVIDENCE_MAP.md#c-010), [C-011](../EVIDENCE_MAP.md#c-011), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Our budget ledger / Наш журнал бюджета** — Distinct capacity and cost dimensions / Раздельный учёт мощности и затрат. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [resource-budget-ledger.md](../../architecture/control/resource-budget-ledger.md), [resource-budget.md](../../specs/execution/resource-budget.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
