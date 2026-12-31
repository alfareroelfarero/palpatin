# How to read PALPATINE / Руководство читателя

| Question | Вопрос |
|---|---|
| [Where do public descriptions end?](atlas-v2/relations.md) | [Где заканчиваются сведения из документации?](atlas-v2/relations.ru.md) |
| [Who authorizes a change?](atlas-v2/walk.md) | [Кто разрешает изменение?](atlas-v2/walk.ru.md#разрешение) |
| [Can a conclusion survive the loss of its source?](atlas-v2/gallery.md#epistemic) | [Может ли вывод пережить свой источник?](atlas-v2/gallery.ru.md#epistemic) |
| [How do I repeat the tests?](repo-engineering/README.md) | [Как повторить проверки?](repo-engineering/README.md) |

An independent investigation of Palantir's public descriptions of Foundry, AIP and Apollo, with a bounded reconstruction and a separate reference design. It does not reveal the vendor's private implementation.

Независимое исследование публичных описаний Foundry, AIP и Apollo компании Palantir, ограниченная реконструкция и отдельная авторская референсная архитектура. Закрытая реализация компании не установлена.

**Start with the 15–30 s visitor route / Начните с короткого маршрута для посетителя:** [L0](reader-paths/reader_journeys.md#l0) ·

**Architecture atlas / Атлас архитектуры:** [Detailed architecture atlas (EN)](../README.md) · [Подробный атлас архитектуры (RU)](../README.ru.md)

The root atlas has six consecutive chapters. They are also direct entry points:

| Read in order (EN) | Читать по порядку (RU) |
|---|---|
| [01 / Public research](../README.md#chapter-01) | [01 / Публичное исследование](../README.ru.md#chapter-01) |
| [02 / Evidence and method](../README.md#chapter-02) | [02 / Метод работы со свидетельствами](../README.ru.md#chapter-02) |
| [03 / Independent architecture](../README.md#chapter-03) | [03 / Авторская архитектура](../README.ru.md#chapter-03) |
| [04 / Executable example](../README.md#chapter-04) | [04 / Исполняемый пример](../README.ru.md#chapter-04) |
| [05 / Experimental results](../README.md#chapter-05) | [05 / Результаты экспериментов](../README.ru.md#chapter-05) |
| [06 / Reproduce and review](../README.md#chapter-06) | [06 / Воспроизведение и проверка](../README.ru.md#chapter-06) |

## Choose your own route / Выберите свой маршрут

Start wherever you like; no compulsory steps. Times are design goals, not measured reading times.

Выберите любой уровень: проходить предыдущие необязательно. Время — ориентир, а не результат измерений.

| Audience / Аудитория | Question / Вопрос | Start / Начать | Go deeper / Подробнее |
|---|---|---|---|
| L0 Visitor / Посетитель | What is this? / Что это такое? | [L0 · 15–30 s / с](reader-paths/reader_journeys.md#l0) | [Scenario / Сценарий](reader-paths/scenario.md) |
| L1 Entrepreneur / Предприниматель | What decision could this support? / Какое решение можно обосновать? | [L1 · 2–3 min / мин](reader-paths/reader_journeys.md#l1) | [Options and comparison / Варианты и сравнение](reader-paths/scenario.md#comparison--сравнение) |
| L2 Junior developer / Начинающий разработчик | How do data become a result? / Как данные превращаются в результат? | [L2 · 5–10 min / мин](reader-paths/reader_journeys.md#l2) | [Full chain / Полная цепочка](reader-paths/scenario.md#full-chain--полная-цепочка) |
| L3 AI engineer / AI-инженер | What may an agent know, propose or do? / Что агент может знать, предлагать и делать? | [L3 · 15–30 min / мин](reader-paths/reader_journeys.md#l3) | [Agent lifecycle / Жизненный цикл агента](agent-lifecycle/agent_lifecycle.md) |
| L4 System architect / Системный архитектор | How are capabilities and boundaries organized? / Как организованы возможности и границы? | [L4 · 30–120 min / мин](reader-paths/reader_journeys.md#l4) | [System decomposition / Декомпозиция системы](../reconstruction/system/README.md) |
| L5 Scientist / Учёный | Which assumptions and calculations can be checked? / Какие допущения и расчёты можно проверить? | [L5 · deep study / глубокое изучение](reader-paths/reader_journeys.md#l5) | [Mathematical audit / Математический аудит](../research/formal-audit/README.md) |
| L6 Palantir specialist or independent verifier / Специалист Palantir или независимый проверяющий | What supports or could falsify each claim? / Что подтверждает или может опровергнуть вывод? | [L6 · independent review / независимая проверка](reader-paths/reader_journeys.md#l6) | [Evidence map / Карта свидетельств](EVIDENCE_MAP.md) · [Falsification / Опровержение гипотез](../reconstruction/falsification/README.md) |

## One example, different depths / Один пример, разная глубина

A fictional packaging workshop faces a delivery delay and may run out of cardboard. We follow the same records from the initial question through forecasting, comparison, separate simulated review, mock receipt and conditional update. This is not a real order, model invocation or external action. A proposal is not permission, and an unknown outcome is not success.

В вымышленном упаковочном цехе задерживается поставка и может закончиться картон. Одни и те же записи проводим от вопроса через прогноз, сравнение, отдельное условное согласование, условное получение и обновление знания. Это не реальный заказ, вызов модели или внешнее действие. Предложение не является разрешением, а неизвестный результат не считается успехом.

[Seven levels and seven audiences / Семь уровней](reader-paths/reader_journeys.md) · [One complete scenario / Один сценарий](reader-paths/scenario.md) · [18-step trace / Машиночитаемая цепочка](reader-paths/scenario_trace.json)

## What counts as evidence? / Что считается свидетельством?

We distinguish facts, indirect traces, logical reconstructions, hypotheses and unknowns. Independently authored designs and mathematical results are marked separately. The fictional scenario is not evidence of Palantir's private mechanisms.

Различаем факты, косвенные свидетельства, логические реконструкции, гипотезы и неизвестное. Авторские инженерные решения и математические результаты выделены отдельно. Вымышленный сценарий не доказывает устройство закрытых механизмов Palantir.

[Evidence map / Карта свидетельств](EVIDENCE_MAP.md) · [Original EWTAR / Исходный метод](../methodology/EWTAR_SPEC.md) · [EWTAR 2.0 kernel / Ядро](../methodology/ewtar2/README.md) · [Applied study / Применение](../reconstruction/ewtar2-application/README.md) · [Provenance / Происхождение выводов](../reconstruction/provenance/README.md) · [Unknowns / Неизвестное](../reconstruction/UNKNOWNS.md) · [Reader test protocol / Протокол проверки понимания](reader-paths/reader_test_protocol.md) (human testing not run / проверка с людьми не проводилась).

[Earlier reading guide / Предыдущая редакция](https://github.com/alfareroelfarero/palpatin/blob/17b2b22f21099f2b7150dbc08284edc71f0a4942/docs/reader-paths/archive/reading-guide.md) · [Atlas / Атлас](ATLAS.md) · [Glossary / Словарь](GLOSSARY.md) · [Repository map / Карта репозитория](REPOSITORY_MAP.md)
