# Planning and scenarios / Планирование и сценарии

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## P01

### Model inputs and horizon / Входы модели и горизонт

The toy question fixes its assumptions before arithmetic; it does not estimate demand, price, or actual delivery.

Условная задача фиксирует допущения до расчёта; она не оценивает реальный расход, цену или доставку.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/P01-dark.svg">
  <img src="atlas_light_dark/P01.svg" width="100%" alt="P01. Model inputs and horizon. The toy question fixes its assumptions before arithmetic; it does not estimate demand, price, or actual delivery. Text labels encode knowledge kind, origin and review status. P01. Входы модели и горизонт. Условная задача фиксирует допущения до расчёта; она не оценивает реальный расход, цену или доставку. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/P01.svg) · [SVG dark](atlas_light_dark/P01-dark.svg) · [Editable data](atlas_sources/P01.json)

**Scope / границы:** MODEL_RESULT / ILLUSTRATIVE SYNTHETIC ONLY: deterministic sheet-accounting in CARTON-DEMO; not an actual inventory, calibrated forecast, feasibility or economic finding.

**Text transcript / текстовая версия**

- **720 sheets / 720 листов** — Initial synthetic stock at h0 / Условный остаток в час 0. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **10 sheets/hour / 10 листов/час** — Assumed constant demand / Допущение постоянного расхода. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **48 → 96 h / 48 → 96 ч** — Modeled delivery postponement / Условный перенос поставки. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **960 sheets / 960 листов** — One fixed order quantity / Один фиксированный заказ. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **72 h question / Вопрос на 72 ч** — Compare through hour 96 / Сравнение до 96-го часа. Kind: LOGICAL_RECONSTRUCTION; origin: ILLUSTRATIVE; review: OWN_DESIGN_ONLY. Sources/context: [T01](../reader-paths/scenario.md#t01--намерение--intent), [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Unmeasured reality / Неизмеренная реальность** — Actual demand and ETA unknown / Фактический расход и срок неизвестны. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [T11](../reader-paths/scenario.md#t11--варианты--options), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## P02

### Compare two modeled schedules / Два условных графика поставки

Same 960-sheet order, same demand; unmet demand is cumulative and the late receipt does not erase it.

Одинаковый заказ на 960 листов и одинаковый расход; непокрытая потребность накапливается и не исчезает от позднего прихода.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/P02-dark.svg">
  <img src="atlas_light_dark/P02.svg" width="100%" alt="P02. Compare two modeled schedules. Same 960-sheet order, same demand; unmet demand is cumulative and the late receipt does not erase it. Text labels encode knowledge kind, origin and review status. P02. Два условных графика поставки. Одинаковый заказ на 960 листов и одинаковый расход; непокрытая потребность накапливается и не исчезает от позднего прихода. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/P02.svg) · [SVG dark](atlas_light_dark/P02-dark.svg) · [Editable data](atlas_sources/P02.json)

**Scope / границы:** MODEL_RESULT / ILLUSTRATIVE SYNTHETIC ONLY: deterministic sheet-accounting in CARTON-DEMO; not an actual inventory, calibrated forecast, feasibility or economic finding.

**Text transcript / текстовая версия**

- **WAIT · h72 / ОЖИДАНИЕ · 72 ч** — Stock 0 · unmet 0 / Остаток 0 · дефицит 0. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **SPLIT · h72 / ДЕЛЕНИЕ · 72 ч** — Stock 480 · unmet 0 / Остаток 480 · дефицит 0. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T11](../reader-paths/scenario.md#t11--варианты--options), [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **WAIT · h96 / ОЖИДАНИЕ · 96 ч** — Stock 960 · cumulative unmet 240 / Остаток 960 · дефицит 240. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **SPLIT · h96 / ДЕЛЕНИЕ · 96 ч** — Stock 720 · cumulative unmet 0 / Остаток 720 · дефицит 0. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## P03

### From options to proposal / От вариантов к предложению

Conditional split improves modeled unmet demand only; no supplier capability, cost optimization or authority is established.

Условное разделение улучшает лишь расчётный дефицит; возможность поставщика, оптимизация цены и право действия не доказаны.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/P03-dark.svg">
  <img src="atlas_light_dark/P03.svg" width="100%" alt="P03. From options to proposal. Conditional split improves modeled unmet demand only; no supplier capability, cost optimization or authority is established. Text labels encode knowledge kind, origin and review status. P03. От вариантов к предложению. Условное разделение улучшает лишь расчётный дефицит; возможность поставщика, оптимизация цены и право действия не доказаны. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/P03.svg) · [SVG dark](atlas_light_dark/P03-dark.svg) · [Editable data](atlas_sources/P03.json)

**Scope / границы:** MODEL_RESULT / ILLUSTRATIVE SYNTHETIC ONLY: deterministic sheet-accounting in CARTON-DEMO; not an actual inventory, calibrated forecast, feasibility or economic finding.

**Text transcript / текстовая версия**

- **Baseline forecast / Базовый прогноз** — T10 • shortage boundary h72 / T10 • исчерпание к 72 ч. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Hypothetical options / Условные варианты** — T11 • WAIT or SPLIT / T11 • ожидание / деление. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T11](../reader-paths/scenario.md#t11--варианты--options), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [world-branch.md](../../specs/execution/world-branch.md).
- **Compare locally / Сравнить локально** — T12 • unmet and stock / T12 • дефицит и остаток. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **Unknown feasibility / Неизвестная возможность** — Cost, capacity, real arrival / Цена, мощность, реальный срок. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [T11](../reader-paths/scenario.md#t11--варианты--options), [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Conditional proposal / Условное предложение** — T13 • no economic optimum / T13 • не экономический оптимум. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [robust-decision-record.md](../../specs/execution/robust-decision-record.md).
- **Separate review / Отдельное согласование** — T14 • mock only / T14 • только макет. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

**Directed relationships / направленные связи (not actual network calls):**

- Baseline forecast → Hypothetical options: enumerate / перечислить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [T11](../reader-paths/scenario.md#t11--варианты--options), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Hypothetical options → Compare locally: simulate / рассчитать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T11](../reader-paths/scenario.md#t11--варианты--options), [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Hypothetical options → Unknown feasibility: not measured / не измерено. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [T11](../reader-paths/scenario.md#t11--варианты--options), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Compare locally → Conditional proposal: conditional / условно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Unknown feasibility → Conditional proposal: retain caveats / оставить оговорки. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Conditional proposal → Separate review: review / согласовать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [T14](../reader-paths/scenario.md#t14--согласование--review), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## P04

### Accounting is not efficacy / Баланс — не эффективность

A local conservation check verifies arithmetic within the scenario; a real causal benefit or supplier outcome would need separate evidence.

Локальная проверка баланса подтверждает арифметику сценария; реальные выгоды и поставка требуют отдельных свидетельств.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/P04-dark.svg">
  <img src="atlas_light_dark/P04.svg" width="100%" alt="P04. Accounting is not efficacy. A local conservation check verifies arithmetic within the scenario; a real causal benefit or supplier outcome would need separate evidence. Text labels encode knowledge kind, origin and review status. P04. Баланс — не эффективность. Локальная проверка баланса подтверждает арифметику сценария; реальные выгоды и поставка требуют отдельных свидетельств. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/P04.svg) · [SVG dark](atlas_light_dark/P04-dark.svg) · [Editable data](atlas_sources/P04.json)

**Scope / границы:** MODEL_RESULT / ILLUSTRATIVE SYNTHETIC ONLY: deterministic sheet-accounting in CARTON-DEMO; not an actual inventory, calibrated forecast, feasibility or economic finding.

**Text transcript / текстовая версия**

- **Fixed supply / Фиксированный запас** — 720 + 960 = 1,680 modeled sheets / 720 + 960 = 1 680 условных листов. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **Demand to h96 / Потребность к 96 ч** — 96 × 10 = 960 sheets / 96 × 10 = 960 листов. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json).
- **WAIT balance / Баланс ожидания** — 1,680 − 720 met = 960 stock / 1 680 − 720 покрыто = 960 остаток. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **SPLIT balance / Баланс деления** — 1,680 − 960 met = 720 stock / 1 680 − 960 покрыто = 720 остаток. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_fixtures.json](../../docs/reader-paths/scenario_fixtures.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **Local validation / Локальная сверка** — T17 • modeled result only / T17 • лишь условный итог. Kind: LOGICAL_RECONSTRUCTION; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [acceptance_result.json](../../docs/agent-lifecycle/scenario_tests/acceptance_result.json), [oracle_result.json](../../docs/agent-lifecycle/scenario_tests/oracle_result.json).
- **Real impact unknown / Реальный эффект неизвестен** — No measured outcome or KPI / Нет измеренного исхода и KPI. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
