<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="docs/plates/palpatine-banner-light.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE. Скульптурный трон в окружении радиальных галерей.">
</picture>

<a id="b01"></a>
<a id="palpatine--исследование-архитектуры"></a>
<a id="как-ии-агент-узнаёт-что-произошло-на-самом-деле"></a>
<a id="palpatine"></a>
<a id="как-агент-проверяет-результат"></a>

# PALPATINE — архитектурный атлас

**PALPATINE** — независимое исследование архитектуры Palantir Foundry, AIP и Apollo. В нашем симуляторе можно увидеть, что агент знает о результате своего действия.

**[English](README.md)** · [Запуск](#воспроизведение) · [Карта Palantir](#как-связаны-foundry-aip-и-apollo) · [Архитектура](#архитектура) · [Аналоги](#как-устроены-восемь-смежных-проектов) · [17 моделей](#все-17-экспериментов-с-кодом-и-результатами) · [Источники](#границы-исследования) · [EWTAR 2.0](#как-ewtar-оценивает-свидетельства) · [Технологии](#technology-map)

<img src="docs/editorial/guide/atlas-badges.svg" width="356" alt="Редакция 2.7; Python 3.12; Node.js 24.24.0">

[![CI ветки main](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml) · Статус опубликованной main, не черновика.

**[Исполняемый EWTAR 2.0](methodology/ewtar2/README.md) · [Применение метода](reconstruction/ewtar2-application/README.md) · [Редакция 2.7](RELEASE.md)**

**Исследовательский атлас · три разных уровня результата**

| Уровень | Посмотреть результат |
| --- | --- |
| **Реконструкция** | [28 функций / 6 групп](#b03) · [36 логических связей](docs/atlas-v2/relations.ru.md) |
| **Авторский проект** | [67 проектных контрактов](specs/README.md) · [Владение и память](#b05) |
| **Исполняемые модели** | [17 конечных моделей](#b18) · [31/31 локальных сценариев](docs/agent-lifecycle/scenario_tests/acceptance_result.json) |

**Реестр свидетельств:** [129 ссылок](evidence/source-index.json) · [112 наблюдений](evidence/observations.json) (5 сверены, 107 предложены) · [519 записей / 526 связей](reconstruction/provenance/evidence_graph.json). 13 наблюдений из 12 позднее прочитанных публичных страниц составляют отдельный слой.

> [!IMPORTANT]
> Это исследование публичных документов, собственный гражданский проект и исполняемые конечные модели. Это не исходный код Palantir, не развёрнутая платформа и не доказательство её закрытого устройства.

**[Изучить офлайн-экспозицию](docs/exhibition/README.md)**: скачайте HTML и откройте локально интерактивный граф свидетельств и ход решения. Или продолжите знакомство на примере ниже.

В мастерской заканчивается картон. Диспетчер одобряет поставку двумя партиями. Инструмент меняет заказ, но ответ теряется. **Отправить команду ещё раз?**

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/outcome-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/outcome-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/outcome-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/outcome.svg">
  <img src="docs/editorial/guide/ru/outcome.svg" width="100%" alt="Заказ изменён один раз. В R13 подтверждение найдено, в R11 результат неизвестен.">
</picture>

Агент сначала ищет подтверждение. Если выяснить исход не удалось, он останавливается и не записывает успех в память. Симулятор работает локально на условных данных.

По открытым материалам мы составили карту из **28 функций и 36 связей**. Для собственной архитектуры построили **17 исполняемых моделей** и проверили, какие ошибки возможны при работе со временем, правами и памятью.

- **[Сравнить два графика](#воспроизведение)** — почему полный склад скрыл дефицит в 240 листов?
- **[Проследить потерю ответа](#что-сделал-инструмент-и-что-об-этом-знает-агент)** — когда агент смог восстановить подтверждение?
- **[Убрать единственный источник](#эксперимент)** — смогут ли два утверждения поддерживать друг друга?

<a id="b19"></a>

## Воспроизведение

Склонируйте репозиторий и запустите пример с мастерской на Python 3.12. Достаточно стандартной библиотеки. После клонирования демо работает офлайн, без ключей API, базы данных и языковой модели.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
git rev-parse HEAD
python3 scripts/quickstart.py --lang ru
```

Для цитирования и точного повторения сохраните напечатанный SHA. Если воспроизводите другую зафиксированную редакцию, сначала переключитесь локально на её точный коммит. Предыдущие редакции: [2.6](https://github.com/alfareroelfarero/palpatin/tree/f2eb68423c1f3d011ef97d454293342fa2a839e2) и историческая зафиксированная [2.5](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843).

```text
WAIT  | h72:   0 | h96: 960 | дефицит: 240
SPLIT | h72: 480 | h96: 720 | дефицит: 0
```

В двух строках показаны остатки на 72-м и 96-м часах и накопленный дефицит.

[Код демо](scripts/quickstart.py) · [Ожидаемые результаты](docs/agent-lifecycle/scenario_tests/acceptance_result.json)

<a id="b04"></a>
<a id="один-пример-в-мастерской-заканчивается-картон"></a>

### Почему склад полон, а мастерская простаивала?

В мастерской 720 листов картона. Каждый час уходит 10 листов. Поставку 960 листов перенесли с 48-го часа на 96-й. Стоит ли просить половину заказа в исходный срок?

**WAIT — ждать всю партию.** На 72-м часу картон закончится. После поставки на складе будет 960 листов, хотя за время простоя мастерской не хватило 240 листов. Поздняя поставка не вернёт потерянные часы.

**SPLIT — разделить поставку.** Если в каждый из двух сроков привезут по 480 листов, того же объёма заказа хватит без перерыва. Модель не оценивает стоимость и возможность такой доставки.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/decision-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/decision-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/decision-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/decision.svg">
  <img src="docs/editorial/guide/ru/decision.svg" width="100%" alt="На 72-м часу в варианте WAIT картон закончился. В варианте SPLIT осталось 480 листов.">
</picture>

[Условия задачи](docs/reader-paths/scenario.md) · [Данные и расчёты](docs/reader-paths/scenario_fixtures.json)

### Что изменит один час задержки?

Запаса хватит на **720 ÷ 10 = 72 часа**. За 96 часов мастерской нужны 960 листов. При постоянном расходе достаточно получить хотя бы 240 листов к 72-му часу. Первая партия из 480 даёт запас ещё в 240 листов. Симулятор сравнивает два заданных графика. Оптимальный размер партии он не ищет.

Запустите этот фрагмент Python из корня репозитория. Меняется только время первого прибытия. В начале каждого шага модель списывает расход за час, затем принимает поставку.

```python
from runpy import run_path

demo = run_path("docs/agent-lifecycle/scenario_simulator/simulate.py")
data = demo["fixture"]()
for hour in (48, 72, 73, 84):
    plan = {"receipts": [{"hour": hour, "quantity": 480},
                         {"hour": 96, "quantity": 480}]}
    last = demo["calculate"](data, plan)[-1]
    print(hour, last["unmet_demand_cumulative"])
```

| Первая поставка, час | Дефицит к 96-му часу, листов |
| --- | --- |
| 48 | 0 |
| 72 | 0 |
| 73 | 10 |
| 84 | 120 |

Опоздание с 72-го на 73-й час оставляет без покрытия десять листов спроса. Если смотреть только на конечный запас, простой легко пропустить. Здесь вызывается только функция расчёта остатков. Команда на изменение заказа не отправляется.

<a id="b06"></a>
<a id="полный-жизненный-цикл-агента"></a>

### Что делает симулятор при потере подтверждения

Симулятор предлагает разделить поставку. Реальному поставщику ничего не отправляется. Условный диспетчер может отклонить предложение до вызова инструмента. Если инструмент уже сработал, а подтверждение потерялось, симулятор запрашивает статус. При остановке до проверки результат остаётся неизвестным. **Потеря подтверждения не приводит к повторной отправке команды.**

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/receipts-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/receipts-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/receipts-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/receipts.svg">
  <img src="docs/editorial/guide/ru/receipts.svg" width="100%" alt="Отказ блокирует отправку. При потере ответа агент сверяет статус. При остановке результат может остаться неизвестным.">
</picture>

```sh
python3 scripts/quickstart.py --json
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate.py --fault deny_review
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate.py --fault lost_receipt
python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate.py --fault abort_after_commit
```

Сопоставьте в JSON число вызовов, изменений, сверок и записей в памяти. Симулятор считает изменения даже тогда, когда агент не видит подтверждения.

## Что сделал инструмент и что об этом знает агент

Прочитайте строку **R11** слева направо. Инструмент один раз изменил условный заказ. Агент остановился до проверки подтверждения, поэтому у него нет оснований записать успех. В **R13** количество изменений такое же. Одна проверка статуса возвращает подтверждение, и агент узнаёт результат.

| Сценарий | Вызовы | Изменения | Сверки | Итог | Записи в памяти |
| --- | --- | --- | --- | --- | --- |
| R01 · Штатный запуск | 1 | 1 | 0 | `COMPLETED` | 1 |
| R06 · `deny_review` | 0 | 0 | 0 | `DENIED` | 0 |
| R06-expired · `expired_approval` | 0 | 0 | 0 | `STALE_DATA` | 0 |
| R08 · `duplicate` | 2 | 1 | 0 | `COMPLETED` | 1 |
| R11 · `abort_after_commit` | 1 | 1 | 0 | `UNKNOWN_RECEIPT` | 0 |
| R13 · `lost_receipt` | 1 | 1 | 1 | `COMPLETED` | 1 |
| R14 · `lost_receipt` + `reconcile_unavailable` | 1 | 1 | 2 | `UNKNOWN_RECEIPT` | 0 |
| R18 · `revoke_after_receipt` | 1 | 1 | 0 | `DENIED` | 0 |

**R08** дважды отправляет одинаковый запрос. Локальный журнал узнаёт ключ и содержимое команды, поэтому изменение одно. В **R18** после получения подтверждения доступ отозван. Само подтверждение не даёт права сохранить вывод. Все счётчики относятся к одному изолированному запуску.

[Сценарии и результаты (31)](docs/agent-lifecycle/scenario_tests/acceptance_result.json) · [Посмотреть код журнала](docs/agent-lifecycle/scenario_simulator/simulate.py)

### 18 переходов штатного сценария

| Этап | Штатный ход симуляции |
|---|---|
| Данные | T01 Получить вопрос о поставке → T02 проверить доступ → T03 прочитать пять записей → T04 сохранить оба срока → T05 проверить объёмы и единицы измерения. |
| Контекст | T06 Связать объекты → T07 построить представление → T08 прочитать снимок → T09 собрать контекст. Эти четыре метки иллюстрируют проект. Движок онтологии и языковая модель не запускаются. |
| Предложение | T10 Рассчитать срок исчерпания запаса → T11 выбрать два графика → T12 сравнить → T13 предложить разделение при заданных условиях. |
| Согласование | T14 Привязать разрешение к снимку и предложению → T15 записать намерение в память. |
| Результат | T16 Проверить имитацию подтверждения → T17 сверить с прогнозом → T18 сохранить вывод только в рамках запуска. |

[Симулятор](docs/agent-lifecycle/scenario_simulator/simulate.py) · [Ограничения](docs/agent-lifecycle/executable_subset.json) · [Все переходы](docs/agent-lifecycle/agent_lifecycle.md) · [Результаты тестов](docs/agent-lifecycle/scenario_tests/acceptance_result.json)

<details>
<summary>Раскрыть последовательность и автомат состояний (Mermaid)</summary>

### Последовательность: одно условное решение о поставке

Это компактное представление 18 переходов, а не журнал вызовов Palantir. T06–T09 — пояснительные этапы: реальные движок онтологии, LLM и поставщик не задействованы. При видимом ответе выполняется T16; при восстановлении вместо него записывается RECONCILE_CONFIRMED. Все согласования, данные, запросы и подтверждения условны и локальны.

```mermaid
sequenceDiagram
    participant R as Читатель
    participant A as Демо
    participant V as Контроль
    participant M as Макет журнала
    R->>A: T01 риск дефицита?
    A->>A: T02–T05 доступ, чтение, версии, проверка
    alt Доступ запрещён или входы неверны
        A-->>R: Остановка до условного эффекта
    else Допустимый набор данных
        A->>A: T06–T09 связи, вид, запрос, контекст
        A->>A: T10–T13 сравнить планы
        A->>V: Предложение и точный снимок
        alt Отказ или устаревшее согласие
            V-->>A: Остановка
            A-->>R: Нет отправки
        else T14 согласие и актуальные проверки
            V-->>A: Разрешено точное предложение
            A->>M: T15 фиксация намерения
            M->>M: Один условный эффект на совпавший ключ в запуске
            alt Ответ потерян
                M-->>A: Подтверждение не видно
                loop Не более 2 разрешённых сверок
                    A->>M: Только сверка, без повтора действия
                    M-->>A: Подтверждение или неизвестно
                end
            else Ответ виден
                M-->>A: Условное подтверждение
            end
            alt Видимое T16 или сверенное подтверждение
                A->>A: T17 сравнить результат
                alt Текущий доступ допускает локальный вывод
                    A-->>R: T18 сохранён только локальный вывод
                else Отозван доступ или недопустима метка
                    A-->>R: Нет записи вывода
                end
            else Исход не подтверждён
                A-->>R: UNKNOWN_RECEIPT
            end
        end
    end
```

### Автомат состояний: разрешение и неизвестный ответ

Выбранные переходы локальной таблицы состояний. Они показывают, почему отсутствие ответа не следует считать неудачным исполнением. Сверка статуса не равна повторному исполнению. После фиксации намерения остановка может не включать ни одной сверки; запрещённая или исчерпанная сверка оставляет UNKNOWN_RECEIPT. Для читаемости другие ветви полной спецификации из 30 состояний здесь опущены.

```mermaid
stateDiagram-v2
    state "Предложение" as PROPOSAL_READY
    state "Согласовано" as APPROVED
    state "Данные устарели" as STALE_DATA
    state "Условное намерение" as MOCK_INTENT_COMMITTED
    state "Условное подтверждение" as MOCK_RECEIPT_CONFIRMED
    state "Ответ потерян" as RECEIPT_UNKNOWN
    state "Сверка статуса" as RECONCILING
    state "Оценено" as EVALUATED
    state "Отказ" as DENIED
    state "Подтверждение неизвестно" as UNKNOWN_RECEIPT
    state "Завершено" as COMPLETED
    PROPOSAL_READY --> APPROVED: T14 · Согласовано
    PROPOSAL_READY --> DENIED: Отказ
    APPROVED --> STALE_DATA: Устаревшее согласие
    APPROVED --> MOCK_INTENT_COMMITTED: T15 · Фиксация намерения
    MOCK_INTENT_COMMITTED --> MOCK_RECEIPT_CONFIRMED: T16 · Видимое подтверждение
    MOCK_INTENT_COMMITTED --> RECEIPT_UNKNOWN: Ответ потерян
    RECEIPT_UNKNOWN --> UNKNOWN_RECEIPT: Остановка
    RECEIPT_UNKNOWN --> RECONCILING: Только сверка
    RECONCILING --> RECONCILING: Ограниченная сверка
    RECONCILING --> MOCK_RECEIPT_CONFIRMED: Найдено подтверждение
    RECONCILING --> UNKNOWN_RECEIPT: Сверка запрещена
    RECONCILING --> UNKNOWN_RECEIPT: Исчерпан лимит
    MOCK_RECEIPT_CONFIRMED --> EVALUATED: T17 · Сравнение с прогнозом
    EVALUATED --> DENIED: Доступ отозван
    EVALUATED --> COMPLETED: T18 · Локальный вывод
```

Основание: [полная 18-шаговая трасса](docs/reader-paths/scenario_trace.json) · [Таблица состояний и точные условия](docs/agent-lifecycle/agent_states.json) · [Исполняемое подмножество и ограничения](docs/agent-lifecycle/executable_subset.json) · [Локальные сценарии приёмки](docs/agent-lifecycle/scenario_tests/acceptance_result.json). Нет гарантий внешнего однократного исполнения или долговечности.

</details>

<a id="b03"></a>
<a id="какую-систему-мы-изучаем"></a>
<a id="что-известно-из-документации-palantir"></a>
<a id="как-читать-карту"></a>

## Как связаны Foundry, AIP и Apollo

**Foundry** связывает записи с понятиями предметной области. Строка в таблице и уведомление о задержке могут описывать один заказ. Онтология задаёт объект, его свойства, связи и доступные действия. **AIP** позволяет подключить к ассистенту инструменты для работы с объектами. **Apollo** управляет поставкой программного обеспечения в разные среды.

Рассмотрим два изменения. Перенос поставки с 48-го на 96-й час меняет план работы мастерской. Развёртывание новой версии приложения меняет программу, в которой этот план ведут. У каждого изменения свои ответственные, порядок согласования и критерий успеха.

Проследите путь от подключения данных до действия. Пунктир обозначает гипотезу. По номеру связи можно найти соответствующую запись в матрице интерфейсов.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/public-flow-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/public-flow-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/public-flow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/public-flow.svg">
  <img src="docs/editorial/guide/ru/public-flow.svg" width="100%" alt="Возможный путь от записей через запросы к объектам до действий. Поставка ПО показана отдельно.">
</picture>

[Каталог функций](reconstruction/system/component_catalog.md) · [Матрица связей](reconstruction/system/interface_matrix.md) · [Границы реконструкции](reconstruction/system/reference_design_boundary.md)

### Откуда ассистент берёт контекст?

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/interfaces-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/interfaces-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/interfaces-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/interfaces.svg">
  <img src="docs/editorial/guide/ru/interfaces.svg" width="100%" alt="Передача данных от запроса ассистенту предполагается. Настройка инструмента описана.">
</picture>

**I08 — гипотеза.** Результат запроса к объектам мог бы попасть в контекст ассистента. **I10 — описание.** Ассистент может вызвать настроенный инструмент. Обе связи ссылаются на O-003 (сверено) и O-063 (ожидает проверки). Проверенное наблюдение описывает настройку инструментов и оставляет путь данных открытым.

| Статус связи | Всего | Сверено хотя бы одно наблюдение | Все ожидают проверки |
|---|---:|---:|---:|
| Описание | 18 | 6 | 12 |
| Гипотеза | 12 | 7 | 5 |
| Иллюстрация | 5 | 2 | 3 |
| Неизвестно | 1 | 1 | 0 |

Проверенное наблюдение иногда даёт только контекст. Так, для **I22** документация Apollo оставляет открытым вопрос, есть ли прямой интерфейс между процессом выпуска ПО и системой Hub–Spoke.

**[Проследить все 36 связей до источников](docs/atlas-v2/relations.ru.md)** · [O-003](docs/EVIDENCE_MAP.md#o-003) · [O-063](docs/EVIDENCE_MAP.md#o-063) · [Apollo](docs/EVIDENCE_MAP.md#o-004)

### 28 функций в шести группах

Выберите вопрос. Каждая ссылка ведёт к карточке с входными данными, результатом, возможным сбоем и условиями пересмотра вывода. Карточка обозначает логическую функцию. Несколько функций могут иметь общую реализацию.

| Группа | Вопрос | Открыть карточку функции |
| --- | --- | --- |
| Данные и расчёты | Как записи попадают в систему? | [Подключения](reconstruction/system/component_catalog.md#v01--data-connectivity) · [Наборы данных](reconstruction/system/component_catalog.md#v02--dataset-abstraction) · [Конвейеры](reconstruction/system/component_catalog.md#v03--pipeline-computation) · [Потоки](reconstruction/system/component_catalog.md#v08--stream-data-contract) · [Вычислительные ресурсы](reconstruction/system/component_catalog.md#v09--compute-resource-allocation) · [Транспортные API](reconstruction/system/component_catalog.md#v24--public-transport-librariesinterfaces) |
| Онтология | Как связать две даты с одним заказом? | [Схема и метаданные](reconstruction/system/component_catalog.md#v04--ontology-language-and-metadata) · [Координация индекса](reconstruction/system/component_catalog.md#v05--object-data-indexing-orchestration) · [Запросы объектов](reconstruction/system/component_catalog.md#v06--object-query-interface) · [Действия объектов](reconstruction/system/component_catalog.md#v07--ontology-actions-interface) · [Генерация сервера](reconstruction/system/component_catalog.md#v22--object-backend-generation) · [Идентичность объектов](reconstruction/system/component_catalog.md#v25--object-identity-and-reference-mapping) |
| ИИ и процессы | Какие инструменты доступны ассистенту? | [Ассистент AIP](reconstruction/system/component_catalog.md#v10--aip-configured-assistant) · [Поиск и контекст](reconstruction/system/component_catalog.md#v11--retrieval-and-session-context) · [Инструменты и функции](reconstruction/system/component_catalog.md#v12--configured-tools-and-functions) · [Эффекты автоматизации](reconstruction/system/component_catalog.md#v13--automation-effects) · [Оценка и сценарии](reconstruction/system/component_catalog.md#v23--evaluation-and-scenario-surfaces) · [Разработка моделей](reconstruction/system/component_catalog.md#v26--model-development) |
| Управление и контроль | Кто может прочитать запись и проверить её происхождение? | [Федерация идентичности](reconstruction/system/component_catalog.md#v14--identity-federation) · [Авторизация](reconstruction/system/component_catalog.md#v15--project-authorization) · [Происхождение и телеметрия](reconstruction/system/component_catalog.md#v16--lineage-and-observability) · [Хранение и восстановление](reconstruction/system/component_catalog.md#v17--retention-and-recovery) · [Каталог ресурсов](reconstruction/system/component_catalog.md#v28--resource-catalog-and-project-boundary) |
| Поставка ПО | Как новая версия ПО попадает в среду? | [Процесс выпуска](reconstruction/system/component_catalog.md#v18--resource-release-workflow) · [Apollo Hub–Spoke](reconstruction/system/component_catalog.md#v19--apollo-hub-and-spoke-contracts) · [Инструменты разработчика](reconstruction/system/component_catalog.md#v27--developer-and-product-tooling) |
| Обмен и офлайн | Что можно передать между средами? | [Связь онтологий](reconstruction/system/component_catalog.md#v20--ontology-peering) · [Встроенные и офлайн](reconstruction/system/component_catalog.md#v21--embeddedoffline-interaction) |

### Инвентаризация, не схема развёртывания

Стрелки ниже означают **принадлежность к каталогу**, а не вызов сервиса или зависимость. Шесть групп — исследовательская классификация публичных функций. Четыре условных участника в реестре связей (A01–A04) не являются дополнительными функциями продукта.

```mermaid
flowchart LR
    Atlas["28 функций"]
    Atlas --> G01["G01 · 6<br/>Данные и вычисления"]
    Atlas --> G02["G02 · 6<br/>Онтология и объекты"]
    Atlas --> G03["G03 · 6<br/>ИИ и процессы"]
    Atlas --> G04["G04 · 5<br/>Права и управление"]
    Atlas --> G05["G05 · 3<br/>Поставка ПО"]
    Atlas --> G06["G06 · 2<br/>Обмен и офлайн"]
```

| Группа | Область продукта | ID каталога |
| --- | --- | --- |
| G01 · Данные и вычисления | Foundry | V01, V02, V03, V08, V09, V24 |
| G02 · Онтология и объекты | Foundry | V04, V05, V06, V07, V22, V25 |
| G03 · ИИ и процессы | AIP/Foundry | V10, V11, V12, V13, V23, V26 |
| G04 · Права и управление | Сквозная область | V14, V15, V16, V17, V28 |
| G05 · Поставка ПО | Foundry/Apollo | V18, V19, V27 |
| G06 · Обмен и офлайн | Foundry | V20, V21 |

Тип связи показывает область и характер свидетельств, а не числовую меру уверенности, независимо от статуса проверки документов. В частности, даже сверенное контекстное наблюдение не устанавливает неизвестный интерфейс или скрытый механизм.

| Тип | Всего | Есть сверенное наблюдение | Все ожидают проверки |
| --- | ---: | ---: | ---: |
| **D** · Описание | 18 | 6 | 12 |
| **H** · Гипотеза | 12 | 7 | 5 |
| **I** · Иллюстрация | 5 | 2 | 3 |
| **U** · Неизвестно | 1 | 1 | 0 |

<details>
<summary>Полная схема Mermaid · 28 функций, 4 участника, 36 связей</summary>

Короткие имена узлов расшифровывает [каталог компонентов](reconstruction/system/component_catalog.md); A01–A04 — условные участники вне шести групп функций продукта. Сплошные стрелки — D; пунктирные имеют метки H, I или U, как в реестре ниже. Направление логическое, не наблюдаемый физический вызов. I24/I25 — разные области одной связи. На узких экранах пользуйтесь точным текстовым реестром ниже.

```mermaid
flowchart TB
    subgraph G01["G01 · Данные и вычисления"]
        V01["V01<br/>Подключения"]
        V02["V02<br/>Наборы данных"]
        V03["V03<br/>Конвейеры"]
        V08["V08<br/>Потоки"]
        V09["V09<br/>Вычисления"]
        V24["V24<br/>Транспортные API"]
    end
    subgraph G02["G02 · Онтология и объекты"]
        V04["V04<br/>Метаданные"]
        V05["V05<br/>Индексация"]
        V06["V06<br/>Запросы"]
        V07["V07<br/>Действия"]
        V22["V22<br/>Версия бэкенда"]
        V25["V25<br/>ID объектов"]
    end
    subgraph G03["G03 · ИИ и процессы"]
        V10["V10<br/>Ассистент"]
        V11["V11<br/>Контекст"]
        V12["V12<br/>Инструменты"]
        V13["V13<br/>Автоматизация"]
        V23["V23<br/>Оценка"]
        V26["V26<br/>Ресурсы моделей"]
    end
    subgraph G04["G04 · Права и управление"]
        V14["V14<br/>Федерация ID"]
        V15["V15<br/>Авторизация"]
        V16["V16<br/>Происхождение"]
        V17["V17<br/>Хранение"]
        V28["V28<br/>Каталог ресурсов"]
    end
    subgraph G05["G05 · Поставка ПО"]
        V18["V18<br/>Выпуск"]
        V19["V19<br/>Apollo"]
        V27["V27<br/>Инструменты разработки"]
    end
    subgraph G06["G06 · Обмен и офлайн"]
        V20["V20<br/>Связь онтологий"]
        V21["V21<br/>Офлайн"]
    end
    A01(["A01<br/>Оператор запасов"])
    A02(["A02<br/>Разработчик"])
    A03(["A03<br/>Среда"])
    A04(["A04<br/>Участник обмена"])
    A01 -.->|I01 I| V01
    V01 -.->|I02 H| V02
    V02 -->|I03 D| V03
    V03 -.->|I04 H| V05
    V04 -.->|I05 H| V05
    V05 -->|I06 D| V22
    V22 -->|I07 D| V06
    V06 -.->|I08 H| V10
    V10 -.->|I09 H| V11
    V10 -->|I10 D| V12
    V12 -->|I11 D| V07
    V07 -->|I12 D| V05
    V08 -->|I13 D| V05
    V09 -->|I14 D| V03
    V14 -->|I15 D| V15
    V15 -.->|I16 H| V06
    V15 -.->|I17 H| V07
    V13 -->|I18 D| V07
    V03 -->|I19 D| V16
    V02 -->|I20 D| V17
    A02 -.->|I21 I| V18
    V18 -.->|I22 U| V19
    V19 -.->|I23 I| A03
    V20 -->|I24 D| A04
    V20 -->|I25 D| A04
    A04 -->|I26 D| V20
    V21 -.->|I27 H| V04
    V24 -->|I28 D| V06
    V23 -.->|I29 H| V10
    V06 -.->|I30 I| A01
    A01 -.->|I31 I| V07
    V20 -.->|I32 H| V13
    V25 -.->|I33 H| V04
    V26 -.->|I34 H| V10
    V27 -->|I35 D| V18
    V28 -->|I36 D| V15
```

</details>

<details>
<summary>Все 36 логических связей: направление и статус свидетельств</summary>

D/H/I/U соответствуют типам выше. Числа проверки относятся только к наблюдениям в ссылках данной связи (сверено/всего), а не к независимым источникам или гарантиям реализации. A01–A04 — вымышленные или условные внешние участники; I24 и I25 намеренно имеют совпадающее направление, но разные области применимости.

| ID | Логическое направление | Тип | Сверено/всего |
| --- | --- | --- | ---: |
| I01 | A01 → V01 | I | 0/1 |
| I02 | V01 → V02 | H | 0/2 |
| I03 | V02 → V03 | D | 0/2 |
| I04 | V03 → V05 | H | 1/2 |
| I05 | V04 → V05 | H | 1/3 |
| I06 | V05 → V22 | D | 1/3 |
| I07 | V22 → V06 | D | 0/2 |
| I08 | V06 → V10 | H | 1/2 |
| I09 | V10 → V11 | H | 0/2 |
| I10 | V10 → V12 | D | 1/2 |
| I11 | V12 → V07 | D | 0/2 |
| I12 | V07 → V05 | D | 0/2 |
| I13 | V08 → V05 | D | 1/2 |
| I14 | V09 → V03 | D | 0/2 |
| I15 | V14 → V15 | D | 0/3 |
| I16 | V15 → V06 | H | 1/2 |
| I17 | V15 → V07 | H | 1/2 |
| I18 | V13 → V07 | D | 0/3 |
| I19 | V03 → V16 | D | 0/3 |
| I20 | V02 → V17 | D | 0/2 |
| I21 | A02 → V18 | I | 0/1 |
| I22 | V18 → V19 | U | 1/2 |
| I23 | V19 → A03 | I | 1/1 |
| I24 | V20 → A04 | D | 1/2 |
| I25 | V20 → A04 | D | 1/2 |
| I26 | A04 → V20 | D | 1/1 |
| I27 | V21 → V04 | H | 0/1 |
| I28 | V24 → V06 | D | 0/1 |
| I29 | V23 → V10 | H | 0/2 |
| I30 | V06 → A01 | I | 0/1 |
| I31 | A01 → V07 | I | 1/2 |
| I32 | V20 → V13 | H | 1/2 |
| I33 | V25 → V04 | H | 1/2 |
| I34 | V26 → V10 | H | 0/2 |
| I35 | V27 → V18 | D | 0/2 |
| I36 | V28 → V15 | D | 0/2 |

Подробный [атлас связей](docs/atlas-v2/relations.ru.md) содержит области применимости, наблюдения и ссылки на источники.

</details>

Основание: [реестр 28 функций](reconstruction/system/system_map.json) · [Каталог компонентов](reconstruction/system/component_catalog.md) · [Данные интерфейсов](reconstruction/system/interface_matrix.json) · [Граница реконструкции](reconstruction/system/reference_design_boundary.md).

<a id="b05"></a>

## Архитектура

**Что делать агенту, если инструмент выполнил команду, а ответ потерялся?** В нашей архитектуре разрешение на действие и подтверждение результата фиксируются отдельно. Перед повторной попыткой агент запрашивает статус первой операции. Если исход неизвестен, агент останавливается и не записывает успех в память.

Десять этапов на схеме распределены между пятью блоками. Интерфейс принимает задачу, блок знаний находит нужную версию записи, планировщик сравнивает варианты, а блок исполнения проверяет подтверждение. Контроль прав и ведение журнала охватывают весь процесс. Полная архитектура и рекомендательный сервис V0 описаны в спецификациях. Запустить можно локальный симулятор и 17 конечных моделей.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/decision-map-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/decision-map-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/decision-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/decision-map.svg">
  <img src="docs/editorial/guide/ru/decision-map.svg" width="100%" alt="Десять этапов от вопроса до памяти. Без подтверждения процесс останавливается.">
</picture>

**[Пройти десять этапов и выбрать исход](docs/atlas-v2/walk.ru.md)** · [Описание архитектуры](ARCHITECTURE.md) · [Контракты](specs/README.md) · [Проект V0](architecture/implementation/v0-profile.md)

Десять этапов объясняют устройство системы. Восемнадцать переходов выше показывают журнал симулятора. Например, за согласованием и исполнением стоят проверка предложения, запись намерения и вызов условного инструмента.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/reference-design-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/reference-design-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/reference-design-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/reference-design.svg">
  <img src="docs/editorial/guide/ru/reference-design.svg" width="100%" alt="Пять блоков, общие проверки и обратная связь после сверки результата.">
</picture>

<details>
<summary>Раскрыть проектный контур решения (Mermaid)</summary>

### Проект PALPATINE: контур решений и свидетельств

**OWN_DESIGN — нормативный проект, не промышленная реализация.** Блоки описывают ответственность, а не процессы или физические сервисы. Пунктир здесь — необязательные пути рассуждения, сверки или будущего чтения; они не дают полномочий. Модель предлагает, но только назначенный владелец может зафиксировать значимое изменение. Даже установленный исход проходит проверку допуска перед повторным использованием.

```mermaid
flowchart TB
    O["Наблюдать · свидетельства и версии"]
    C["Снимок контекста с правами"]
    L["Внешняя модель · только анализ"]
    P["Предложить · допустимые варианты"]
    G{"Права и бюджет"}
    S["Остановить или уточнить"]
    I["Владелец фиксирует намерение"]
    X["Разрешённое исполнение"]
    V{"Исход установлен?"}
    U["Сверить или сохранить неизвестность"]
    E["Независимая оценка"]
    A["Допустимое знание в пределах прав"]
    O --> C
    C --> P
    C -.-> L
    L -.-> P
    P --> G
    G -->|Отказ| S
    G -->|Разрешено| I
    I --> X
    X --> V
    V -->|Неизвестно| U
    U -.->|Подходящее наблюдение| V
    V -->|Установлен| E
    E -->|Допуск политикой| A
    A -.->|Будущее чтение с правами| C
```

Основание проекта: [Архитектура](ARCHITECTURE.md) · [Владение состоянием](architecture/core/canonical-state-ownership.md) · [Границы доверия](architecture/core/trust-boundaries.md) · [Реестр бюджета](architecture/control/resource-budget-ledger.md) · [Функции и действия](architecture/execution/functions-actions.md) · [Оценка и обратная связь](architecture/assurance/feedback-loops.md). См. [разделение нормативных областей](reconstruction/system/reference_design_boundary.md) и [границы локального исполнения](docs/agent-lifecycle/executable_subset.json).

</details>

<a id="b08"></a>
<a id="онтология-придание-смысла-данным"></a>

### Онтология

Первоначальный срок и уведомление о задержке относятся к одному заказу. Обе версии объясняют смену плана и позволяют избежать двойного учёта.

Проверить идентичность объекта можно простым подсчётом. Если сложить первоначальное обещание и уведомление о задержке, получится 1 920 листов. Если связать их с одним заказом, останется 960. Изменился срок. Старое обещание пригодится, когда потребуется объяснить задержку.

[Собственный проект онтологии](architecture/semantic/ontology-engine.md) · [Проверенное наблюдение об онтологии](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>
<a id="интеллект-от-контекста-к-вариантам"></a>

### Планирование

Планировщик сравнивает варианты по доступным ему данным. В демо оба графика заданы заранее, а прогноз строится на арифметическом расчёте.

Выбор зависит от цели. Если важно сократить дефицит, выгодно получить часть партии раньше. Если ввести отдельную плату за второй рейс или вероятность отказа поставщика, понадобятся новые данные и другой критерий выбора. В текущем примере этих условий нет.

[Собственный проект среды агента](architecture/intelligence/agent-runtime.md) · [Собственный проект планировщика](architecture/intelligence/active-intelligence-planner.md)

<a id="b13"></a>
<a id="безопасность-и-полномочия"></a>

### Полномочия

Условный диспетчер одобряет конкретный вариант для определённой версии данных. Устаревшее или отозванное разрешение блокирует отправку. Результат локальных тестов симулятора — 31 из 31.

Согласование привязано к версии данных, содержимому предложения, описанию инструмента и версии правил доступа. Если что-то изменилось, прежнее согласие может относиться уже к другому решению. Перед сохранением результата демо ещё раз проверяет доступ.

[Безопасность и границы политик](docs/visual-atlas/security.md) · [Собственные границы доверия](architecture/core/trust-boundaries.md)

<a id="b10"></a>
<a id="исполнение-от-предложения-до-подтверждения"></a>

### Исполнение

При потере подтверждения демо допускает до двух разрешённых запросов статуса. Если результат неизвестен, выполнение останавливается. Это локальное правило не гарантирует однократное исполнение во внешней системе.

Условный журнал связывает ключ запроса с содержимым команды. При совпадении обоих полей он возвращает уже созданное подтверждение. Попытка использовать тот же ключ для другого графика вызывает конфликт. Журнал существует в пределах одного процесса Python.

[Неизвестный ответ — не отказ](docs/visual-atlas/agent.md#a05) · [Локальные контракты условных инструментов](docs/agent-lifecycle/tool_contracts.json)

<a id="b11"></a>
<a id="обратная-связь-результаты-становятся-ограниченным-знанием"></a>

### Обратная связь

Симулятор сохраняет вывод, только если подтверждение проверено и доступно. Отзыв доступа блокирует запись. Постоянная база знаний не меняется.

К 96-му часу у варианта с ожиданием на складе даже больше картона. Если поощрять планировщик только за конечный запас, он получит награду за простой. Поэтому итоговый остаток стоит хранить вместе с накопленным дефицитом.

[Собственный проект обратных связей](architecture/assurance/feedback-loops.md) · [Граница допуска в память](docs/visual-atlas/memory.md#m03)

<a id="b07"></a>
<a id="память-и-контекст"></a>

### Память

Сессия хранит текущий вопрос, журнал фиксирует попытки. Отдельное правило определяет, какие проверенные результаты можно использовать в будущих решениях.

Представьте, что следующая смена спрашивает, согласился ли поставщик. Предложенный график показывает, чего мы хотели. Подтверждение показывает, что зафиксировал конкретный инструмент. Следующей смене также важно знать источник записи, время её действия и сохранилось ли право её читать.

[Какой механизм памяти неизвестен](docs/visual-atlas/memory.md#m01) · [Собственный проект процедурной памяти](architecture/data/execution-procedural-memory.md)

<a id="b12"></a>
<a id="инфраструктура-отдельный-цикл-поставки"></a>

### Поставка ПО

За развёртывание ПО и изменение заказа отвечают разные участники. У каждого своё подтверждение. Документация Apollo описывает планы и ограничения развёртывания. Внутренний алгоритм отката неизвестен.

Успешное развёртывание может подтвердить, какая версия приложения доступна. Для проверки изменения заказа нужна отдельная запись о самом заказе. Это ограничивает и выводы, которые можно сделать из документации Apollo.

[Доставка ПО и бизнес-действие](docs/visual-atlas/infrastructure.md#i01) · [Проверенное наблюдение об Apollo](docs/EVIDENCE_MAP.md#o-004)

<a id="technology-map"></a>

## Карта технологий и реализации

| Технология | Статус и назначение | Вход в код |
| --- | --- | --- |
| Python 3.12 | Реализовано: конечная логика, планирование, симулятор и проверки | [EWTAR](methodology/ewtar2/core.py) · [Симулятор](docs/agent-lifecycle/scenario_simulator/simulate.py) |
| Node.js 24.24.0 / JavaScript | Реализовано: повтор конечных моделей, локальная браузерная экспозиция | [Запуск моделей](research/unified-core-run-suite.mjs) · [Экспозиция](docs/exhibition/README.md) |
| JSON / JSON Schema / jsonschema | Реализовано: форматы входа, реестр данных и проверка схем | [Тесты схем](methodology/validator_tests/README.md) · [Источники](evidence/source-index.json) |
| SHA-256 / детерминированная сериализация | Реализовано: контроль целостности и воспроизводимые проекции, не подлинность источника | [Реестр файлов](repo_manifest.json) · [Проверка](scripts/release_manifest.py) |
| SVG / WebP, Markdown, Mermaid и LaTeX | Документация, схемы и математическая нотация | [Атлас](docs/visual-atlas/README.md) · [Путеводитель](docs/READING_GUIDE.md) |
| GitHub Actions | Автоматическая проверка опубликованной main | [Workflow](.github/workflows/validate.yml) |

**Запроектировано, но не развёрнуто:** модульный монолит с одним основным узлом, транзакционное хранилище класса PostgreSQL (конкретная СУБД и версия не выбраны), очередь и изолированный парсер. В репозитории не запущены промышленная БД, LLM, микросервисы, векторный кластер, система Palantir или реальное внешнее действие. [Профиль V0](architecture/implementation/v0-profile.md).

<details>
<summary>Посмотреть реальную границу условного инструмента (JSON)</summary>

Эти поля входят в локальную модель подтверждения. Полный контракт, идентификация входа, правила хеширования и ограничения — в указанном файле.

```json
{
  "scope": "ILLUSTRATIVE_SYNTHETIC_ONLY",
  "production_write": false,
  "canonical_observation": false,
  "registry_admission": false,
  "external_effect_status": "NOT_APPLICABLE"
}
```

[Executable subset](docs/agent-lifecycle/executable_subset.json) · [Spec catalog](specs/README.md)

</details>

## Как устроены восемь смежных проектов

Представьте, что срок поставки изменился. Разным частям этой задачи соответствуют разные проекты. Слева — README каждого проекта, справа — конкретный вопрос в PALPATINE. Сравнение основано на документации. Мы не измеряли производительность продуктов и не подключали их к симулятору.

| Репозиторий | Какой механизм разбираем | Вопрос в PALPATINE |
| --- | --- | --- |
| [Palantir OSDK](https://github.com/palantir/osdk-ts) | Доступ к объектам и действиям онтологии из TypeScript | [К какому заказу относится новый срок?](architecture/semantic/ontology-engine.md) |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Граф ресурсов, связей и контекста с правилами доступа | [Какую версию видел планировщик?](architecture/data/temporal-consistency.md) |
| [DataHub](https://github.com/datahub-project/datahub) | Метаданные и зависимые объекты для агентов | [Какие выводы зависят от изменённого факта?](research/unified-core-epistemic-model.mjs) |
| [OpenLineage](https://github.com/OpenLineage/OpenLineage) | События, связывающие задачи, запуски и наборы данных | [Может ли симуляция попасть в историю наблюдений?](research/unified-core-composition-model.mjs) |
| [Dagster](https://github.com/dagster-io/dagster) | Оркестрация ресурсов данных и конвейеров | [Есть ли в срезе все предпосылки?](research/unified-core-geometry-model.mjs) |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Состояние процесса и участие человека | [Что случится, если одобрение истечёт?](docs/agent-lifecycle/scenario_simulator/simulate.py) |
| [Temporal](https://github.com/temporalio/temporal) | Устойчивое выполнение и повтор после сбоя | [Это повтор запроса или новая команда?](research/unified-core-contract-model.mjs) |
| [Argo CD](https://github.com/argoproj/argo-cd) | Декларативная поставка ПО в Kubernetes | [Что известно именно о развёртывании ПО?](docs/EVIDENCE_MAP.md#o-004) |

**Точка восстановления и подтверждение отвечают на разные вопросы.** Можно точно знать, с какого шага продолжить процесс, и всё ещё не знать, изменился ли заказ. Следующий вопрос — есть ли подтверждение именно у исходной операции. В локальном примере можно увидеть обе стороны этого расхождения.

[Согласование, повторы и происхождение данных](docs/atlas-v2/comparison.md) · [Сравнение восьми README](docs/editorial/repository_comparison.md)

<a id="b18"></a>

## Эксперимент

**Может ли система сохранить вывод, когда его единственный источник исчез?** Утверждение A поддерживает B, а B поддерживает A. Уберём единственное внешнее основание для A. Если начать пересчёт с прошлого результата, оба утверждения могут поддерживать друг друга. При расчёте с нуля оба исчезнут.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/cycle-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/cycle-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/cycle-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/cycle.svg">
  <img src="docs/editorial/guide/ru/cycle.svg" width="100%" alt="После исчезновения источника прошлый результат может удержать два утверждения в цикле.">
</picture>

Мы перебрали 4096 ориентированных графов на четырёх вершинах без петель. В **17668 случаях из 131072** после удаления одного основания упрощённый перезапуск сохранил необоснованные выводы. Расчёт с нуля совпал с независимым обходом графа во всех 196608 проверках, включая 65536 исходных случаев.

Ещё два эксперимента показывают, когда система ошибается из-за выбора данных.

| Вопрос | Ослабленное правило | Что изменилось |
|---|---|---|
| Могут ли оба дежурных одновременно уйти? | Проверка только своей записи оставила смену пустой в **2 случаях из 6**. | Атомарная проверка обеих записей предотвратила оба нарушения. |
| Можно ли было использовать запись на выбранную дату? | Проверка только времени получения допустила данные преждевременно в **10 случаях из 40**. | Дополнительная проверка времени фиксации совпала с эталоном во всех 40 случаях. |

Каждая модель имеет собственные условия перебора. По этим числам нельзя оценить частоту сбоев в реальной системе.

Представьте, что поставщика считают надёжным, потому что в плане стоит доставка вовремя. Но срок в план внесли именно из-за отметки о надёжности. У двух записей нет независимого основания. Эксперимент с четырьмя вершинами позволяет разобрать такую зависимость.

```sh
node research/unified-core-epistemic-model.mjs
python3 scripts/recount_atlas.py
```

[Код модели](research/unified-core-epistemic-model.mjs) · [Независимый пересчёт](research/formal-audit/README.md) · [Все результаты](docs/RESEARCH_RESULTS.md) · [Протокол перепроверки](docs/atlas-v2/review.md)

## Все 17 экспериментов с кодом и результатами

Атлас показывает все семнадцать результатов с индивидуальными знаменателями. Это разные конечные пространства, а не общий бенчмарк и не частота отказов Palantir.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/atlas-results-compact-dark.svg">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/atlas-results-compact.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/guide/ru/atlas-results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/editorial/guide/ru/atlas-results.svg">
  <img src="docs/editorial/guide/ru/atlas-results.svg" width="100%" alt="Семнадцать результатов конечных моделей с отдельными знаменателями; точные значения в таблицах ниже.">
</picture>

Ссылка слева открывает код, число справа — сохранённый результат в JSON. Сначала прочитайте средний столбец. В разных строках подсчитываются расписания, ослабленные правила, пары или переходы. Общего знаменателя у этих долей нет.

### Основания и время

| Вопрос и код | Что подсчитали | Результат |
| --- | --- | --- |
| [Может ли вывод пережить свой единственный источник?](research/unified-core-epistemic-model.mjs) | Необоснованные выводы после отзыва | [17 668 / 131 072](research/formal-audit/runs/epistemic.stdout.json) |
| [Когда запись можно использовать?](research/unified-core-normalization-model.mjs) | Преждевременное включение по времени получения | [10 / 40](research/formal-audit/runs/normalization.stdout.json) |
| [Всегда ли доступные данные согласованы?](research/unified-core-geometry-model.mjs) | Несогласованные наивные срезы | [516 / 1 024](research/formal-audit/runs/geometry.stdout.json) |
| [Может ли сценарий попасть в историю как факт?](research/unified-core-composition-model.mjs) | Ослабленные системы с контрпримером | [3 / 3](research/formal-audit/runs/composition.stdout.json) |
| [Могут ли разные примеры иметь один источник?](research/unified-core-evolution-model.mjs) | Разбиения с общими источниками | [386 / 602](research/formal-audit/runs/evolution.stdout.json) |

### Планирование и ограничения

| Вопрос и код | Что подсчитали | Результат |
| --- | --- | --- |
| [Может ли второй вопрос сделать первый полезным?](research/unified-core-intelligence-model.mjs) | Случаи проигрыша жадной стратегии | [432 / 32 928](research/formal-audit/runs/intelligence.stdout.json) |
| [Как общие данные влияют на выбор задач?](research/unified-core-optimization-model.mjs) | Победы совместного выбора | [38 961 / 296 352](research/formal-audit/runs/optimization.stdout.json) |
| [Освобождает ли тайм-аут резерв?](research/unified-core-resource-model.mjs) | Ошибочные переходы при раннем снятии резерва | [200 / 332](research/formal-audit/runs/resource.stdout.json) |

### Исполнение и восстановление

| Вопрос и код | Что подсчитали | Результат |
| --- | --- | --- |
| [Могут ли два верных решения оставить смену пустой?](research/unified-core-readset-model.mjs) | Нарушения при локальной проверке | [2 / 6](research/formal-audit/runs/readset.stdout.json) |
| [Может ли повтор удвоить действие?](research/unified-core-bounded-model.mjs) | Ослабленные варианты с контрпримером | [3 / 3](research/formal-audit/runs/bounded.stdout.json) |
| [Означает ли один ключ один и тот же запрос?](research/unified-core-contract-model.mjs) | Расхождения без учёта области действия | [672 / 4 096](research/formal-audit/runs/contract.stdout.json) |
| [Когда нужно сообщить о неопределённости?](research/unified-core-liveness-model.mjs) | Нарушения без срока ответа | [1 600 / 3 125](research/formal-audit/runs/liveness.stdout.json) |
| [Может ли запись остаться без события?](research/unified-core-physical-model.mjs) | Разрывы при раздельной записи | [67 / 275](research/formal-audit/runs/physical.stdout.json) |

### Доступ и совместная работа правил

| Вопрос и код | Что подсчитали | Результат |
| --- | --- | --- |
| [Что произойдёт после отзыва родительского права?](research/unified-core-authority-model.mjs) | Нарушения при проверке только дочернего права | [154 / 32 768](research/formal-audit/runs/authority.stdout.json) |
| [Позволяют ли метаданные различить скрытые состояния?](research/unified-core-privacy-model.mjs) | Различимые пары при раскрытии метаданных | [3 706 / 14 043](research/formal-audit/runs/privacy.stdout.json) |
| [Может ли одна проверка заменить другую?](research/unified-core-independence-model.mjs) | Группы с изолированным нарушением | [7 / 7](research/formal-audit/runs/independence.stdout.json) |
| [Как связаны проверки при исполнении?](research/unified-core-joint-model.mjs) | Варианты с нарушением | [10 / 10](research/formal-audit/runs/joint.stdout.json) |

**[Открыть условия и разбор каждого эксперимента](docs/atlas-v2/gallery.ru.md)**

<a id="b02"></a>

## Границы исследования

В реестре 129 ссылок на источники и 112 наблюдений. Из них 5 сверены с опубликованными материалами, ещё 107 ожидают проверки. На материалы Palantir приходится 120 ссылок, поэтому число независимых источников значительно меньше.

Гипотезы относятся к периоду до 2026-08-23 включительно. Проверка документов от 2026-12-27 не позволяет задним числом установить, что тогда работало у поставщика.

[Протокол](methodology/PROTOCOL.md) · [Источники и даты](reconstruction/provenance/README.md)

<a id="b15"></a>

### Что установлено

Проверенные описания охватывают интеграцию данных в онтологии (O-001), координацию индексации (O-002), настройку агентов (O-003), планы поставки ПО (O-004) и связь онтологий (O-005).

[Проверенные источники](docs/EVIDENCE_MAP.md#public-observations) · [Указатель](evidence/source-index.json) · [Статусы наблюдений](evidence/observations.json)

<a id="b16"></a>

### Где заканчиваются свидетельства

**Все ли читатели одновременно увидят новую версию индекса?** Источник S-103 описывает координацию индексации (O-002). С описанием совместимы и одновременное переключение, и поэтапный переход. Различить их помогла бы гарантия того, какую версию увидит каждый читатель при переключении или сбое. Поэтому C-009 остаётся гипотезой.

[Наблюдение O-002](docs/EVIDENCE_MAP.md#o-002) · [Как проверить C-009](reconstruction/falsification/hypothesis_cards/C-009.md)

<a id="b17"></a>

### Что остаётся неизвестным

Из 24 утверждений в реестре 22 имеют статус гипотезы, ещё 2 помечены UNKNOWN. Отдельно собраны 12 открытых вопросов, включая восстановление после сбоя и внутреннюю память агента.

[Реестр утверждений](reconstruction/CLAIMS.json) · [Открытые вопросы](reconstruction/UNKNOWNS.md)

<a id="b14"></a>
<a id="ewtar-метод-реконструкции-с-учётом-свидетельств"></a>

### Как EWTAR оценивает свидетельства

**Evidence-Weighted Temporal Architectural Reconstruction** фиксирует источник описания, период его применимости, возможные объяснения и наблюдения, которые позволят их различить. Вес свидетельства задаётся качественно.

В пробном сравнении на материалах Marquez обычное чтение и EWTAR дали одинаковые ответы. Оба подхода верно ответили на 14 из 20 вопросов с известным ответом, в 6 случаях воздержались и нигде не ошиблись. Ещё для одного вопроса ответ установить не удалось. Сравнение проводили открыто на фиксированном наборе документов. Данных недостаточно для вывода о превосходстве или статистической эквивалентности.

**Экспериментальное ядро EWTAR 2.0:** исполняемая фильтрация допустимых миров, обоснованный логический вывод, чувствительность к отзыву корней свидетельств и минимаксный выбор проверок при ограниченном бюджете. Синтетические проверки показывают компромисс: уменьшение худшего числа альтернатив не обязательно увеличивает число однозначных ответов. Это испытание конечных моделей, а не доказательство превосходства в реальных исследованиях. В отдельном опыте на наблюдаемых контрактах открытых систем точных версий осторожный базовый метод и вручную закодированный логический вывод дали по 9 правильных ответов из 12, три отказа и ноль ошибок. Общий автор, без ослепления; измеримого выигрыша нет. В применении к публичному исследованию отдельно проверены 12 первичных страниц и зафиксированы 13 узких документальных наблюдений. Исторические статусы сохранены. Выявлены различия между записью решения, историей состояния, метриками, предварительной проверкой, компенсацией и временем видимости. Закрытая реализация не установлена.

[Метод](methodology/EWTAR_SPEC.md) · [Сравнение на Marquez](methodology/benchmark-control/benchmark_report.md) · [Ядро и эксперименты EWTAR 2.0](methodology/ewtar2/README.md) · [Применение EWTAR 2.0 к публичному исследованию](reconstruction/ewtar2-application/README.md)

### Пять уровней знания

Уровни определяют **вид знания**, а не баллы уверенности. Доступ к источнику, статус проверки, область применимости и происхождение учитываются отдельно; наблюдение о тексте не является фактом о развёрнутом коде.

| Вид | Что устанавливает |
|---|---|
| `FACT` · факт | Точное ограниченное утверждение, непосредственно подтверждённое допущенным первичным материалом. |
| `INDIRECT_TRACE` · косвенное свидетельство | Наблюдаемый след, связь которого с механизмом остаётся неопределённой. |
| `RECONSTRUCTION` · логическая реконструкция | Одно объяснение свидетельств при явных допущениях. |
| `HYPOTHESIS` · гипотеза | Проверяемый кандидат, сам по себе не свидетельство. |
| `UNKNOWN` · неизвестное | Нет различающего наблюдения; это не подтверждает отсутствие механизма. |

Авторский проект (`OWN_DESIGN`) и результаты конечных моделей (`MODEL_RESULT`) имеют отдельное происхождение. [Полная эпистемическая спецификация](methodology/EWTAR_SPEC.md).

### EWTAR 2.0 · математическое ядро

**1. Допускать только релевантные свидетельства.** Временной фильтр требует точного контекста, подтверждённой неизменяемой ревизии, публикации и публичной доступности к установленной границе, проверки в пределах горизонта знаний и применимости ко всему запрошенному интервалу или моменту. Отзыв действует с момента регистрации. Фильтр проверяет совместимость записей, а не истинность источника. [Двухвременной фильтр](methodology/ewtar2/temporal.py).

**2. Фильтровать допустимые миры.** Пусть $W$ — заданный конечный каталог, $q$ — проверка, $P(q,w)$ — допустимые исходы в мире $w$, а $E$ — активные допущенные непротиворечивые наблюдения в точном контексте. Тогда

```math
W(E)=\{w\in W:\;\forall(q,y)\in E,\ y\in P(q,w)\}.
```

По умолчанию сохраняется неограниченный вариант OTHER. Отсутствующий прогноз допускает все заданные исходы; отказ или недоступность источника не являются отрицательным фактом. Противоречащие сообщения изолируют запрос, итоговая оценка остаётся UNKNOWN.

Для целевого булева свойства $f$ ядро выдаёт определённый условный ответ только при непротиворечивом, непустом закрытом каталоге оставшихся миров, единогласно задающих явное значение:

```math
A_f(E)=\begin{cases}
v,&W(E)\ne\varnothing,\;\forall w\in W(E):f(w)=v,\\
\mathrm{UNKNOWN},&\text{otherwise.}
\end{cases}
```

Здесь первая ветвь дополнительно требует отсутствия конфликта и оставшегося OTHER; даже единогласие не доказывает соответствие каталога реальности. [Конечное ядро](methodology/ewtar2/core.py).

**3. Пересчитывать обоснованный знаковый вывод.** Пусть $G$ — активные допущенные знаковые основания, $R$ — конъюнктивные правила Хорна, а $X$ — множество знаковых литералов. Отдельный решатель построит наименьшее замыкание:

```math
\begin{aligned}
F(X)&=G\cup X\cup\{h:\ (B\to h)\in R,\ B\subseteq X\},\\
X^*&=\operatorname{lfp}_{\varnothing}F.
\end{aligned}
```

Для литерала сохраняются лишь минимальные по включению множества объявленных корней поддержки. Разные метки не доказывают независимость. Положительные и отрицательные выводы раздельны: BOTH означает конфликт оснований, а не право выводить всё подряд. Цикл без активного основания ничего не выводит. При отзыве основания выполняется пересчёт с нуля, а не повторное использование старых выводов. При превышении лимитов редакция 2.6 не возвращает частичное замыкание. [Знаковый решатель Хорна](methodology/ewtar2/grounded.py).

**4. Измерять чувствительность к отзыву.** Для первоначально определённого ответа $a=A_f(E)$ и активных меток корней $L$ отзываем все записи журнала выбранного подмножества корней и переоцениваем:

```math
k=\min_{U\subseteq L}\{|U|:\ A_f(E\setminus U)\ne a\}.
```

$E\setminus U$ означает отзыв корней, а не вычитание отдельных ID наблюдений. UNKNOWN считается изменением; конечный размер разреза не выдаётся, если разреза нет, исходный ответ неопределён или вычисление ограничено. $k$ — мера чувствительности, не вероятность. [Чувствительность к корням](methodology/ewtar2/root_sensitivity.py).

**5. Выбрать следующую проверку при ограниченном бюджете.** Для оставшихся миров $S$, неиспользованных запросов $Q$, бюджета $b$, стоимости $c_q$ и остатка $D(S)$ (число миров либо пар с разными целевыми метками в отдельном планировщике) зададим $S_{q,y}=\{w\in S:y\in P(q,w)\}$. Первый проход оптимизации:

```math
\begin{aligned}
Q_b &= \{q\in Q:\ c_q\le b\},\\
M_q &= \max_{y:S_{q,y}\ne\varnothing}V(S_{q,y},Q\setminus\{q\},b-c_q),\\
V(S,Q,b)&=\min\bigl(D(S),\min_{q\in Q_b} M_q\bigr).
\end{aligned}
```

STOP оставляет $D(S)$ (если нет доступных по бюджету запросов, остаётся только STOP); каждый выбранный запрос используется не более одного раза. Второй проход минимизирует максимальную суммарную стоимость при **одной глобальной оптимальной границе остатка** на всех ветвях. При достижении лимита поиск выдаёт явно неоптимальный запасной вариант. Точный адаптер ядра использует число миров. [Планировщик](methodology/ewtar2/planner.py) · [Зафиксированные матрицы и результаты](methodology/ewtar2/benchmark_results.json).

```mermaid
flowchart TD
    A["Вопрос и альтернативы"] --> B["Ручная проверка источника"]
    B --> C{"Контекст и время допустимы?"}
    C -->|Нет| U["UNKNOWN или новая проверка"]
    C -->|Да| D["Активный журнал"]
    D --> E["Фильтр миров / знаковое замыкание"]
    E --> F{"Цель определена?"}
    F -->|Да| G["Условный вывод"]
    F -->|Нет| H["Следующая проверка или стоп"]
    H -->|Есть бюджет| B
    H -->|Стоп| U
    D -->|Отзыв| E
```

Это поясняющая композиция отдельных модулей и ручной проверки, а не автоматически связанная среда исполнения или сборщик источников.

### Свидетельство в действии · одна проверяемая цепочка

В отдельном слое проверки от 31 декабря 2026 года рассмотрены **12 публичных страниц / 13 утверждений о документах** (5 «да», 8 «нет»). Пример показывает узкий отрицательный ответ о тексте, не превращая его в отрицательное утверждение о развёрнутой системе:

| Шаг | Свидетельство / результат |
|---|---|
| Источник | P2-S03 · [Action reverts, Caveats](https://www.palantir.com/docs/foundry/action-types/action-reverts), получен HTTP 200 в день проверки; корень издателя ROOT-PALANTIR. |
| Вопрос | P2-O04 · Отменяет ли описанный возврат автоматически внешние последствия? |
| Результат о тексте | `FALSE` в области `CURRENT_PUBLIC_DOCUMENT_STATEMENT_ONLY`: возврат правок объекта сам по себе не компенсирует ранее произведённые внешние эффекты. |
| Чувствительность | Разрез корней = 1; дубликат того же корня не меняет ответ; отзыв возвращает UNKNOWN. |
| Скрытый механизм / историческое развёртывание | Оба UNKNOWN, без автоматического изменения статусов реестра. Отдельный процесс компенсации может существовать. |
| Следствие для проекта | Предложение для собственной архитектуры: разделить записи внешних эффектов и их компенсации. Не тест механизма поставщика. |

Ручные наблюдения имеют один корень издателя. В базовом реестре тому же корню принадлежат 120/129 указателей; новый слой не подтверждает независимо историческое положение на 23 августа 2026 года. Во всех 37 иллюстративных исторических прогонах единственный механизм не установлен, поскольку не допущено ни одного исторического различающего наблюдения. [Пакет](reconstruction/ewtar2-application/packet.json) · [Сохранённые результаты](reconstruction/ewtar2-application/results.json) · [База и ограничения](reconstruction/ewtar2-application/README.md).

### Насколько эффективнее метод?

| Контроль | Результат | Ограничение |
|---|---|---|
| Синтетическая идентификация 8 миров, бюджет 20 | Худший остаток 3 → 2; точных идентификаций 2/8 → 0/8; максимальная стоимость 18 → 20 | Фиксированная/жадная/статическая стратегии против точной: меньший худший остаток не гарантирует больше ответов. |
| Отдельная булева цель той же задачи | Верно решены 8/8 ветвей точной политики при заявленных читаемых исходах | Не идентификация скрытой архитектуры. |
| Контроль Marquez по документам и коду | Обе стратегии: 14/20 верных, 6 отказов, 0 ошибок | Поисковый, фиксированный пакет, без ослепления. |
| Контроль контрактов точных версий CPython Queue / SQLite / Git | Обе стратегии: 9/12 верных, 3 отказа, 0 ошибок | Общий автор, ручное кодирование, без ослепления; измеримого выигрыша нет. |

Контроли имеют разные смыслы и знаменатели; общей точности нет. [Конечное сравнение](methodology/ewtar2/benchmark_results.json) · [Интеграционный контроль CLI](methodology/ewtar2/integration_check.py) · [Marquez](methodology/benchmark-control/benchmark_report.md) · [Контроль контрактов OSS](methodology/ewtar2/oss_pilot.md). Независимая слепая калибровка и превосходство не установлены.

### Запустить метод на учебном пакете

Закрытый пример из двух миров кодирует одно синтетическое проверенное положительное утверждение. Он не утверждает ничего о Palantir. Запуск из корня репозитория:

```sh
python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json
python3 -B methodology/ewtar2/validate.py
python3 -B reconstruction/ewtar2-application/replay.py --check
```

Первая команда возвращает следующую выборку полей фактической JSON-оценки:

```json
{
  "answer": "TRUE",
  "conditional": true,
  "reason": "UNANIMOUS_CLOSED_MODEL"
}
```

[Минимальный входной пакет](methodology/ewtar2/demo_packet.json) · [Метод и детали ограничителей](methodology/ewtar2/README.md). Последняя команда офлайн проверяет сохранённый слой документов, а не живые источники.

## Как перепроверить исследование

1. **Проверьте гипотезу.** Откройте [C-009](reconstruction/falsification/hypothesis_cards/C-009.md), прочитайте [O-002](docs/EVIDENCE_MAP.md#o-002) и найдите, что гарантировано читателю при сбое. Какое наблюдение позволило бы различить две версии?
2. **Проверьте число.** Сопоставьте [модель графа](research/unified-core-epistemic-model.mjs) с [отдельной реализацией на Python](scripts/recount_atlas.py). Сравните и число нарушений, и количество рассмотренных случаев.
3. **Проверьте границы.** В [описании симулятора](docs/agent-lifecycle/executable_subset.json) перечислено, что работает локально. [Профиль V0](architecture/implementation/v0-profile.md) описывает проект следующей реализации. Промышленного сервиса и подключения к поставщику в репозитории нет.

Для запуска моделей достаточно Node.js. Для полной проверки нужна чистая копия проекта и новое имя журнала за её пределами. Проверено с Python 3.12.16, Node.js 24.24.0 и jsonschema 4.26.0.

```sh
node research/unified-core-run-suite.mjs
python3 -m venv ../palpatine-env
../palpatine-env/bin/python -m pip install -r methodology/validator_tests/requirements.txt
../palpatine-env/bin/python scripts/validate_all.py --log ../palpatine-check.json
```

[Настройка, включая Windows](docs/repo-engineering/README.md) · [Воспроизведение моделей](research/REPRODUCTION.md) · [Карта репозитория](docs/REPOSITORY_MAP.md)

[Сравнение подходов](docs/atlas-v2/comparison.md) · [Рукопись](docs/monograph/README.md) · [Научный атлас](docs/visual-atlas/README.md)

[Подробные схемы](docs/editorial/guide/README.md)

<details>
<summary>Дополнительные схемы и ранние примеры</summary>

Пример обслуживания · [Light](docs/plates/map-ru.svg) · [Dark](docs/plates/map-ru-dark.svg)

Граф отзыва · [Light](docs/plates/retraction-ru.svg) · [Dark](docs/plates/retraction-ru-dark.svg)

[Карта функций](docs/editorial/architecture/public-landscape-ru.svg)

[Указатель интерфейсов](docs/editorial/architecture/interface-index-ru.svg)

[Шаги симуляции](docs/editorial/figures/architecture-ru.svg)

[Источники и эксперименты](docs/editorial/figures/evidence-ru.svg)

</details>

<a id="b20"></a>

## Авторство и цитирование

PALPATINE — независимый проект без аффилиации с Palantir Technologies. Для цитирования укажите **alfareroelfarero, PALPATINE**, идентификатор изученного коммита и ссылку на конкретный материал. Открытая лицензия не назначена. У рукописи нет DOI и подтверждённого независимого рецензирования.

[Данные для цитирования](CITATION.cff) · [О версии](RELEASE.md) · [Путеводитель](docs/READING_GUIDE.md) · [Глоссарий](docs/GLOSSARY.md) · [Как внести правку](CONTRIBUTING.md) · [Безопасность](SECURITY.md)

**[Вернуться к началу](#как-агент-проверяет-результат)**
