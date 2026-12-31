# How to read PALPATINE / Руководство читателя

[Overview · EN](../README.md) · [Обзор · RU](../README.ru.md) / [Research guide · Путеводитель](README.md) / **Reader routes · Маршруты** / [Repository map · Карта](REPOSITORY_MAP.md)

**00 / Reader routes · Маршруты читателей**

## Choose your own route / Выберите свой маршрут

Choose by question, not by technical rank. Open the listed material directly; the L0–L6 links are optional deeper routes. Durations are design goals, not measured reading times.

Выбирайте по своему вопросу, а не по уровню знаний. Ссылки сразу открывают материал; L0–L6 — подробные маршруты по желанию. Время является ориентиром, а не замером.

| Who / Кто | What do you want to understand? / Что хотите понять? | Start here / Начать отсюда |
|---|---|---|
| **L0 · Visitor / Посетитель**<br>15–30 s / с | What did the research discover, design and test? / Что исследовано, спроектировано и испытано? | [Overview EN](../README.md) · [Обзор RU](../README.ru.md) · [L0](reader-paths/reader_journeys.md#l0) |
| **L1 · Entrepreneur / Предприниматель**<br>2–3 min / мин | Which decision could this support, and under which assumptions? / Какое решение можно обосновать и при каких допущениях? | [Delivery scenario / Сценарий поставки](reader-paths/scenario.md#comparison--сравнение) · [L1](reader-paths/reader_journeys.md#l1) |
| **L2 · Developer / Разработчик**<br>5–10 min / мин | How do records become a reproducible result? / Как записи превращаются в воспроизводимый результат? | [Full chain / Полная цепочка](reader-paths/scenario.md#full-chain--полная-цепочка) · [Run / Запустить](repo-engineering/README.md) · [L2](reader-paths/reader_journeys.md#l2) |
| **L3 · AI engineer / AI-инженер**<br>15–30 min / мин | What may an agent know, propose, execute or retain? / Что агент вправе знать, предложить, выполнить или сохранить? | [Agent lifecycle / Жизненный цикл](agent-lifecycle/agent_lifecycle.md) · [Active v2 guards / Проверки v2](agent-lifecycle/scenario_simulator/v2_guards.json) · [L3](reader-paths/reader_journeys.md#l3) |
| **L4 · System architect / Системный архитектор**<br>30–120 min / мин | How do the public capability map and proposed design differ? / Чем публичная карта отличается от авторской архитектуры? | [Public decomposition / Публичная декомпозиция](../reconstruction/system/README.md) · [Own design / Собственный проект](../ARCHITECTURE.md) · [L4](reader-paths/reader_journeys.md#l4) |
| **L5 · Scientist / Учёный**<br>Deep study / Глубокое изучение | Which assumptions, calculations and limits can be checked? / Какие допущения, расчёты и ограничения проверяемы? | [Mathematical audit / Математический аудит](../research/formal-audit/README.md) · [EWTAR 2.0](../methodology/ewtar2/README.md) · [L5](reader-paths/reader_journeys.md#l5) |
| **L6 · Specialist or independent verifier / Специалист или независимый проверяющий** | What would support or falsify each claim? / Что подтверждает или опровергает утверждение? | [Evidence map / Свидетельства](EVIDENCE_MAP.md) · [Falsification / Опровержение](../reconstruction/falsification/README.md) · [L6](reader-paths/reader_journeys.md#l6) |

**[Seven detailed routes / Семь подробных маршрутов](reader-paths/reader_journeys.md)** · [Reader test protocol / Протокол проверки понимания](reader-paths/reader_test_protocol.md) (human testing not run / проверка с людьми не проводилась).

## The complete root atlas / Полный атлас

An independent investigation of Palantir's public descriptions of Foundry, AIP and Apollo, with a bounded reconstruction and a separate reference design. It does not reveal the vendor's private implementation.

Независимое исследование публичных описаний Foundry, AIP и Apollo, ограниченная реконструкция и отдельный авторский проект. Закрытая реализация компании не установлена.

Read the detailed architecture atlas from start to finish, or go straight to any chapter. / Прочитайте подробный атлас целиком или сразу откройте нужную главу.

| Read in order (EN) | Читать по порядку (RU) |
|---|---|
| [01 / Public research](../README.md#chapter-01) | [01 / Публичное исследование](../README.ru.md#chapter-01) |
| [02 / Evidence and method](../README.md#chapter-02) | [02 / Метод работы со свидетельствами](../README.ru.md#chapter-02) |
| [03 / Independent architecture](../README.md#chapter-03) | [03 / Авторская архитектура](../README.ru.md#chapter-03) |
| [04 / Executable example](../README.md#chapter-04) | [04 / Исполняемый пример](../README.ru.md#chapter-04) |
| [05 / Experimental results](../README.md#chapter-05) | [05 / Результаты экспериментов](../README.ru.md#chapter-05) |
| [06 / Reproduce and review](../README.md#chapter-06) | [06 / Воспроизведение и проверка](../README.ru.md#chapter-06) |

[Detailed architecture atlas EN](../README.md) · [Подробный атлас RU](../README.ru.md) · [All eight directories / Восемь областей](REPOSITORY_MAP.md)

## One example, different depths / Один пример, разная глубина

A fictional packaging workshop faces a delivery delay and may run out of cardboard. We follow the same records through forecasting, comparison, separate simulated review, mock receipt and conditional update. This is not a real order, model invocation or external action. A proposal is not permission, and an unknown outcome is not success.

В вымышленном упаковочном цехе задерживается поставка и может закончиться картон. Одни и те же записи проводим через прогноз, сравнение, условное согласование, условное подтверждение и обновление знания. Это не реальный заказ, вызов модели или внешнее действие. Предложение не является разрешением, а неизвестный результат не считается успехом.

| Question / Вопрос | Open / Открыть |
|---|---|
| Where do public descriptions end? / Где заканчиваются сведения из документации? | [EN](atlas-v2/relations.md) · [RU](atlas-v2/relations.ru.md) |
| Who authorizes a change? / Кто разрешает изменение? | [EN](atlas-v2/walk.md) · [RU](atlas-v2/walk.ru.md#разрешение) |
| Can a conclusion survive the loss of its source? / Может ли вывод пережить свой источник? | [EN](atlas-v2/gallery.md#epistemic) · [RU](atlas-v2/gallery.ru.md#epistemic) |
| How can I repeat the tests? / Как повторить проверки? | [Setup / Инструкция](repo-engineering/README.md) |

[Scenario / Сценарий](reader-paths/scenario.md) · [18-step historical trace / Машиночитаемая цепочка](reader-paths/scenario_trace.json) · [Active simulator v2 / Актуальное локальное демо](agent-lifecycle/scenario_simulator/simulate_v2.py)

The [historical acceptance baseline](agent-lifecycle/scenario_tests/acceptance_result.json) preserves 31 recorded cases. The [active v2 tests](agent-lifecycle/scenario_tests/test_simulator_v2.py) check additional local guards. / 31 сохранённый случай относится к исторической проверке. Дополнительные ограничения проверяются отдельными тестами активной версии v2.

## What counts as evidence? / Что считается свидетельством?

Facts, indirect traces, logical reconstructions, hypotheses and unknowns are different kinds of knowledge, not numerical confidence ranks. Independently authored designs and mathematical results are marked separately. The fictional scenario is not evidence of Palantir's private mechanisms.

Факты, косвенные свидетельства, логические реконструкции, гипотезы и неизвестное — разные виды знания, а не числовые уровни достоверности. Авторские инженерные решения и математические результаты выделены отдельно. Вымышленный сценарий не доказывает устройство закрытых механизмов Palantir.

[Evidence map / Карта свидетельств](EVIDENCE_MAP.md) · [Original EWTAR / Исходный метод](../methodology/EWTAR_SPEC.md) · [EWTAR 2.0 kernel / Ядро](../methodology/ewtar2/README.md) · [Applied study / Применение](../reconstruction/ewtar2-application/README.md) · [Provenance / Происхождение выводов](../reconstruction/provenance/README.md) · [Unknowns / Неизвестное](../reconstruction/UNKNOWNS.md)

[Research guide / Путеводитель](README.md) · [Repository map / Карта](REPOSITORY_MAP.md) · [Scientific atlas / Научный атлас](visual-atlas/README.md) · [Earlier atlas / Прежний атлас](ATLAS.md) · [Glossary / Словарь](GLOSSARY.md)

[Earlier reading guide / Предыдущая редакция](https://github.com/alfareroelfarero/palpatin/blob/17b2b22f21099f2b7150dbc08284edc71f0a4942/docs/reader-paths/archive/reading-guide.md) · [Edition / Редакция](../RELEASE.md) · [Citation / Цитирование](../CITATION.cff) · [Rights / Права](repo-engineering/release_checklist.md#rights-and-provenance-boundary--права-на-материалы)
