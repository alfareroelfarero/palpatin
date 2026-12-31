# PALPATINE / Research guide · Путеводитель

[English overview](../README.md) · [Обзор на русском](../README.ru.md) / **Research guide · Путеводитель** / [Repository map · Карта файлов](REPOSITORY_MAP.md)

**00 / Documentation and reading routes · Документация и маршруты чтения**

## Three results, three kinds of material / Три разных результата

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="editorial/guide/en/results-map-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="editorial/guide/en/results-map-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="editorial/guide/en/results-map-dark.svg">
  <img src="editorial/guide/en/results-map.svg" width="100%" alt="Public reconstruction, independent proposed design, and bounded executable experiments; none establishes a private vendor implementation. / Публичное исследование, собственная проектная архитектура, ограниченные исполняемые эксперименты; они не устанавливают закрытую реализацию.">
</picture>

[Figure in Russian / Схема на русском](editorial/guide/ru/results-map.svg) · [Dark / Тёмная](editorial/guide/ru/results-map-dark.svg)

| Material / Материал | Explore / Изучить |
|---|---|
| **A / Public research · Публичное исследование**<br>Documented capabilities and bounded relationships; not a discovered deployment topology. / Описанные возможности и логические связи, не внутренняя топология. | [28 capabilities](../reconstruction/system/component_catalog.md) · [36 relationships](atlas-v2/relations.md) · [36 связей](atlas-v2/relations.ru.md) |
| **B / Own design · Собственная архитектура**<br>Proposed responsibilities and contracts, not a deployed service. / Проектные обязанности и контракты, не работающая платформа. | [Follow a decision](atlas-v2/walk.md) · [Путь решения](atlas-v2/walk.ru.md) · [Contracts / Контракты](../specs/README.md) |
| **C / Executable research · Исполняемое исследование**<br>Finite models, method and local synthetic scenarios. / Конечные модели, метод и локальные условные сценарии. | [17 experiments](atlas-v2/gallery.md) · [17 экспериментов](atlas-v2/gallery.ru.md) · [Active simulator v2 / Симулятор v2](agent-lifecycle/scenario_simulator/simulate_v2.py) |

> [!NOTE]
> These are separate research outputs, not successive stages of a vendor implementation. / Это отдельные результаты исследования, а не этапы реализации системы Palantir.

## Start with your question / Начните со своего вопроса

| Question / Вопрос | Open / Открыть |
|---|---|
| Which connections have supporting observations? / Чем обоснована каждая связь? | [EN](atlas-v2/relations.md) · [RU](atlas-v2/relations.ru.md) |
| What happens after approval? / Что происходит после одобрения? | [EN](atlas-v2/walk.md) · [RU](atlas-v2/walk.ru.md) |
| Which rules fail in finite models? / Какие правила нарушаются в конечных моделях? | [EN](atlas-v2/gallery.md) · [RU](atlas-v2/gallery.ru.md) |
| How do approaches compare? / Как различаются подходы? | [EN](atlas-v2/comparison.md) · [RU](atlas-v2/comparison.md#сопоставление-архитектур) |
| Can I read the scientific manuscript? / Где научная рукопись? | [EN](monograph/manuscript_en.md) · [RU](monograph/manuscript_ru.md) |
| How do I reproduce the results? / Как перепроверить результат? | [EN](atlas-v2/review.md) · [RU](atlas-v2/review.md#проверка-результатов) |

**[Seven reader routes / Семь маршрутов читателя](READING_GUIDE.md)** · **[Eight repository areas / Восемь областей репозитория](REPOSITORY_MAP.md)**

## Open the interactive research / Интерактивное исследование

- [Local architecture atlas / Локальный атлас архитектуры](atlas-v2/index.html): explores relationships, responsibilities and recorded model results from the downloaded checkout. / Связи, обязанности и сохранённые результаты из скачанной копии.
- [Offline exhibition / Офлайн-экспозиция](exhibition/README.md): the preserved Stage 15 walkthrough and evidence graph, not the current v2 validator. / Сохранённая экспозиция 15-го этапа и граф свидетельств, не актуальный валидатор v2.
- [Active local tools / Актуальные локальные инструменты](repo-engineering/README.md): runnable quickstart, EWTAR 2.0 and complete verification setup. / Запуск, EWTAR 2.0 и комплексная проверка.

Download and open the HTML files locally in a browser; GitHub can display HTML as source. No external action is performed by either local exhibit. / Скачайте проект и откройте HTML в браузере: GitHub может показать его код. Ни одна локальная экспозиция не выполняет реальные внешние действия.

## From a statement to its source / От вывода к источнику

**S** = source, **O** = observation, **I** = relationship, **C** = claim, **U** = open question. Follow these identifiers through the [evidence map](EVIDENCE_MAP.md) and [provenance graph](../reconstruction/provenance/README.md); inspect both status and scope. The [design specification](../ARCHITECTURE.md) is a separate authorial proposal.

**S** — источник, **O** — наблюдение, **I** — связь, **C** — утверждение, **U** — открытый вопрос. В [карте свидетельств](EVIDENCE_MAP.md) и [графе происхождения](../reconstruction/provenance/README.md) проверьте статус и границы применимости записи. [Спецификация](../ARCHITECTURE.md) — самостоятельный авторский проект.

[Evidence method / Метод EWTAR 2.0](../methodology/ewtar2/README.md) · [Terminology / Термины](GLOSSARY.md) · [Scientific figures / Научные схемы](visual-atlas/README.md)

[Repository map / Карта](REPOSITORY_MAP.md) · [Edition / Редакция](../RELEASE.md) · [Citation / Цитирование](../CITATION.cff) · [Rights / Права](repo-engineering/release_checklist.md#rights-and-provenance-boundary--права-на-материалы)
