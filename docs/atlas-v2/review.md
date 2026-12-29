# Reproduction and external review

[Русский](#проверка-результатов) · [English gallery](gallery.md) · [Галерея](gallery.ru.md)

**Review status.** The repository contains local replications. No external review or acceptance is established. This protocol lets another group challenge the three examples without trusting the diagrams. A disagreement is a result worth reporting.

## Independent implementation

Record the exact revision with `git rev-parse HEAD`. Use the same commit for source, inputs and results. Work in a fresh checkout with Python 3.12 and Node 24.24.0. These commands use their standard libraries.

```sh
python3 scripts/recount_atlas.py
node research/unified-core-epistemic-model.mjs
node research/unified-core-readset-model.mjs
node research/unified-core-normalization-model.mjs
```

The [Python recount](../../scripts/recount_atlas.py) calculates each result before reading the [stored JS replay](../../evidence/model-replay-local.json). The full validation suite also compares a fresh run of all 17 models with the replay. The two implementations share the problem definitions. Agreement does not validate those assumptions.

| Question | Alternate derivation | Expected output | What would refute it? |
|---|---|---|---|
| Can a retracted source leave unsupported conclusions? | Enumerate all 16 subsets for each of 4,096 loop-free four-vertex graphs. For each seed set collect every fixed set. Compare the least new solution with the greatest new solution contained in the former least solution. | `epistemic [131072, 17668]` | A different count under exactly the same seed-removal domain, or a counterexample to the fixed-set characterization. |
| Can two owners both leave? | Use sets of active owners, three nonempty starting sets and both orderings. Both proposals read the original snapshot. Commit each change only if the observed subset still matches. | `readset [6, 2, 0]` | A schedule under the stated atomic validation that leaves zero active owners after checking both records. |
| Can arrival time alone admit future data? | For each pair of ticks r ≤ c on 0…3, exactly c − r cutoffs include arrival but exclude commit. Sum interval lengths. | `normalization [40, 10]` | A different count for inclusive cutoffs with the same ordering and grid. |

For the first row, a fixed set X obeys X = S ∪ successors(X). The update is monotone on a finite powerset. After a removal the former least solution is a pre-fixed point, so descending iteration from it stops at the greatest fixed point below it. Starting from the empty set yields the least fixed point. Comparing these endpoints detects unsupported persistence. This argument assumes positive unary rules. It says nothing about arbitrary reasoning engines.

## Review record

Before inspecting expected outputs, a reviewer seeking an independent replication can ask a colleague to provide only the domain definitions and freeze the implementation and results first. This public page exposes answers, so a run from this page alone is **unblinded**.

Record reviewer affiliation and conflicts, commit, runtime versions, exact command, changed assumptions, observed counts, smallest failing input and the decision for each claim (reproduced, contradicted or unresolved). Keep disagreements in the record. Follow [contribution guidance](../../CONTRIBUTING.md). No public-system test is required.

## Проверка результатов

**Статус.** Выполнена локальная перепроверка другим алгоритмом. Внешняя научная рецензия не подтверждена. Исходные предпосылки остаются общими для обеих реализаций.

Зафиксируйте коммит командой `git rev-parse HEAD` и выполните [четыре команды](#independent-implementation). Сначала Python вычисляет результаты, затем сверяет их с сохранённым выводом JavaScript.

- **Память.** Перебираем все неподвижные множества на каждом графе из четырёх вершин. После удаления основания сравниваем минимальное новое решение с максимальным новым решением внутри прежнего. Для положительных правил с одной предпосылкой получаем 17 668 расхождений на 131 072 удаления.
- **Согласованность.** Два дежурных видят один исходный снимок. Три непустых состава смены и два порядка исполнения дают шесть вариантов. Только локальная проверка оставляет смену пустой дважды. Атомарная проверка обеих записей предотвращает оба нарушения.
- **Время.** Между поступлением записи и её фиксацией ровно столько ошибочных срезов, сколько тактов разделяет эти события. На четырёх тактах получается 10 ошибок на 40 случаев.

Другой результат при тех же условиях требует разбора. Укажите версию кода, окружение, условия, фактический результат, минимальный контрпример, конфликт интересов и вывод по каждому утверждению. Изменение допущений оформляйте как отдельный эксперимент. Для слепой репликации отделите условия от ожидаемых результатов до начала работы.
