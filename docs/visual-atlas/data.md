# Data and provenance / Данные и происхождение

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## D01

### From source to claim / От источника к утверждению

Record acquisition and what was said separately from interpreted truth.

Фиксировать получение и высказывание отдельно от интерпретации истины.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/D01-dark.svg">
  <img src="atlas_light_dark/D01.svg" width="100%" alt="D01. From source to claim. Record acquisition and what was said separately from interpreted truth. Text labels encode knowledge kind, origin and review status. D01. От источника к утверждению. Фиксировать получение и высказывание отдельно от интерпретации истины. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/D01.svg) · [SVG dark](atlas_light_dark/D01-dark.svg) · [Editable data](atlas_sources/D01.json)

**Scope / границы:** Own-design evidence contract and logical pipeline; not an observed private service chain. O-070/S-084 proposed published connectivity context, reviewed 2026-12-27.

**Text transcript / текстовая версия**

- **Source registry / Реестр источников** — Identity and authorization / Идентичность и разрешение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- **Acquisition / Получение** — Raw and normalized inputs / Исходные и нормализованные. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- **Evidence / Свидетельство** — Source-grounded record / Запись из источника. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [evidence.md](../../specs/domain/evidence.md), [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- **Observation / Наблюдение** — What source emitted / Что сообщил источник. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [observation.md](../../specs/domain/observation.md), [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- **Claim / Утверждение** — Interpretation and support / Интерпретация и поддержка. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [claim.md](../../specs/domain/claim.md), [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- **Connectivity docs / О подключениях** — Documented connectivity / Публичные виды подключения. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-070](../EVIDENCE_MAP.md#o-070), [S-084](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).

**Directed relationships / направленные связи (not actual network calls):**

- Source registry → Acquisition: Authorized / Разрешено. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- Acquisition → Evidence: Retain / Сохранить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- Evidence → Observation: Extract / Извлечь. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).
- Observation → Claim: Interpret / Толковать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [evidence-ingestion-versioning.md](../../architecture/data/evidence-ingestion-versioning.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## D02

### A dataset is not a global transaction / Набор данных — не общая транзакция

A published dataset transaction contract does not prove cross-store atomicity.

Контракт транзакций набора не доказывает атомарность между хранилищами.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/D02-dark.svg">
  <img src="atlas_light_dark/D02.svg" width="100%" alt="D02. A dataset is not a global transaction. A published dataset transaction contract does not prove cross-store atomicity. Text labels encode knowledge kind, origin and review status. D02. Набор данных — не общая транзакция. Контракт транзакций набора не доказывает атомарность между хранилищами. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/D02.svg) · [SVG dark](atlas_light_dark/D02-dark.svg) · [Editable data](atlas_sources/D02.json)

**Scope / границы:** Proposed O-069/S-083 observation from current public documentation, 2026-12-27; no archived availability by cutoff. C-023 multiple consistency domains and U-04 cross-store atomicity remain unresolved.

**Text transcript / текстовая версия**

- **Dataset view / Представление набора** — Branch files at a point in time / Файлы ветви на момент времени. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-069](../EVIDENCE_MAP.md#o-069), [S-083](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Snapshot / append / Снимок / добавление** — Documented transaction modes / Описанные виды транзакций. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-069](../EVIDENCE_MAP.md#o-069), [S-083](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Update / delete / Обновление / удаление** — Documented transaction modes / Описанные виды транзакций. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-069](../EVIDENCE_MAP.md#o-069), [S-083](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Separate domains? / Разные домены?** — C-023 candidate explanation / C-023 возможное объяснение. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-023](../EVIDENCE_MAP.md#c-023), [CLAIMS.json](../../reconstruction/CLAIMS.json).
- **Cross-store ACID? / Общий ACID?** — U-04 remains unknown / U-04 не разрешён. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-04](../../reconstruction/UNKNOWNS.md#u-04--cross-store-atomicity), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

**Directed relationships / направленные связи (not actual network calls):**

- Dataset view → Snapshot / append: Documented / Описано. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Context: [O-069](../EVIDENCE_MAP.md#o-069), [S-083](../../evidence/source-index.json).
- Dataset view → Update / delete: Documented / Описано. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Context: [O-069](../EVIDENCE_MAP.md#o-069), [S-083](../../evidence/source-index.json).
- Dataset view → Cross-store ACID?: Does not imply / Не доказывает. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [O-069](../EVIDENCE_MAP.md#o-069), [U-04](../../reconstruction/UNKNOWNS.md#u-04--cross-store-atomicity), [S-083](../../evidence/source-index.json).
- Cross-store ACID? → Separate domains?: Candidate / Вариант. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [C-023](../EVIDENCE_MAP.md#c-023), [U-04](../../reconstruction/UNKNOWNS.md#u-04--cross-store-atomicity).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## D03

### Two clocks, one historic cut / Два времени, один исторический срез

Late evidence can change a later view of earlier events, not an earlier known-at cut.

Позднее свидетельство меняет поздний взгляд на прошлое, но не прежний срез знания.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/D03-dark.svg">
  <img src="atlas_light_dark/D03.svg" width="100%" alt="D03. Two clocks, one historic cut. Late evidence can change a later view of earlier events, not an earlier known-at cut. Text labels encode knowledge kind, origin and review status. D03. Два времени, один исторический срез. Позднее свидетельство меняет поздний взгляд на прошлое, но не прежний срез знания. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/D03.svg) · [SVG dark](atlas_light_dark/D03-dark.svg) · [Editable data](atlas_sources/D03.json)

**Scope / границы:** Own-design bitemporal semantics and illustrative version order, not actual dates or vendor guarantees. Scenario F-002/F-003 and T04 context only; historical cutoff remains 2026-08-23.

**Text transcript / текстовая версия**

- **Valid time / Время действия** — When statement applies / Когда утверждение действует. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md).
- **System time / Системное время** — When version was committed / Когда зафиксирована версия. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md).
- **Earlier version / Ранняя версия** — Original promise F-002 / Исходное обещание F-002. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Later version / Поздняя версия** — Superseding notice F-003 / Новое уведомление F-003. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Known at cut / Знание на срезе** — No future knowledge / Без будущего знания. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md), [temporal-version.md](../../specs/domain/temporal-version.md).

**Directed relationships / направленные связи (not actual network calls):**

- Valid time → Known at cut: Applicable / Применимо. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md).
- System time → Known at cut: Visible / Видимо. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md).
- Earlier version → Later version: Preserve both / Сохранить обе. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Later version → Known at cut: Only if eligible / Если допустимо. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [temporal-consistency.md](../../architecture/data/temporal-consistency.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## D04

### Projection rebuild and freshness / Перестройка и свежесть проекции

A derived view cannot redefine canonical history; validate replacement before serving it.

Проекция не переопределяет каноническую историю; замена требует проверки.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/D04-dark.svg">
  <img src="atlas_light_dark/D04.svg" width="100%" alt="D04. Projection rebuild and freshness. A derived view cannot redefine canonical history; validate replacement before serving it. Text labels encode knowledge kind, origin and review status. D04. Перестройка и свежесть проекции. Проекция не переопределяет каноническую историю; замена требует проверки. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/D04.svg) · [SVG dark](atlas_light_dark/D04-dark.svg) · [Editable data](atlas_sources/D04.json)

**Scope / границы:** Own-design logical rebuild/cutover contract, not production Funnel topology or universal atomic swap. C-009 and U-02 remain hypotheses/unknown respectively; public O-087 context is proposed and 2026-12-27 snapshot.

**Text transcript / текстовая версия**

- **Canonical state / Канонич. состояние** — Versioned owner state / Версии состояния владельца. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [state-consistency.md](../../architecture/data/state-consistency.md), [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- **Serving view / Текущая проекция** — Declared checkpoint / Указанная контрольная точка. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- **Replacement view / Новая проекция** — Rebuild from canonical input / Перестройка из канона. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- **Validate / Проверка** — Compare with recomputation / Сравнение с полным расчётом. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- **Serve or retain / Выдать или сохранить** — Do not corrupt serving view / Не повреждать текущую. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- **Funnel recovery? / Восстановление Funnel?** — U-02 private flow unknown / U-02 механизм неизвестен. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-02](../../reconstruction/UNKNOWNS.md#u-02--funnel-crash-consistency), [C-009](../EVIDENCE_MAP.md#c-009), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md), [CLAIMS.json](../../reconstruction/CLAIMS.json).

**Directed relationships / направленные связи (not actual network calls):**

- Canonical state → Serving view: Derive / Получить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- Canonical state → Replacement view: Rebuild / Перестроить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- Replacement view → Validate: Compare / Сравнить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- Validate → Serve or retain: If verified / Если проверено. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).
- Serving view → Serve or retain: Retain on failure / При сбое сохранить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [materialization-query-plane.md](../../architecture/data/materialization-query-plane.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
