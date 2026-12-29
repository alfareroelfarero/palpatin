# Ontology / Онтология

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## O01

### Objects and relationships in CARTON-DEMO / Объекты и связи CARTON-DEMO

The typed local scenario is a concrete teaching model, not an extracted Palantir schema.

Локальный типизированный сценарий — учебная модель, а не полученная схема Palantir.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/O01-dark.svg">
  <img src="atlas_light_dark/O01.svg" width="100%" alt="O01. Objects and relationships in CARTON-DEMO. The typed local scenario is a concrete teaching model, not an extracted Palantir schema. Text labels encode knowledge kind, origin and review status. O01. Объекты и связи CARTON-DEMO. Локальный типизированный сценарий — учебная модель, а не полученная схема Palantir. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/O01.svg) · [SVG dark](atlas_light_dark/O01-dark.svg) · [Editable data](atlas_sources/O01.json)

**Scope / границы:** Fictional fixture object/relationship records only; O-001 public context, C-004/C-005 hypotheses, actual entity matching U-11 unknown.

**Text transcript / текстовая версия**

- **Workshop / Цех** — OBJ-PLANT / fictional packaging workshop. / OBJ-PLANT / вымышленный упаковочный цех.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Cardboard stock / Остаток картона** — OBJ-STOCK / 720 sheets initially, unit sheets. / OBJ-STOCK / 720 листов исходно.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Existing order / Существующий заказ** — OBJ-ORDER / 960 sheets; assumption ETA h96. / OBJ-ORDER / 960 листов; срок h96 условно.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Demand assumption / Допущение спроса** — OBJ-DEMAND / modeled 10 sheets per hour. / OBJ-DEMAND / 10 листов в час в модели.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Local scenario / Локальный сценарий** — OBJ-BRANCH / compares when same order would arrive. / OBJ-BRANCH / сравнивает сроки того же заказа.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T11](../reader-paths/scenario.md#t11--варианты--options), [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).

**Directed relationships / направленные связи (not actual network calls):**

- Workshop → Cardboard stock: R-01 · holds / R-01 · содержит. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- Existing order → Cardboard stock: R-02 · would replenish / R-02 · пополнил бы. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- Demand assumption → Cardboard stock: R-03 · assumed consumption / R-03 · условный расход. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- Local scenario → Existing order: R-04 · models timing only / R-04 · только сроки. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T11](../reader-paths/scenario.md#t11--варианты--options), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## O02

### Index replacement: three live alternatives / Замена индекса: три открытых альтернативы

Observed replacement pipelines do not decide how active readers switch.

Описанные конвейеры замены не определяют способ переключения активных читателей.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/O02-dark.svg">
  <img src="atlas_light_dark/O02.svg" width="100%" alt="O02. Index replacement: three live alternatives. Observed replacement pipelines do not decide how active readers switch. Text labels encode knowledge kind, origin and review status. O02. Замена индекса: три открытых альтернативы. Описанные конвейеры замены не определяют способ переключения активных читателей. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/O02.svg) · [SVG dark](atlas_light_dark/O02-dark.svg) · [Editable data](atlas_sources/O02.json)

**Scope / границы:** O-002 reviewed published-contract description; O-087 proposed observation of documented batch stages. C-009 and U-02 remain unresolved. Alternatives are mutually informative, not proven production branches.

**Text transcript / текстовая версия**

- **Replacement pipeline / Конвейер замены** — O-002 names Funnel; O-087 describes replacement stages. / O-002: Funnel; O-087: описаны стадии замены.. Kind: FACT; origin: VENDOR_PUBLIC; review: MIXED_CONTEXT. Sources/context: [O-002](../EVIDENCE_MAP.md#o-002), [S-103](../../evidence/source-index.json), [O-087](../EVIDENCE_MAP.md#o-087), [S-101](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Atomic pointer swap / Атомарная смена указателя** — Candidate reader cutover from C-009 alternatives. / Один возможный механизм из C-009.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-009](../EVIDENCE_MAP.md#c-009), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Scoped dual-read / Ограниченное двойное чтение** — Alternative: read from two representations by scope. / Альтернатива: чтение двух представлений по области.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-009](../EVIDENCE_MAP.md#c-009), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Phased routing / Поэтапная маршрутизация** — Alternative: migrate readers in stages. / Альтернатива: переключение читателей по этапам.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-009](../EVIDENCE_MAP.md#c-009), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Recovery not established / Восстановление не установлено** — U-02: ACK durability, recovery and replay boundary. / U-02: устойчивость ACK, восстановление, границы replay.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [C-009](../EVIDENCE_MAP.md#c-009), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Discriminating evidence / Различающее свидетельство** — Version-scoped cutover and recovery contract needed. / Нужен версионный контракт переключения и восстановления.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [C-009](../EVIDENCE_MAP.md#c-009), [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).

**Directed relationships / направленные связи (not actual network calls):**

- Replacement pipeline → Atomic pointer swap: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [C-009](../EVIDENCE_MAP.md#c-009), [O-087](../EVIDENCE_MAP.md#o-087), [S-101](../../evidence/source-index.json).
- Replacement pipeline → Scoped dual-read: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [C-009](../EVIDENCE_MAP.md#c-009), [O-087](../EVIDENCE_MAP.md#o-087), [S-101](../../evidence/source-index.json).
- Replacement pipeline → Phased routing: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [C-009](../EVIDENCE_MAP.md#c-009), [O-087](../EVIDENCE_MAP.md#o-087), [S-101](../../evidence/source-index.json).
- Atomic pointer swap → Recovery not established: No resolved guarantee / Нет установленной гарантии. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [C-009](../EVIDENCE_MAP.md#c-009).
- Scoped dual-read → Recovery not established: No resolved guarantee / Нет установленной гарантии. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [C-009](../EVIDENCE_MAP.md#c-009).
- Recovery not established → Discriminating evidence: Evidence required / Нужно свидетельство. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [C-009](../EVIDENCE_MAP.md#c-009).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## O03

### Query contract versus optimizer internals / Контракт запроса и скрытый оптимизатор

A short result page can still have a continuation token; neither this nor a patent proves sampled runtime costing.

Короткая страница может иметь токен продолжения; ни это, ни патент не доказывают выборочную стоимость в рантайме.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/O03-dark.svg">
  <img src="atlas_light_dark/O03.svg" width="100%" alt="O03. Query contract versus optimizer internals. A short result page can still have a continuation token; neither this nor a patent proves sampled runtime costing. Text labels encode knowledge kind, origin and review status. O03. Контракт запроса и скрытый оптимизатор. Короткая страница может иметь токен продолжения; ни это, ни патент не доказывают выборочную стоимость в рантайме. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/O03.svg) · [SVG dark](atlas_light_dark/O03-dark.svg) · [Editable data](atlas_sources/O03.json)

**Scope / границы:** O-091 proposed published usage description (not reviewed mechanism proof), O-026 indirect patent evidence, C-011 candidate sampled optimizer, U-03 unknown. No measured latency or performance claim.

**Text transcript / текстовая версия**

- **Object query / Запрос объектов** — O-091: documented backend and operation limits. / O-091: описаны ограничения backend и операций.. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-091](../EVIDENCE_MAP.md#o-091), [S-106](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Result page / Страница результатов** — Short page does not mean complete response. / Короткая страница не означает завершённый ответ.. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-091](../EVIDENCE_MAP.md#o-091), [S-106](../../evidence/source-index.json).
- **Continuation token / Токен продолжения** — Continue according to published pagination contract. / Продолжить согласно опубликованному контракту.. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-091](../EVIDENCE_MAP.md#o-091), [S-106](../../evidence/source-index.json).
- **Cost-estimation patent / Патент оценки стоимости** — O-026: sampled work estimate in disclosure, not deployment. / O-026: оценка на выборке в патенте, не внедрение.. Kind: INDIRECT_TRACE; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-026](../EVIDENCE_MAP.md#o-026), [S-036](../../evidence/source-index.json).
- **Sampled costing / Оценка на выборке** — Candidate C-011, alternatives: rules or maintained stats. / Гипотеза C-011; альтернативы — правила или статистика.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-011](../EVIDENCE_MAP.md#c-011), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Optimizer unknown / Оптимизатор неизвестен** — Need scoped plan or diagnostic cost inputs. / Нужно версионное описание плана или входов стоимости.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-03](../../reconstruction/UNKNOWNS.md#u-03--optimizer-statistics-and-caches), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

**Directed relationships / направленные связи (not actual network calls):**

- Object query → Result page: Paginated result / Страница ответа. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Context: [O-091](../EVIDENCE_MAP.md#o-091), [S-106](../../evidence/source-index.json).
- Result page → Continuation token: Continue if present / Продолжить при наличии. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Context: [O-091](../EVIDENCE_MAP.md#o-091), [S-106](../../evidence/source-index.json).
- Cost-estimation patent → Sampled costing: Possible explanation / Возможное объяснение. Kind: INDIRECT_TRACE; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Context: [O-026](../EVIDENCE_MAP.md#o-026), [S-036](../../evidence/source-index.json), [C-011](../EVIDENCE_MAP.md#c-011).
- Sampled costing → Optimizer unknown: Mechanism not proven / Механизм не доказан. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [C-011](../EVIDENCE_MAP.md#c-011), [U-03](../../reconstruction/UNKNOWNS.md#u-03--optimizer-statistics-and-caches).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## O04

### Typed identifiers ≠ entity resolution / Типизированные ID ≠ разрешение сущностей

Public identifier contracts constrain matching questions but do not disclose the real matching ensemble.

Контракты идентификаторов ограничивают вопросы сопоставления, но не раскрывают реальный алгоритм.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/O04-dark.svg">
  <img src="atlas_light_dark/O04.svg" width="100%" alt="O04. Typed identifiers ≠ entity resolution. Public identifier contracts constrain matching questions but do not disclose the real matching ensemble. Text labels encode knowledge kind, origin and review status. O04. Типизированные ID ≠ разрешение сущностей. Контракты идентификаторов ограничивают вопросы сопоставления, но не раскрывают реальный алгоритм. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/O04.svg) · [SVG dark](atlas_light_dark/O04-dark.svg) · [Editable data](atlas_sources/O04.json)

**Scope / границы:** O-005 reviewed peering mapping description, O-009 proposed immutable public SDK artifact, O-036 proposed indirect patent trace. C-005 hypothesis and U-11 unknown; no actual customer IDs or match data.

**Text transcript / текстовая версия**

- **Typed SDK filter / Типизированный фильтр SDK** — O-009: propertyless-interface key/title filtering test. / O-009: тест фильтров ключа/названия интерфейса.. Kind: FACT; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-009](../EVIDENCE_MAP.md#o-009), [S-014](../../evidence/source-index.json).
- **Peering mapping / Сопоставление peering** — O-005: identifier translation and property mapping. / O-005: перевод идентификаторов и свойств.. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-005](../EVIDENCE_MAP.md#o-005), [S-113](../../evidence/source-index.json).
- **Matching proposal / Предложение сопоставления** — O-036 patent: incoming record matching with user feedback. / O-036: патент сопоставления записей с обратной связью.. Kind: INDIRECT_TRACE; origin: PUBLIC_SOURCE; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-036](../EVIDENCE_MAP.md#o-036), [S-046](../../evidence/source-index.json).
- **Separate identity resolution / Отдельное разрешение сущностей** — C-005: possible distinction from semantic mapping. / C-005: возможное отличие от семантического маппинга.. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-005](../EVIDENCE_MAP.md#c-005), [claim_lineage.json](../../reconstruction/provenance/claim_lineage.json).
- **Ensemble unresolved / Ансамбль неизвестен** — U-11: rules, learned scoring, or customer-specific hybrid. / U-11: правила, обучение или гибрид клиента.. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-11](../../reconstruction/UNKNOWNS.md#u-11--entity-resolution-ensemble), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Synthetic objects / Условные объекты** — T06 links a single known fictional item; no real matching. / T06 связывает известный условный объект; без реального поиска.. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
