# Mathematical research atlas / Математические модели

**06 / Research · Исследование**

[Overview / EN](../README.md) · [Обзор / RU](../README.ru.md) · [Repository map / Карта](../docs/REPOSITORY_MAP.md) · [Русский](#русский)

**17 executable finite models. One purpose:** reveal precisely when a proposed software rule is not sufficient, using a small model that we can enumerate and compare against a reference computation.

These are independent reference-design experiments. They do not execute Palantir and do not demonstrate its production architecture or performance. The source of every recorded number is open below: a model, its finite sample space and its saved output.

## Start with one counterexample

Suppose A supports B and B supports A. Remove the last admitted external ground of A. If the software begins with its previous conclusions, the cycle can retain both. Compute again from the remaining grounds and the unsupported conclusions disappear.

[View the cycle diagram (EN)](../docs/editorial/guide/en/cycle.svg) · [Схема цикла (RU)](../docs/editorial/guide/ru/cycle.svg)

In the four-literal, positive-unary rule model, 17,668 of 131,072 single eligible seed-literal removals retain unsupported conclusions in the deliberately weakened warm-start variant. These are removals of individual ground literals, not source documents or independent events. The fresh least-closure computation agrees with an independent graph traversal in all 196,608 comparisons, including 65,536 initial seed-mask cases.

**Inspect it:** [Model](unified-core-epistemic-model.mjs) · [Raw JSON](formal-audit/runs/epistemic.stdout.json) · [Independent recount](../scripts/recount_atlas.py) · [Assumptions and minimal witnesses](formal-audit/theorem_assumptions.md)

For a declared finite set of signed grounds $G$ and Horn rules $R$, the general grounded solver starts from the empty set and computes the least closure:

```math
F(X)=G\cup X\cup\{h:(B\to h)\in R,\ B\subseteq X\},\qquad X^*=\operatorname{lfp}_{\varnothing}F.
```

This is the separate EWTAR 2.0 signed-rule formulation; the 17-model experiment above tests a smaller, unary rule family. [Method and scope](../methodology/ewtar2/README.md#mathematical-specification) · [Grounded solver](../methodology/ewtar2/grounded.py).

## All 17 models at a glance

[Read the experiment gallery (EN)](../docs/atlas-v2/gallery.md) · [Галерея (RU)](../docs/atlas-v2/gallery.ru.md) · [Visual ledger](../docs/editorial/guide/en/atlas-results.svg) · [Реестр моделей](../docs/editorial/guide/ru/atlas-results.svg)

The numerator is the stated counterexample count or comparison result; **every row has its own denominator**. A count such as 3/3 refers to weakened variants with a witness, not a population-wide failure rate. The tables are not a ranking.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/atlas-results-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/atlas-results-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../docs/editorial/guide/en/atlas-results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../docs/editorial/guide/en/atlas-results.svg">
  <img src="../docs/editorial/guide/en/atlas-results.svg" width="100%" alt="Seventeen bounded experiment counts, each with a separate denominator, grouped by the question studied. This is not a ranking or a production failure rate.">
</picture>

[Русская версия рисунка](../docs/editorial/guide/ru/atlas-results.svg). The exact numerators, denominators and original outputs are also linked in the tables below.

### Evidence and time / Свидетельства и время

| Executable question / Вопрос | Counted predicate / Что считали | Raw result |
| --- | --- | --- |
| [Epistemic · Grounded memory / Обоснованная память](unified-core-epistemic-model.mjs) | Unsupported conclusions after individual seed removal / Необоснованные выводы после удаления основания | [17,668 / 131,072](formal-audit/runs/epistemic.stdout.json) |
| [Normalization · Record usability / Пригодность записи](unified-core-normalization-model.mjs) | Premature inclusion by arrival time / Преждевременное включение | [10 / 40](formal-audit/runs/normalization.stdout.json) |
| [Geometry · Consistent snapshots / Согласованные срезы](unified-core-geometry-model.mjs) | Naive cuts that fail / Несогласованные срезы | [516 / 1,024](formal-audit/runs/geometry.stdout.json) |
| [Composition · Simulated versus observed / Модель и наблюдение](unified-core-composition-model.mjs) | Weakened systems with a witness / Ослабленные системы с контрпримером | [3 / 3](formal-audit/runs/composition.stdout.json) |
| [Evolution · Shared source lineage / Общие источники](unified-core-evolution-model.mjs) | Splits with shared roots / Разбиения с общими корнями | [386 / 602](formal-audit/runs/evolution.stdout.json) |

### Planning and constraints / Планирование и ограничения

| Executable question / Вопрос | Counted predicate / Что считали | Raw result |
| --- | --- | --- |
| [Intelligence · Two-step acquisition / Двухшаговая проверка](unified-core-intelligence-model.mjs) | Cases where greedy lost / Проигрыш жадной стратегии | [432 / 32,928](formal-audit/runs/intelligence.stdout.json) |
| [Optimization · Shared inputs / Общие данные](unified-core-optimization-model.mjs) | Combined shared-exact vs isolated-greedy improvements / Выигрыш совместного выбора с общими данными | [38,961 / 296,352](formal-audit/runs/optimization.stdout.json) |
| [Resource · Reservations / Резервы](unified-core-resource-model.mjs) | Bad transitions with early release / Ошибочные переходы при раннем снятии резерва | [200 / 332](formal-audit/runs/resource.stdout.json) |

### Execution and recovery / Исполнение и восстановление

| Executable question / Вопрос | Counted predicate / Что считали | Raw result |
| --- | --- | --- |
| [Readset · Concurrent changes / Параллельные изменения](unified-core-readset-model.mjs) | Violations with local checks / Нарушения при локальной проверке | [2 / 6](formal-audit/runs/readset.stdout.json) |
| [Bounded · Duplicate dispatch / Повторное действие](unified-core-bounded-model.mjs) | Weakened variants with a witness / Ослабленные варианты с контрпримером | [3 / 3](formal-audit/runs/bounded.stdout.json) |
| [Contract · Request identity / Идентичность запроса](unified-core-contract-model.mjs) | Mismatches when scope is omitted / Расхождения без учёта области | [672 / 4,096](formal-audit/runs/contract.stdout.json) |
| [Liveness · Deadline / Срок подтверждения](unified-core-liveness-model.mjs) | Traces failing without a deadline / Нарушения без срока ответа | [1,600 / 3,125](formal-audit/runs/liveness.stdout.json) |
| [Physical · Event persistence / Хранение событий](unified-core-physical-model.mjs) | Gaps in the split-commit variant / Разрывы при раздельной записи | [67 / 275](formal-audit/runs/physical.stdout.json) |

### Access and combined rules / Доступ и совместные правила

| Executable question / Вопрос | Counted predicate / Что считали | Raw result |
| --- | --- | --- |
| [Authority · Delegated permission / Делегированное право](unified-core-authority-model.mjs) | Failing traces with child check alone / Нарушения при проверке только дочернего права | [154 / 32,768](formal-audit/runs/authority.stdout.json) |
| [Privacy · Visible metadata / Видимые метаданные](unified-core-privacy-model.mjs) | Distinguishable pairs with metadata / Различимые пары при раскрытии метаданных | [3,706 / 14,043](formal-audit/runs/privacy.stdout.json) |
| [Independence · Invariant groups / Группы инвариантов](unified-core-independence-model.mjs) | Groups with an isolated violation / Группы с изолированным нарушением | [7 / 7](formal-audit/runs/independence.stdout.json) |
| [Joint · Combined guards / Совместные условия](unified-core-joint-model.mjs) | Variants with a failing trace / Варианты с нарушением | [10 / 10](formal-audit/runs/joint.stdout.json) |

<a id="run-the-finite-models"></a>

## Reproduce the results

From the repository root:

```sh
node research/unified-core-run-suite.mjs
python3 -B scripts/validate-investigation.py
python3 -B scripts/recount_atlas.py
```

The historical local reproduction used Node 24.24.0 and passed all 17 models. The suite returns individual JSON outputs and the aggregate status. The independent Python recount covers selected finite calculations; see its [scope](../docs/atlas-v2/review.md). To preserve fresh raw logs, use an empty output directory outside the repository:

```sh
python3 -B research/formal-audit/replay_driver.py . /tmp/palpatine-new-run
```

See [reproduction notes](REPRODUCTION.md), [formal audit](formal-audit/README.md), [per-model inventory](formal-audit/model_inventory.json) and [recorded replay](unified-core-replay-016.json). The [public replay](../evidence/model-replay-local.json) is the recorded local reproduction.

## Reading path for deeper review

| Need | Entry |
| --- | --- |
| Understand the mathematical assumptions and what a bounded result means | [Foundations](FOUNDATIONS.md) · [Proof assumptions](formal-audit/theorem_assumptions.md) |
| Inspect a failure, not just a successful run | [Minimal counterexamples and factor separation](formal-audit/counterexamples.md) |
| Study the declared model obligations | [Selected obligation register](unified-core-obligations-009.json) · [Reference design](../ARCHITECTURE.md) |
| Review the next scientific validation needed | [Research results and limits](../docs/RESEARCH_RESULTS.md) · [Method controls](../methodology/README.md#what-the-controls-do-and-do-not-establish) |

The selected obligation register contains 98 records and 45 proposed refinements. They are re-anchored to a pinned public snapshot by file path, Git blob and 1-based line. 97 source lines match the earlier extracted wording exactly; one is equivalent after the project-name change and is explicitly labelled. The pinned public snapshot is the source anchor, not the original historical extraction revision. Historical consolidation provenance is unavailable in this public projection; proposed and review statuses remain unchanged. The [experimental V0 profile](../architecture/implementation/v0-profile.md) is a proposed independent-design boundary, not a vendor implementation plan.

**Verification boundary:** passing a finite test establishes only the specified property in the enumerated domain and assumptions. No production benchmark, universally safe behavior, complete model of a private architecture or externally validated scientific advantage follows. Normative promotion in the independent design requires a versioned decision, compatibility analysis and executable evidence.

## Русский

**Что здесь проверяется:** 17 исполняемых математических моделей изучают ошибки, которые возникают при упрощении правил работы собственной архитектуры. Перебираются небольшие конечные пространства, чтобы увидеть причину нарушения и сравнить расчёт с эталоном.

Самый простой пример: A поддерживает B, B поддерживает A. Если внешнее основание исчезло, два вывода не должны оставаться истинными только потому, что они поддерживают друг друга. В [этом конечном эксперименте](../docs/atlas-v2/gallery.ru.md#epistemic) упрощённый пересчёт дал 17 668 таких случаев из 131 072 удалений одного начального литерала. Пересчёт с нуля совпал с независимым обходом графа во всех 196 608 сравнениях. Это не число отказов реальной системы.

[Галерея всех 17 экспериментов](../docs/atlas-v2/gallery.ru.md) · [Сводная визуализация](../docs/editorial/guide/ru/atlas-results.svg) · [Запуск команд](#reproduce-the-results)

В таблицах выше каждая дробь имеет собственный знаменатель. Ни суммирование этих дробей, ни пересчёт их в общий процент не имеют научного смысла. Модели не исполняют Palantir и не доказывают, что у поставщика используются именно эти алгоритмы. Математические основания, контрпримеры и ограничения доступны для отдельной проверки.

[Метод EWTAR](../methodology/README.md#русский) · [Допущения моделей](formal-audit/theorem_assumptions.md) · [Реестр результатов](../docs/RESEARCH_RESULTS.md)
