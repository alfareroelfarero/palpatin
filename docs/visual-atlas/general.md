# General architecture / Общая архитектура

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## G01

### General architecture: knowledge, not topology / Генеральная архитектура: знания, не топология

Public product surfaces, candidate connections and independent mock design occupy different epistemic layers.

Публичные интерфейсы, предполагаемые связи и собственная модель относятся к разным слоям знания.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/G01-dark.svg">
  <img src="atlas_light_dark/G01.svg" width="100%" alt="G01. General architecture: knowledge, not topology. Public product surfaces, candidate connections and independent mock design occupy different epistemic layers. Text labels encode knowledge kind, origin and review status. G01. Генеральная архитектура: знания, не топология. Публичные интерфейсы, предполагаемые связи и собственная модель относятся к разным слоям знания. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/G01.svg) · [SVG dark](atlas_light_dark/G01-dark.svg) · [Editable data](atlas_sources/G01.json)

**Scope / границы:** Public-contract snapshot 2026-12-27; hypotheses at historical cutoff 2026-08-23; own local CARTON-DEMO in 1.11. Edges are documented relations or analytical associations, not network calls; no actual deployment.

**Text transcript / текстовая версия**

- **Foundry / Foundry** — Ontology and configured data interfaces; documented concepts. / Онтология и интерфейсы данных; описанные понятия.. Kind: FACT; origin: VENDOR_PUBLIC; review: MIXED_CONTEXT. Sources/context: [O-001](../EVIDENCE_MAP.md#o-001), [S-061](../../evidence/source-index.json), [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [O-070](../EVIDENCE_MAP.md#o-070), [S-084](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **AIP / AIP** — Configured function, ontology binding and scoped auth. / Настроенная функция, связь с онтологией, доступ.. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Apollo / Apollo** — Published plans and reported state; constraints. / Опубликованные планы и отчётное состояние; ограничения.. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Patent trace / Патентный след** — Sample-based join-order cost is disclosed; use unknown. / Описаны выборки для стоимости плана; применение неизвестно.. Kind: INDIRECT_TRACE; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-026](../EVIDENCE_MAP.md#o-026), [S-036](../../evidence/source-index.json), [C-011](../EVIDENCE_MAP.md#c-011).
- **Logical interface map / Логическая карта** — Catalog relations I04, I08, I09 are bounded reconstruction. / Связи I04, I08, I09 — ограниченная реконструкция.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [interface_matrix.json](../../reconstruction/system/interface_matrix.json), [C-001](../EVIDENCE_MAP.md#c-001), [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json).
- **Governed cycle / Управляемый цикл** — C-001 is a candidate explanation, not a confirmed mechanism. / C-001 — возможное объяснение, не подтверждённый механизм.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-001](../EVIDENCE_MAP.md#c-001), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Opaque boundaries / Неизвестные границы** — Optimizer, cross-store atomicity, delivery bridge unresolved. / Оптимизатор, атомарность, связь доставки не установлены.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-03](../../reconstruction/UNKNOWNS.md#u-03--optimizer-statistics-and-caches), [U-04](../../reconstruction/UNKNOWNS.md#u-04--cross-store-atomicity), [U-10](../../reconstruction/UNKNOWNS.md#u-10--artifact-store-and-rollback), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Independent mock / Собственная модель** — CARTON-DEMO T01–T18: local scope only; no actual calls. / CARTON-DEMO T01–T18: локальная модель, без реальных вызовов.. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T01](../reader-paths/scenario.md#t01--намерение--intent), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_lifecycle.md](../../docs/agent-lifecycle/agent_lifecycle.md).

**Directed relationships / направленные связи (not actual network calls):**

- AIP → Foundry: Ontology binding / Связь с онтологией. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [O-001](../EVIDENCE_MAP.md#o-001), [S-061](../../evidence/source-index.json).
- Foundry → Logical interface map: Possible data chain / Возможная цепочка. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Context: [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [C-006](../EVIDENCE_MAP.md#c-006), [interface_matrix.json](../../reconstruction/system/interface_matrix.json).
- AIP → Logical interface map: Possible context link / Возможная связь контекста. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [C-015](../EVIDENCE_MAP.md#c-015), [interface_matrix.json](../../reconstruction/system/interface_matrix.json).
- Logical interface map → Governed cycle: Candidate explanation / Возможное объяснение. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [C-001](../EVIDENCE_MAP.md#c-001), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- Patent trace → Opaque boundaries: Trace, not runtime proof / След, не доказательство. Kind: INDIRECT_TRACE; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Context: [O-026](../EVIDENCE_MAP.md#o-026), [S-036](../../evidence/source-index.json), [C-011](../EVIDENCE_MAP.md#c-011), [U-03](../../reconstruction/UNKNOWNS.md#u-03--optimizer-statistics-and-caches).
- Apollo → Opaque boundaries: Bridge not established / Связь не установлена. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json), [U-10](../../reconstruction/UNKNOWNS.md#u-10--artifact-store-and-rollback), [interface_matrix.json](../../reconstruction/system/interface_matrix.json).
- Governed cycle → Opaque boundaries: Atomicity unresolved / Атомарность неизвестна. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [C-023](../EVIDENCE_MAP.md#c-023), [U-04](../../reconstruction/UNKNOWNS.md#u-04--cross-store-atomicity).
- Governed cycle → Independent mock: Illustrative instantiation / Условная реализация. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T01](../reader-paths/scenario.md#t01--намерение--intent), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_lifecycle.md](../../docs/agent-lifecycle/agent_lifecycle.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## G02

### Two time axes, one historical cutoff / Две оси времени: исторический срез

An August hypothesis and a December document reading are not the same event.

Августовская гипотеза и декабрьское чтение документа — разные события.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/G02-dark.svg">
  <img src="atlas_light_dark/G02.svg" width="100%" alt="G02. Two time axes, one historical cutoff. An August hypothesis and a December document reading are not the same event. Text labels encode knowledge kind, origin and review status. G02. Две оси времени: исторический срез. Августовская гипотеза и декабрьское чтение документа — разные события. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/G02.svg) · [SVG dark](atlas_light_dark/G02-dark.svg) · [Editable data](atlas_sources/G02.json)

**Scope / границы:** Historical hypotheses 2026-08-23; later source snapshot 2026-12-27; selected document rechecks on 2026-12-29. Document dates, retrieval times, deployment validity are distinct; no retroactive evidence admission.

**Text transcript / текстовая версия**

- **23 Aug 2026 / 23 авг 2026** — Registered hypotheses at the historical cutoff. / Срез зарегистрированных гипотез.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-001](../EVIDENCE_MAP.md#c-001), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **27 Dec 2026 / 27 дек 2026** — Public observation snapshot: reviewed O-001–005. / Срез публичных наблюдений O-001–005.. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-001](../EVIDENCE_MAP.md#o-001), [S-061](../../evidence/source-index.json), [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json), [O-005](../EVIDENCE_MAP.md#o-005), [S-113](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **29 Dec 2026 / 29 дек 2026** — Selected documentation scope rechecks recorded. / Зафиксированы повторные проверки отдельных описаний.. Kind: FACT; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [crosschecks.md](../../reconstruction/system/crosschecks.md).
- **Publication ≠ retrieval / Публикация ≠ чтение** — Last-Modified is delivery metadata, not content date. / Last-Modified — метаданные доставки, не дата публикации.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [historical_timeline.json](../../reconstruction/provenance/historical_timeline.json), [O-070](../EVIDENCE_MAP.md#o-070), [S-084](../../evidence/source-index.json).
- **Deployment dates unknown / Даты внедрения неизвестны** — Public artifact date does not establish production validity. / Дата артефакта не устанавливает срок внедрения.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [historical_timeline.json](../../reconstruction/provenance/historical_timeline.json), [U-10](../../reconstruction/UNKNOWNS.md#u-10--artifact-store-and-rollback), [U-12](../../reconstruction/UNKNOWNS.md#u-12--private-organizationdeployment-map).
- **No automatic promotion / Нет автоматического повышения** — Keep hypothesis status when later material is contextual. / Сохранять статус гипотезы при косвенном контексте.. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json), [EWTAR_SPEC.md](../../methodology/EWTAR_SPEC.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## G03

### Six logical capability families / Шесть логических групп возможностей

28 catalog cards grouped by responsibility; these counts do not count private services.

28 карточек распределены по назначению; это не количество скрытых сервисов.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/G03-dark.svg">
  <img src="atlas_light_dark/G03.svg" width="100%" alt="G03. Six logical capability families. 28 catalog cards grouped by responsibility; these counts do not count private services. Text labels encode knowledge kind, origin and review status. G03. Шесть логических групп возможностей. 28 карточек распределены по назначению; это не количество скрытых сервисов. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/G03.svg) · [SVG dark](atlas_light_dark/G03-dark.svg) · [Editable data](atlas_sources/G03.json)

**Scope / границы:** Derived catalog counts from stage05 system_map 1.6 preserved in 1.11. Public source descriptions provide context only; grouping is a research synthesis. 28 cards, 36 typed interfaces, 13 opaque boundaries.

**Text transcript / текстовая версия**

- **06 · Data and compute / 06 · Данные и вычисления** — Connectivity, datasets, transforms, streams, resources. / Подключение, наборы, преобразования, потоки, ресурсы.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-070](../EVIDENCE_MAP.md#o-070), [S-084](../../evidence/source-index.json), [O-047](../EVIDENCE_MAP.md#o-047), [S-060](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **06 · Ontology surfaces / 06 · Онтология** — Metadata, indexing, backend, query, edits, identity. / Метаданные, индексация, запросы, правки, идентичность.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [O-001](../EVIDENCE_MAP.md#o-001), [S-061](../../evidence/source-index.json), [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [O-085](../EVIDENCE_MAP.md#o-085), [S-099](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **06 · Agents and workflows / 06 · Агенты и процессы** — Configured assistant, tools, context, automation, evaluation. / Настроенный ассистент, инструменты, контекст, оценка.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [O-045](../EVIDENCE_MAP.md#o-045), [S-058](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **05 · Governance / 05 · Управление** — Identity, access, lineage, retention, projects. / Идентичность, доступ, происхождение, хранение, проекты.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-041](../EVIDENCE_MAP.md#o-041), [S-053](../../evidence/source-index.json), [O-072](../EVIDENCE_MAP.md#o-072), [S-086](../../evidence/source-index.json), [O-106](../EVIDENCE_MAP.md#o-106), [S-122](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **03 · Delivery / 03 · Доставка ПО** — Software and resource release, tooling, Apollo. / Релизы ресурсов и ПО, инструменты, Apollo.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [O-004](../EVIDENCE_MAP.md#o-004), [S-052](../../evidence/source-index.json), [O-074](../EVIDENCE_MAP.md#o-074), [S-088](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **02 · Sharing and edge / 02 · Обмен и edge** — Peer sharing and disconnected views. / Обмен между средами и автономные представления.. Kind: LOGICAL_RECONSTRUCTION; origin: RESEARCH_SYNTHESIS; review: MIXED_CONTEXT. Sources/context: [O-005](../EVIDENCE_MAP.md#o-005), [S-113](../../evidence/source-index.json), [O-073](../EVIDENCE_MAP.md#o-073), [S-087](../../evidence/source-index.json), [system_map.json](../../reconstruction/system/system_map.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## G04

### Four views of one synthetic case / Четыре представления одного примера

One fixture connects four analytical views without assuming a shared physical store.

Один набор входов связывает четыре представления, не утверждая наличие общего физического хранилища.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/G04-dark.svg">
  <img src="atlas_light_dark/G04.svg" width="100%" alt="G04. Four views of one synthetic case. One fixture connects four analytical views without assuming a shared physical store. Text labels encode knowledge kind, origin and review status. G04. Четыре представления одного примера. Один набор входов связывает четыре представления, не утверждая наличие общего физического хранилища. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/G04.svg) · [SVG dark](atlas_light_dark/G04-dark.svg) · [Editable data](atlas_sources/G04.json)

**Scope / границы:** Independent reference-design interpretation of C-002 and fictional CARTON-DEMO; no canonical admission, live platform or private implementation.

**Text transcript / текстовая версия**

- **Resource view / Ресурсное представление** — RES-INPUTS, RES-CALC, RES-TRACE; three distinct roles. / RES-INPUTS, RES-CALC, RES-TRACE; три отдельные роли.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [C-002](../EVIDENCE_MAP.md#c-002).
- **Operational view / Операционное представление** — Stock, delayed order, demand assumption and mock branch. / Остаток, задержанный заказ, спрос и условная ветвь.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [C-002](../EVIDENCE_MAP.md#c-002).
- **Dependency view / Зависимости** — F-003 supersedes F-002; preserve versions and source scope. / F-003 заменяет F-002; сохранять версии и границы.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [T07](../reader-paths/scenario.md#t07--представление--projection), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [C-002](../EVIDENCE_MAP.md#c-002).
- **Execution view / Исполнение** — Review, mock receipt, conditional result; no production writes. / Согласование, условное поступление, условный итог.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_lifecycle.md](../../docs/agent-lifecycle/agent_lifecycle.md), [C-002](../EVIDENCE_MAP.md#c-002).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
