# Repository map / Карта репозитория

[Overview](../README.md) · [Обзор](../README.ru.md) · [Guide / Путеводитель](README.md)

| Directory | Contents / Содержание | Entry points / С чего начать |
|---|---|---|
| [docs](README.md) | Research narrative / Обзор исследования | [Atlas / Атлас](atlas-v2/README.md) · [Figures / Схемы](visual-atlas/README.md) |
| [evidence](../evidence/README.md) | Source records / Исходные записи | [Observations / Наблюдения](EVIDENCE_MAP.md) · [Sources / Источники](../evidence/source-index.json) |
| [reconstruction](../reconstruction/README.md) | Logical map / Логическая карта | [Interfaces / Интерфейсы](../reconstruction/system/interface_matrix.md) · [Alternatives / Альтернативы](../reconstruction/falsification/README.md) · [Applied EWTAR / Применение](../reconstruction/ewtar2-application/README.md) |
| [methodology](../methodology/README.md) | Evidence rules / Методика | [Protocol / Протокол](../methodology/PROTOCOL.md) · [Original EWTAR specification](../methodology/EWTAR_SPEC.md) · [EWTAR 2.0 kernel / Ядро](../methodology/ewtar2/README.md) |
| [architecture](../architecture/README.md) | Proposed design / Проект архитектуры | [Overview / Обзор](../ARCHITECTURE.md) · [V0](../architecture/implementation/v0-profile.md) |
| [specs](../specs/README.md) | Design contracts / Контракты проекта | [Domain / Предметная область](../specs/README.md#domain-и-epistemic) |
| [research](../research/README.md) | Finite models / Конечные модели | [Foundations / Основания](../research/FOUNDATIONS.md) · [Reproduction / Воспроизведение](../research/REPRODUCTION.md) |
| [scripts](../scripts/README.md) | Executable checks / Команды проверки | [Demo / Демо](../scripts/quickstart.py) · [Audit / Проверка](repo-engineering/README.md) |

## Independent reference design: deep reading

Follow [one decision](atlas-v2/walk.md) through the proposed design, then compare the [simulator](agent-lifecycle/scenario_simulator/simulate.py) with the [recorded cases](agent-lifecycle/scenario_tests/acceptance_result.json). The simulator implements a limited subset.

Проследите [путь решения](atlas-v2/walk.ru.md) и сопоставьте [18 переходов](reader-paths/scenario_trace.json) с [исполняемой частью](agent-lifecycle/executable_subset.json). Десять этапов схемы и восемнадцать переходов симулятора показывают процесс с разной степенью детализации.

## Verification boundary

[Local checks](repo-engineering/README.md) cover files, links, model outputs and simulated behavior. [External review](atlas-v2/review.md) is a separate step.

Локальные проверки охватывают файлы, ссылки, модели и симуляции. Проверка закрытой системы поставщика в исследование не входит.

[Documentation sources / Источники документации](documentation_pipeline.md) · [Change history / История](../CHANGELOG.md) · [Citation / Цитирование](../CITATION.cff)
