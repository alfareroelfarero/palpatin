# Technical diagrams / Подробные схемы

[English overview](../../../README.md) · [Обзор на русском](../../../README.ru.md) · [Model results / Эксперименты](../../atlas-v2/README.md)

The root README uses six editorial chapters: public research, evidence and method, independent architecture, executable example, finite experiments and reproduction. The opening map separates the three outputs. Compact diagrams serve narrow screens; dense numeric and comparison tables use native expandable sections. The figures below keep the detailed identifiers and implementation notes. Use the last column to check the underlying data.

Главный README состоит из шести глав: публичное исследование, работа со свидетельствами, авторская архитектура, исполняемый пример, конечные эксперименты и воспроизведение. Вступительная схема разделяет три результата. Для узких экранов предусмотрена компактная компоновка; подробные числовые таблицы раскрываются по необходимости. Подробные схемы содержат дополнительные обозначения и пояснения. В последнем столбце приведены исходные материалы.

| Topic / Тема | English | Русский | Source / Основание |
|---|---|---|---|
| Three separate outputs / Три отдельных результата | [Light](en/results-map.svg) · [Dark](en/results-map-dark.svg) · [Compact](en/results-map-compact.svg) · [Compact dark](en/results-map-compact-dark.svg) | [Светлая](ru/results-map.svg) · [Тёмная](ru/results-map-dark.svg) · [Компактная](ru/results-map-compact.svg) · [Компактная тёмная](ru/results-map-compact-dark.svg) | [Public catalogue / Публичный каталог](../../../reconstruction/system/system_map.json) · [Contracts / Контракты](../../../specs/README.md) · [Models / Модели](../../RESEARCH_RESULTS.md) |
| Stock / Запасы | [Light](../figures/decision.svg) · [Dark](../figures/decision-dark.svg) | [Светлая](../figures/decision-ru.svg) · [Тёмная](../figures/decision-ru-dark.svg) | [Inputs / Условия](../../reader-paths/scenario_fixtures.json) |
| Receipts / Подтверждения | [Light](../figures/receipts.svg) · [Dark](../figures/receipts-dark.svg) | [Светлая](../figures/receipts-ru.svg) · [Тёмная](../figures/receipts-ru-dark.svg) | [Historical cases / Исторические сценарии](../../agent-lifecycle/scenario_tests/acceptance_result.json) · [Active v2 tests / Действующие тесты](../../agent-lifecycle/scenario_tests/test_simulator_v2.py) |
| Public map / Карта | [Light](../architecture/public-flow.svg) · [Dark](../architecture/public-flow-dark.svg) | [Светлая](../architecture/public-flow-ru.svg) · [Тёмная](../architecture/public-flow-ru-dark.svg) | [Matrix / Матрица](../../../reconstruction/system/interface_matrix.md) |
| Evidence / Источники | [Light](../../atlas-v2/interfaces.svg) · [Dark](../../atlas-v2/interfaces-dark.svg) | [Светлая](../../atlas-v2/interfaces-ru.svg) · [Тёмная](../../atlas-v2/interfaces-ru-dark.svg) | [Observations / Наблюдения](../../EVIDENCE_MAP.md) |
| Decision / Решение | [Light](../../atlas-v2/decision-map.svg) · [Dark](../../atlas-v2/decision-map-dark.svg) | [Светлая](../../atlas-v2/decision-map-ru.svg) · [Тёмная](../../atlas-v2/decision-map-ru-dark.svg) | [Design / Проект](../../../ARCHITECTURE.md) |
| Responsibilities / Блоки | [Light](../architecture/reference-design.svg) · [Dark](../architecture/reference-design-dark.svg) | [Светлая](../architecture/reference-design-ru.svg) · [Тёмная](../architecture/reference-design-ru-dark.svg) | [Specs / Контракты](../../../specs/README.md) |
| Retraction / Отзыв основания | [Light](../../atlas-v2/cycle.svg) · [Dark](../../atlas-v2/cycle-dark.svg) | [Светлая](../../atlas-v2/cycle-ru.svg) · [Тёмная](../../atlas-v2/cycle-ru-dark.svg) | [Run / Результат](../../../research/formal-audit/runs/epistemic.stdout.json) |
| All 17 finite experiments / Все 17 конечных моделей | [Light](en/atlas-results.svg) · [Dark](en/atlas-results-dark.svg) · [Compact](en/atlas-results-compact.svg) · [Compact dark](en/atlas-results-compact-dark.svg) | [Светлая](ru/atlas-results.svg) · [Тёмная](ru/atlas-results-dark.svg) · [Компактная](ru/atlas-results-compact.svg) · [Компактная тёмная](ru/atlas-results-compact-dark.svg) | [Stored JSON / Результаты](../../../research/formal-audit/runs) |

[Diagram generator / Генератор](../../../scripts/visual_guide.py) · [Verification / Проверка](../../repo-engineering/README.md)

The full-size and compact variants in the adjacent `en/` and `ru/` directories preserve the same figure content. The root README links each figure at full scale, includes six smaller relation maps and a text register. The R-numbered receipt plates depict the frozen historical cases; active v2 checks are separate.

Полноразмерные и компактные варианты в соседних каталогах `en/` и `ru/` сохраняют содержание схем. Из README доступны полноразмерные ссылки, шесть меньших карт связей и текстовый реестр. Схемы R-сценариев отображают зафиксированную историческую приёмку; проверки действующей v2 отдельны.
