# Memory and context / Память и контекст

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## M01

### What memory remains unknown / Какой механизм памяти неизвестен

Documented session and vector features do not choose a generic memory architecture.

Сессии и векторный поиск не определяют общую архитектуру памяти.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/M01-dark.svg">
  <img src="atlas_light_dark/M01.svg" width="100%" alt="M01. What memory remains unknown. Documented session and vector features do not choose a generic memory architecture. Text labels encode knowledge kind, origin and review status. M01. Какой механизм памяти неизвестен. Сессии и векторный поиск не определяют общую архитектуру памяти. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/M01.svg) · [SVG dark](atlas_light_dark/M01-dark.svg) · [Editable data](atlas_sources/M01.json)

**Scope / границы:** Public documentation observed 2026-12-27; O-112 indexed only; both observations proposed. Historical cutoff 2026-08-23; no historical availability or private implementation inferred. Candidate explanations U-07 remain unknown.

**Text transcript / текстовая версия**

- **Session context / Контекст сессии** — Public session description / Публичное описание сессий. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-112](../EVIDENCE_MAP.md#o-112), [S-129](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Vector retrieval / Векторный поиск** — Embedding-based feature / Поиск по эмбеддингам. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-097](../EVIDENCE_MAP.md#o-097), [S-112](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Generic memory? / Общая память?** — Private mechanism unknown / Закрытый механизм неизвестен. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [C-016](../EVIDENCE_MAP.md#c-016), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md), [CLAIMS.json](../../reconstruction/CLAIMS.json).
- **Session only / Только сессия** — Candidate mechanism / Возможный механизм. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Ontology memory / Память онтологии** — Explicit application state / Явное состояние приложения. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).
- **Retrieval / hybrid / Поиск / гибрид** — External or combined memory / Внешняя или смешанная память. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

**Directed relationships / направленные связи (not actual network calls):**

- Session context → Generic memory?: Does not settle / Не определяет. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [O-112](../EVIDENCE_MAP.md#o-112), [C-016](../EVIDENCE_MAP.md#c-016), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [S-129](../../evidence/source-index.json).
- Vector retrieval → Generic memory?: Does not settle / Не определяет. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [O-097](../EVIDENCE_MAP.md#o-097), [C-016](../EVIDENCE_MAP.md#c-016), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [S-112](../../evidence/source-index.json).
- Generic memory? → Session only: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory).
- Generic memory? → Ontology memory: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory).
- Generic memory? → Retrieval / hybrid: Possible / Возможно. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Context: [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## M02

### Execution memory is a graph / Память исполнения — граф

Select a valid branch context; failed branches never enter automatically.

В контекст входит допустимая ветвь; ошибочные ветви не включаются автоматически.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/M02-dark.svg">
  <img src="atlas_light_dark/M02.svg" width="100%" alt="M02. Execution memory is a graph. Select a valid branch context; failed branches never enter automatically. Text labels encode knowledge kind, origin and review status. M02. Память исполнения — граф. В контекст входит допустимая ветвь; ошибочные ветви не включаются автоматически. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/M02.svg) · [SVG dark](atlas_light_dark/M02-dark.svg) · [Editable data](atlas_sources/M02.json)

**Scope / границы:** Own design specified, not a deployed PALPATINE service or vendor memory; conceptual checkpoint/branch model. No real memory operations.

**Text transcript / текстовая версия**

- **Root task / Корневая задача** — Execution-state identity / Идентичность исполнения. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md).
- **Active path / Активная ветвь** — Validated context only / Только проверенный контекст. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md), [execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).
- **Checkpoint / Контрольная точка** — Durable cut with versions / Срез с версиями. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md).
- **Failed branch / Ошибочная ветвь** — Isolated or quarantined / Изоляция или карантин. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md).
- **Resume / Продолжение** — Resume from valid cut / Из допустимого среза. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md).
- **Lineage / Происхождение** — Retain audit and evidence / Сохранять аудит и доказательства. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [execution-memory.md](../../specs/execution/execution-memory.md), [execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).

**Directed relationships / направленные связи (not actual network calls):**

