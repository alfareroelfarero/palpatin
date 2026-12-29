# Authority and trust boundaries / Полномочия и границы доверия

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## S01

### Identity is not blanket authority / Идентичность не даёт полных полномочий

Published identity and project concepts constrain access; exact enforcement internals remain unverified.

Публичные понятия идентичности и проекта ограничивают доступ; точная внутренняя реализация не проверена.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/S01-dark.svg">
  <img src="atlas_light_dark/S01.svg" width="100%" alt="S01. Identity is not blanket authority. Published identity and project concepts constrain access; exact enforcement internals remain unverified. Text labels encode knowledge kind, origin and review status. S01. Идентичность не даёт полных полномочий. Публичные понятия идентичности и проекта ограничивают доступ; точная внутренняя реализация не проверена. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/S01.svg) · [SVG dark](atlas_light_dark/S01-dark.svg) · [Editable data](atlas_sources/S01.json)

**Scope / границы:** Civilian read authorization only. O-051, O-106, O-107 are proposed source observations. Our independent authority rule is not a discovered vendor engine.

**Text transcript / текстовая версия**

- **Identity provider / Поставщик идентичности** — SAML/OIDC; login and group claims / SAML/OIDC; вход и группы. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-051](../EVIDENCE_MAP.md#o-051), [S-065](../../evidence/source-index.json), [O-107](../EVIDENCE_MAP.md#o-107), [S-123](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Project role / Роль в проекте** — Role permissions and mandatory controls / Разрешения и обязательные ограничения. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-106](../EVIDENCE_MAP.md#o-106), [S-122](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Agent authentication / Аутентификация агента** — Configured function; scoped authentication / Настроенная функция; ограниченная аутентификация. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json).
- **Effective authority / Действующие полномочия** — Intersection of applicable restrictions / Пересечение применимых ограничений. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [iam-zero-trust.md](../../architecture/control/iam-zero-trust.md), [security-policy.md](../../architecture/control/security-policy.md), [policy-decision.md](../../specs/control/policy-decision.md).
- **Enforcement internals / Механизмы контроля** — Central/distributed enforcement undecided / Централизация контроля не установлена. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [C-017](../EVIDENCE_MAP.md#c-017), [component_catalog.md](../../reconstruction/system/component_catalog.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## S02

### Purpose limits the local result / Цель ограничивает локальный результат

A valid scoped read does not grant release, production action or permission to widen scope. Unknown requires review.

Допустимое чтение не разрешает передачу, реальное действие или расширение области. Неизвестность требует проверки.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/S02-dark.svg">
  <img src="atlas_light_dark/S02.svg" width="100%" alt="S02. Purpose limits the local result. A valid scoped read does not grant release, production action or permission to widen scope. Unknown requires review. Text labels encode knowledge kind, origin and review status. S02. Цель ограничивает локальный результат. Допустимое чтение не разрешает передачу, реальное действие или расширение области. Неизвестность требует проверки. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/S02.svg) · [SVG dark](atlas_light_dark/S02-dark.svg) · [Editable data](atlas_sources/S02.json)

**Scope / границы:** Independent civilian synthetic CARTON-DEMO guard semantics. No real supplier contact, external release, canonical evidence admission, or authenticated vendor enforcement.

**Text transcript / текстовая версия**

- **Declared purpose / Объявленная цель** — Read and simulate carton demo only / Только чтение и учебная симуляция. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [T14](../reader-paths/scenario.md#t14--согласование--review), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [data-use.md](../../specs/control/data-use.md).
- **Current decision / Текущее решение** — Exact request and current conditions / Точный запрос и текущие условия. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [policy-decision.md](../../specs/control/policy-decision.md), [data-use.md](../../specs/control/data-use.md).
- **Scoped mock result / Условный результат** — Local synthetic receipt only / Только локальное условное подтверждение. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json), [world-branch.md](../../specs/execution/world-branch.md).
- **Deny or review / Отказ или проверка** — No expansion; unknown stays unknown / Без расширения; неизвестность сохраняется. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json), [data-use.md](../../specs/control/data-use.md).
- **Local conclusion / Локальный вывод** — Never admitted to canonical evidence / Никогда не вносится в реестр свидетельств. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json), [world-branch.md](../../specs/execution/world-branch.md).

**Directed relationships / направленные связи (not actual network calls):**

- Declared purpose → Current decision: Bind scope / Связать область. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [data-use.md](../../specs/control/data-use.md).
- Current decision → Scoped mock result: Permit local-only / Разрешить условное. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Current decision → Deny or review: Deny / unknown / Отказ / неизвестно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Scoped mock result → Local conclusion: Only verified mock / Только условное. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## S03

### Retention is not recovery proof / Хранение не доказывает восстановление

Documented deletion policies, availability and backups address different guarantees; no live restore or deletion test is claimed.

Документированные политики удаления, доступность и резервное копирование дают разные гарантии; реальное восстановление или удаление не тестировались.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/S03-dark.svg">
  <img src="atlas_light_dark/S03.svg" width="100%" alt="S03. Retention is not recovery proof. Documented deletion policies, availability and backups address different guarantees; no live restore or deletion test is claimed. Text labels encode knowledge kind, origin and review status. S03. Хранение не доказывает восстановление. Документированные политики удаления, доступность и резервное копирование дают разные гарантии; реальное восстановление или удаление не тестировались. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/S03.svg) · [SVG dark](atlas_light_dark/S03-dark.svg) · [Editable data](atlas_sources/S03.json)

**Scope / границы:** Civilian data governance. O-071, O-104 and O-105 are proposed vendor-authored observations, managed cloud only for O-105; no private data, measured deletion, or restore evidence.

**Text transcript / текстовая версия**

- **Transaction retention / Хранение транзакций** — Policy-based dataset deletion / Удаление данных по политике. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-071](../EVIDENCE_MAP.md#o-071), [S-085](../../evidence/source-index.json), [O-104](../EVIDENCE_MAP.md#o-104), [S-120](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Availability / Доступность** — Separate from backups in managed cloud / Отдельно от копий в managed cloud. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-105](../EVIDENCE_MAP.md#o-105), [S-121](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Backup responsibility / Ответственность за копии** — Metadata/config vs object durability / Метаданные/настройки и сохранность объектов. Kind: INDIRECT_TRACE; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-105](../EVIDENCE_MAP.md#o-105), [S-121](../../evidence/source-index.json), [component_catalog.md](../../reconstruction/system/component_catalog.md).
- **Verification gap / Пробел проверки** — No measured restore/deletion guarantee / Нет измеренной гарантии восстановления/удаления. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [C-021](../EVIDENCE_MAP.md#c-021), [O-104](../EVIDENCE_MAP.md#o-104), [O-105](../EVIDENCE_MAP.md#o-105), [component_catalog.md](../../reconstruction/system/component_catalog.md), [S-120](../../evidence/source-index.json), [S-121](../../evidence/source-index.json).
- **Our closure rule / Наше правило завершения** — Account for residual and derived copies / Учесть остаточные и производные копии. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [data-use.md](../../specs/control/data-use.md), [recovery-continuity.md](../../architecture/assurance/recovery-continuity.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
