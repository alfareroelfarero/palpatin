# Technical diagrams / Подробные схемы

[English overview](../../../README.md) · [Обзор на русском](../../../README.ru.md) · [Model results / Эксперименты](../../atlas-v2/README.md)

The README uses compact diagrams for narrow screens. The figures below keep the detailed identifiers and implementation notes. Use the last column to check the underlying data.

Для узких экранов предусмотрена компактная компоновка. Подробные схемы содержат дополнительные обозначения и пояснения. В последнем столбце приведены исходные материалы.

| Topic / Тема | English | Русский | Source / Основание |
|---|---|---|---|
| Stock / Запасы | [Light](../figures/decision.svg) · [Dark](../figures/decision-dark.svg) | [Светлая](../figures/decision-ru.svg) · [Тёмная](../figures/decision-ru-dark.svg) | [Inputs / Условия](../../reader-paths/scenario_fixtures.json) |
| Receipts / Подтверждения | [Light](../figures/receipts.svg) · [Dark](../figures/receipts-dark.svg) | [Светлая](../figures/receipts-ru.svg) · [Тёмная](../figures/receipts-ru-dark.svg) | [Cases / Сценарии](../../agent-lifecycle/scenario_tests/acceptance_result.json) |
| Public map / Карта | [Light](../architecture/public-flow.svg) · [Dark](../architecture/public-flow-dark.svg) | [Светлая](../architecture/public-flow-ru.svg) · [Тёмная](../architecture/public-flow-ru-dark.svg) | [Matrix / Матрица](../../../reconstruction/system/interface_matrix.md) |
| Evidence / Источники | [Light](../../atlas-v2/interfaces.svg) · [Dark](../../atlas-v2/interfaces-dark.svg) | [Светлая](../../atlas-v2/interfaces-ru.svg) · [Тёмная](../../atlas-v2/interfaces-ru-dark.svg) | [Observations / Наблюдения](../../EVIDENCE_MAP.md) |
| Decision / Решение | [Light](../../atlas-v2/decision-map.svg) · [Dark](../../atlas-v2/decision-map-dark.svg) | [Светлая](../../atlas-v2/decision-map-ru.svg) · [Тёмная](../../atlas-v2/decision-map-ru-dark.svg) | [Design / Проект](../../../ARCHITECTURE.md) |
| Responsibilities / Блоки | [Light](../architecture/reference-design.svg) · [Dark](../architecture/reference-design-dark.svg) | [Светлая](../architecture/reference-design-ru.svg) · [Тёмная](../architecture/reference-design-ru-dark.svg) | [Specs / Контракты](../../../specs/README.md) |
| Retraction / Отзыв основания | [Light](../../atlas-v2/cycle.svg) · [Dark](../../atlas-v2/cycle-dark.svg) | [Светлая](../../atlas-v2/cycle-ru.svg) · [Тёмная](../../atlas-v2/cycle-ru-dark.svg) | [Run / Результат](../../../research/formal-audit/runs/epistemic.stdout.json) |
| All 17 finite experiments / Все 17 конечных моделей | [Light](en/atlas-results.svg) · [Dark](en/atlas-results-dark.svg) · [Compact](en/atlas-results-compact.svg) · [Compact dark](en/atlas-results-compact-dark.svg) | [Светлая](ru/atlas-results.svg) · [Тёмная](ru/atlas-results-dark.svg) · [Компактная](ru/atlas-results-compact.svg) · [Компактная тёмная](ru/atlas-results-compact-dark.svg) | [Stored JSON / Результаты](../../../research/formal-audit/runs) |

[Diagram generator / Генератор](../../../scripts/visual_guide.py) · [Verification / Проверка](../../repo-engineering/README.md)
