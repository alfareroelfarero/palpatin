# Mathematics and model results / Математика и модели

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## Q01

### Warm support after retraction / Ложная поддержка после удаления

Unsupported warm fixed points appear in a finite domain. Rates are nonmonotone as node count varies; cold grounding has no mismatch.

Ложная поддержка возникает в конечных моделях. Доли немонотонны; пересчёт с нуля совпал с оракулом.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/Q01-dark.svg">
  <img src="atlas_light_dark/Q01.svg" width="100%" alt="Q01. Warm support after retraction. Unsupported warm fixed points appear in a finite domain. Rates are nonmonotone as node count varies; cold grounding has no mismatch. Text labels encode knowledge kind, origin and review status. Q01. Ложная поддержка после удаления. Ложная поддержка возникает в конечных моделях. Доли немонотонны; пересчёт с нуля совпал с оракулом. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/Q01.svg) · [SVG dark](atlas_light_dark/Q01-dark.svg) · [Editable data](atlas_sources/Q01.json)

**Scope / границы:** Finite loop-free directed positive-unary rule graphs with fixed rules/eligibility; all single eligible seed removals at n=2,3,4; denominator = retractions, not sources, incidents or independent observations. Own model check 2026-12-29, not real system failure rate.

**Text transcript / текстовая версия**

- **2 literals / 2 литерала** — 2 unsupported / 16 retractions / 2 ложных / 16 удалений. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 2/16. Sources/context: [lead_cycle_characterization.json](../../research/formal-audit/supplemental/lead_cycle_characterization.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).
- **3 literals / 3 литерала** — 129 unsupported / 768 retractions / 129 ложных / 768 удалений. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 129/768. Sources/context: [lead_cycle_characterization.json](../../research/formal-audit/supplemental/lead_cycle_characterization.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).
- **4 literals / 4 литерала** — 17,668 unsupported / 131,072 retractions / 17 668 ложных / 131 072 удаления. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 17668/131072. Sources/context: [lead_cycle_characterization.json](../../research/formal-audit/supplemental/lead_cycle_characterization.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## Q02

### Allocation gain: separate factors / Выигрыш в распределении: раздельные факторы

Exact selection and shared union cost are distinct. Combined gain 38,961/296,352 is not attributable to optimizer alone.

Точный выбор и совместная стоимость — разные факторы. 38 961/296 352 нельзя приписать лишь алгоритму.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/Q02-dark.svg">
  <img src="atlas_light_dark/Q02.svg" width="100%" alt="Q02. Allocation gain: separate factors. Exact selection and shared union cost are distinct. Combined gain 38,961/296,352 is not attributable to optimizer alone. Text labels encode knowledge kind, origin and review status. Q02. Выигрыш в распределении: раздельные факторы. Точный выбор и совместная стоимость — разные факторы. 38 961/296 352 нельзя приписать лишь алгоритму. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/Q02.svg) · [SVG dark](atlas_light_dark/Q02-dark.svg) · [Editable data](atlas_sources/Q02.json)

**Scope / границы:** Finite enumeration of 3 fictional tasks/artifacts, dependency masks, integer utilities, allowed sets and budgets; four disjoint strata over all 296352 cases. Idealized utility comparison; neither speed nor production savings.

**Text transcript / текстовая версия**

- **Both factors improve / Оба фактора улучшают** — 3,525 cases; exact and sharing / 3 525: точный выбор и совместность. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 3525/296352. Sources/context: [palp_07_05_allocation.json](../../research/formal-audit/supplemental/palp_07_05_allocation.json), [counterexamples.md](../../research/formal-audit/counterexamples.md).
- **Exact-selection gain only / Только точный выбор** — 702 cases; no added sharing gain / 702: без выигрыша от совместности. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 702/296352. Sources/context: [palp_07_05_allocation.json](../../research/formal-audit/supplemental/palp_07_05_allocation.json), [counterexamples.md](../../research/formal-audit/counterexamples.md).
- **Shared-cost gain only / Только совместная стоимость** — 34,734 cases; no exact-selection gain / 34 734: без выигрыша выбора. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 34734/296352. Sources/context: [palp_07_05_allocation.json](../../research/formal-audit/supplemental/palp_07_05_allocation.json), [counterexamples.md](../../research/formal-audit/counterexamples.md).
- **Neither improves / Ни один не улучшает** — 257,391 cases; no improvement / 257 391: улучшения нет. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Value: 257391/296352. Sources/context: [palp_07_05_allocation.json](../../research/formal-audit/supplemental/palp_07_05_allocation.json), [counterexamples.md](../../research/formal-audit/counterexamples.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## Q03

### Equal current choice ≠ equal policy / Равный текущий выбор ≠ равная политика

Same tied actions, observation kernel and cost; different terminal loss flips the optimal stop/acquire policy.

Текущий выбор, наблюдение и цена совпадают; терминальный штраф меняет оптимальную политику.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/Q03-dark.svg">
  <img src="atlas_light_dark/Q03.svg" width="100%" alt="Q03. Equal current choice ≠ equal policy. Same tied actions, observation kernel and cost; different terminal loss flips the optimal stop/acquire policy. Text labels encode knowledge kind, origin and review status. Q03. Равный текущий выбор ≠ равная политика. Текущий выбор, наблюдение и цена совпадают; терминальный штраф меняет оптимальную политику. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/Q03.svg) · [SVG dark](atlas_light_dark/Q03-dark.svg) · [Editable data](atlas_sources/Q03.json)

**Scope / границы:** Independent own-design fair binary latent bit, correct terminal loss 0, wrong loss 1 versus 10, perfect observation cost 1, equal prior. Conditional toy risk, not empirical uncertainty, inference performance or deployed mechanism.

**Text transcript / текстовая версия**

- **Shared assumptions / Общие предпосылки** — Fair bit; perfect observation costs 1 / Равный prior; точное наблюдение стоит 1. Kind: FACT; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [lead_context_counterexample.json](../../research/formal-audit/supplemental/lead_context_counterexample.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).
- **Wrong decision costs 1 / Цена ошибки 1** — Stop 1/2 vs acquire 1 → STOP / Стоп 1/2 против сбора 1 → СТОП. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [lead_context_counterexample.json](../../research/formal-audit/supplemental/lead_context_counterexample.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).
- **Wrong decision costs 10 / Цена ошибки 10** — Stop 5 vs acquire 1 → ACQUIRE / Стоп 5 против сбора 1 → СОБРАТЬ. Kind: FACT; origin: MODEL_RESULT; review: MODEL_RESULT_BOUNDED. Sources/context: [lead_context_counterexample.json](../../research/formal-audit/supplemental/lead_context_counterexample.json), [theorem_assumptions.md](../../research/formal-audit/theorem_assumptions.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