- Root task → Active path: Select / Выбор. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md).
- Root task → Failed branch: Isolate / Изоляция. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md).
- Active path → Checkpoint: Record cut / Сохранить срез. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md).
- Checkpoint → Resume: Resume / Возобновить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md).
- Checkpoint → Lineage: Preserve / Сохранить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md), [execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).
- Failed branch → Lineage: Preserve / Сохранить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [execution-memory.md](../../specs/execution/execution-memory.md), [execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## M03

### A write to memory is privileged / Запись в память требует полномочий

A result is not evidence or durable knowledge merely because the model produced it.

Результат модели не становится свидетельством или долговременным знанием сам по себе.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/M03-dark.svg">
  <img src="atlas_light_dark/M03.svg" width="100%" alt="M03. A write to memory is privileged. A result is not evidence or durable knowledge merely because the model produced it. Text labels encode knowledge kind, origin and review status. M03. Запись в память требует полномочий. Результат модели не становится свидетельством или долговременным знанием сам по себе. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/M03.svg) · [SVG dark](atlas_light_dark/M03-dark.svg) · [Editable data](atlas_sources/M03.json)

**Scope / границы:** Own-design memory write decision contract; not executed as a generic memory service. CARTON-DEMO T18 appends only synthetic branch-local knowledge; no canonical admission.

**Text transcript / текстовая версия**

- **Candidate item / Кандидат в память** — Source, scope and trust / Источник, область, доверие. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Memory Write Gate / Контроль записи** — Independent decision / Независимое решение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Reject / quarantine / Отказ / карантин** — Do not retrieve / Не извлекать автоматически. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Session only / Только сессия** — No durable admission / Без долговременной записи. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Scoped durability / Ограниченная память** — Governed retrieval eligible / Право извлечения по политике. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Synthetic trace / Условный след** — T18 local; not admitted / T18 локально; вне реестра. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).

**Directed relationships / направленные связи (not actual network calls):**

- Candidate item → Memory Write Gate: Validate / Проверить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- Memory Write Gate → Reject / quarantine: If rejected / При отказе. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- Memory Write Gate → Session only: If scoped / При ограничении. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- Memory Write Gate → Scoped durability: If authorized / При разрешении. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## M04

### Forgetting and lawful history / Забывание и законная история

Exclude revoked memory; preserve only permitted lineage and report incomplete purges.

Отозванное не извлекать; хранить лишь разрешённую историю и показывать незавершённое удаление.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/M04-dark.svg">
  <img src="atlas_light_dark/M04.svg" width="100%" alt="M04. Forgetting and lawful history. Exclude revoked memory; preserve only permitted lineage and report incomplete purges. Text labels encode knowledge kind, origin and review status. M04. Забывание и законная история. Отозванное не извлекать; хранить лишь разрешённую историю и показывать незавершённое удаление. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/M04.svg) · [SVG dark](atlas_light_dark/M04-dark.svg) · [Editable data](atlas_sources/M04.json)

**Scope / границы:** Own-design lifecycle and retrieval revocation; no actual deletion, real data or external systems. C-021 distributed acknowledgement is hypothesis, not proof.

**Text transcript / текстовая версия**

- **Revoke or expire / Отзыв или истечение** — Eligibility withdrawn / Извлечение запрещено. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md), [execution-procedural-memory.md](../../architecture/data/execution-procedural-memory.md).
- **Retrieval gate / Контроль извлечения** — Exclude revoked item / Исключить отозванное. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- **Purge handlers / Обработчики удаления** — Registered derived copies / Учтённые производные копии. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).
- **Acknowledgements / Подтверждения** — Report incomplete purge / Частичное удаление видно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).
- **Lawful lineage / Разрешённая история** — Only minimal lawful trace / Только законный минимум. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).
- **Deployment claim? / А как у поставщика?** — Distributed ACK unproven / Общий механизм не доказан. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-021](../EVIDENCE_MAP.md#c-021), [CLAIMS.json](../../reconstruction/CLAIMS.json).

**Directed relationships / направленные связи (not actual network calls):**

- Revoke or expire → Retrieval gate: Block / Блокировать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [memory-learning-security.md](../../architecture/assurance/memory-learning-security.md).
- Revoke or expire → Purge handlers: Coordinate / Координировать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).
- Purge handlers → Acknowledgements: Report / Отчитаться. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).
- Purge handlers → Lawful lineage: If lawful / Если законно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [data-lifecycle-retention-deletion.md](../../architecture/data/data-lifecycle-retention-deletion.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
