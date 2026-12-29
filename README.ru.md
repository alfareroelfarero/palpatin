<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">
  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="PALPATINE. Скульптурный трон в окружении радиальных галерей.">
</picture>

<p align="center">
  <a href="README.md">English</a> · <a href="docs/atlas-v2/relations.ru.md">36 связей</a> · <a href="docs/atlas-v2/walk.ru.md">Пройти путь решения</a> · <a href="docs/atlas-v2/gallery.ru.md">17 моделей</a> · <a href="#эксперимент">Результаты</a> · <a href="#воспроизведение">Запуск</a> · <a href="#границы-исследования">Источники</a>
</p>

<a id="b01"></a>
<a id="palpatine--исследование-архитектуры"></a>
<a id="как-ии-агент-узнаёт-что-произошло-на-самом-деле"></a>

# Как связаны Foundry, AIP и Apollo

**PALPATINE** — независимое исследование архитектуры Palantir по открытой документации. Foundry связывает записи с объектами и действиями. AIP позволяет ассистенту вызывать настроенные инструменты. Apollo управляет поставкой ПО.

Мы нанесли на карту **28 функций и 36 связей** и построили 17 конечных моделей для проверки собственных решений. Один из экспериментов показал, как агент может сохранить в памяти вывод после исчезновения его единственного источника.

**Откуда ассистент берёт контекст?** Документация объясняет, как настроить инструменты. Каким путём конкретный результат запроса попадает к ассистенту, остаётся открытым вопросом.

<a href="docs/atlas-v2/relations.ru.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas-v2/interfaces-ru-dark.svg">
  <img src="docs/atlas-v2/interfaces-ru.svg" width="100%" alt="Передача данных ассистенту AIP — гипотеза. Вызов инструмента описан. Обе связи ссылаются на O-003 и O-063.">
</picture></a>

**[Проследить все 36 связей до источников](docs/atlas-v2/relations.ru.md)** · [Сравнение подходов](docs/atlas-v2/comparison.md) · [Рукопись](docs/monograph/README.md) · [Научный атлас](docs/visual-atlas/README.md)

<a id="b03"></a>
<a id="какую-систему-мы-изучаем"></a>
<a id="что-известно-из-документации-palantir"></a>

## Как читать карту

**I08 — гипотеза.** Результат запроса к объектам мог бы попасть в контекст ассистента. **I10 — описание.** Ассистент может вызвать настроенный инструмент. Обе связи ссылаются на O-003 (сверено) и O-063 (ожидает проверки). Проверенное наблюдение описывает настройку инструментов и оставляет путь данных открытым.

| Статус связи | Всего | Сверено хотя бы одно наблюдение | Все ожидают проверки |
|---|---:|---:|---:|
| Описание | 18 | 6 | 12 |
| Гипотеза | 12 | 7 | 5 |
| Иллюстрация | 5 | 2 | 3 |
| Неизвестно | 1 | 1 | 0 |

Проверенное наблюдение иногда даёт только контекст. Так, для **I22** документация Apollo оставляет открытым вопрос, есть ли прямой интерфейс между процессом выпуска ПО и системой Hub–Spoke.

[O-003](docs/EVIDENCE_MAP.md#o-003) · [O-063](docs/EVIDENCE_MAP.md#o-063) · [Apollo](docs/EVIDENCE_MAP.md#o-004)

<details>
<summary>От данных до действия. Второй ряд схемы читайте справа налево.</summary>

<a href="docs/editorial/architecture/public-flow-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-flow-ru-dark.svg">
  <img src="docs/editorial/architecture/public-flow-ru.svg" width="100%" alt="Возможный путь по публичным интерфейсам. Поставка через Apollo показана отдельно.">
</picture></a>

[Каталог функций](reconstruction/system/component_catalog.md) · [Матрица связей](reconstruction/system/interface_matrix.md) · [Границы реконструкции](reconstruction/system/reference_design_boundary.md)

</details>

<details>
<summary>Посмотреть все функции и связи</summary>

<a href="docs/editorial/architecture/public-landscape-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/public-landscape-ru-dark.svg">
  <img src="docs/editorial/architecture/public-landscape-ru.svg" width="100%" alt="Все 28 функций по группам.">
</picture></a>

<a href="docs/editorial/architecture/interface-index-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/interface-index-ru-dark.svg">
  <img src="docs/editorial/architecture/interface-index-ru.svg" width="100%" alt="Все 36 связей с идентификаторами, статусом и данными.">
</picture></a>

</details>

<a id="b05"></a>

## Архитектура

**Что делать агенту, если инструмент выполнил команду, а ответ потерялся?** В нашей архитектуре разрешение на действие и подтверждение результата фиксируются отдельно. Перед повторной попыткой агент запрашивает статус первой операции. Если исход неизвестен, агент останавливается и не записывает успех в память.

Десять этапов на схеме распределены между пятью блоками. Интерфейс принимает задачу, блок знаний находит нужную версию записи, планировщик сравнивает варианты, а блок исполнения проверяет подтверждение. Контроль прав и ведение журнала охватывают весь процесс. Полная архитектура и рекомендательный сервис V0 описаны в спецификациях. Запустить можно локальный симулятор и 17 конечных моделей.

<a href="docs/atlas-v2/walk.ru.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas-v2/decision-map-ru-dark.svg">
  <img src="docs/atlas-v2/decision-map-ru.svg" width="100%" alt="Запрос, данные, онтология, контекст, план, разрешение, исполнение, проверка, оценка и память. При неизвестном результате процесс останавливается.">
</picture></a>

[Пройти десять этапов и выбрать исход](docs/atlas-v2/walk.ru.md) · [Сравнение подходов](docs/atlas-v2/comparison.md) · [Рукопись](docs/monograph/README.md) · [Научный атлас](docs/visual-atlas/README.md)

<details>
<summary>Пять блоков и границы ответственности</summary>

<a href="docs/editorial/architecture/reference-design-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/architecture/reference-design-ru-dark.svg">
  <img src="docs/editorial/architecture/reference-design-ru.svg" width="100%" alt="Контроль охватывает интерфейс, знания, интеллект и исполнение. Для обратной связи требуется проверка результата.">
</picture></a>

</details>

[Описание архитектуры](ARCHITECTURE.md) · [Контракты](specs/README.md) · [Проект V0](architecture/implementation/v0-profile.md)

<details>
<summary>Семь аспектов архитектуры от памяти до полномочий</summary>

<a id="b07"></a>
<a id="память-и-контекст"></a>

### Память

Сессия хранит текущий вопрос, журнал фиксирует попытки. Отдельное правило определяет, какие проверенные результаты можно использовать в будущих решениях.

[Какой механизм памяти неизвестен](docs/visual-atlas/memory.md#m01) · [Собственный проект процедурной памяти](architecture/data/execution-procedural-memory.md)

<a id="b08"></a>
<a id="онтология-придание-смысла-данным"></a>

### Онтология

Первоначальный срок и уведомление о задержке относятся к одному заказу. Обе версии объясняют смену плана и позволяют избежать двойного учёта.

[Собственный проект онтологии](architecture/semantic/ontology-engine.md) · [Проверенное наблюдение об онтологии](docs/EVIDENCE_MAP.md#o-001)

<a id="b09"></a>
<a id="интеллект-от-контекста-к-вариантам"></a>

### Планирование

Планировщик сравнивает варианты по доступным ему данным. В демо оба графика заданы заранее, а прогноз строится на арифметическом расчёте.

[Собственный проект среды агента](architecture/intelligence/agent-runtime.md) · [Собственный проект планировщика](architecture/intelligence/active-intelligence-planner.md)

<a id="b10"></a>
<a id="исполнение-от-предложения-до-подтверждения"></a>

### Исполнение

При потере подтверждения демо допускает до двух разрешённых запросов статуса. Если результат неизвестен, выполнение останавливается. Это локальное правило не гарантирует однократное исполнение во внешней системе.

[Неизвестный ответ — не отказ](docs/visual-atlas/agent.md#a05) · [Локальные контракты условных инструментов](docs/agent-lifecycle/tool_contracts.json)

<a id="b11"></a>
<a id="обратная-связь-результаты-становятся-ограниченным-знанием"></a>

### Обратная связь

Симулятор сохраняет вывод, только если подтверждение проверено и доступно. Отзыв доступа блокирует запись. Постоянная база знаний не меняется.

[Собственный проект обратных связей](architecture/assurance/feedback-loops.md) · [Граница допуска в память](docs/visual-atlas/memory.md#m03)

<a id="b12"></a>
<a id="инфраструктура-отдельный-цикл-поставки"></a>

### Поставка ПО

За развёртывание ПО и изменение заказа отвечают разные участники. У каждого своё подтверждение. Документация Apollo описывает планы и ограничения развёртывания. Внутренний алгоритм отката неизвестен.

[Доставка ПО и бизнес-действие](docs/visual-atlas/infrastructure.md#i01) · [Проверенное наблюдение об Apollo](docs/EVIDENCE_MAP.md#o-004)

<a id="b13"></a>
<a id="безопасность-и-полномочия"></a>

### Полномочия

Условный диспетчер одобряет конкретный вариант для определённой версии данных. Устаревшее или отозванное разрешение блокирует отправку. Результат локальных тестов симулятора — 31 из 31.

[Безопасность и границы политик](docs/visual-atlas/security.md) · [Собственные границы доверия](architecture/core/trust-boundaries.md)

</details>

<a id="b18"></a>

## Эксперимент

**Может ли система сохранить вывод, когда его единственный источник исчез?** Утверждение A поддерживает B, а B поддерживает A. Уберём единственное внешнее основание для A. Если начать пересчёт с прошлого результата, оба утверждения могут поддерживать друг друга. При расчёте с нуля оба исчезнут.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/atlas-v2/cycle-ru-dark.svg">
  <img src="docs/atlas-v2/cycle-ru.svg" width="100%" alt="После удаления источника A утверждения A и B удерживают друг друга только при старте с прежнего результата.">
</picture>

Мы перебрали 4096 ориентированных графов на четырёх вершинах без петель. В **17668 случаях из 131072** после удаления одного основания упрощённый перезапуск сохранил необоснованные выводы. Расчёт с нуля совпал с независимым обходом графа во всех 196608 проверках, включая 65536 исходных случаев.

Ещё два эксперимента показывают, когда система ошибается из-за выбора данных.

| Вопрос | Ослабленное правило | Что изменилось |
|---|---|---|
| Могут ли оба дежурных одновременно уйти? | Проверка только своей записи оставила смену пустой в **2 случаях из 6**. | Атомарная проверка обеих записей предотвратила оба нарушения. |
| Можно ли было использовать запись на выбранную дату? | Проверка только времени получения допустила данные преждевременно в **10 случаях из 40**. | Дополнительная проверка времени фиксации совпала с эталоном во всех 40 случаях. |

Каждая модель имеет собственные условия перебора. По этим числам нельзя оценить частоту сбоев в реальной системе.

**[Все 17 экспериментов с кодом и результатами](docs/atlas-v2/gallery.ru.md)**

Воспроизведите пример с графом на Node.js или перепроверьте все три результата отдельной реализацией на Python.

```sh
node research/unified-core-epistemic-model.mjs
python3 scripts/recount_atlas.py
```

[Код модели](research/unified-core-epistemic-model.mjs) · [Независимый пересчёт](research/formal-audit/README.md) · [Все результаты](docs/RESEARCH_RESULTS.md) · [Протокол перепроверки](docs/atlas-v2/review.md)

<details>
<summary>Посмотреть граф и повторить все проверки</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/retraction-ru-dark.svg">
  <img src="docs/plates/retraction-ru.svg" width="100%" alt="Эксперимент с циклической поддержкой после удаления основания.">
</picture>

Проверено на Python 3.12.16 и Node.js 24.24.0. Для моделей достаточно Node.js. Полная проверка также требует jsonschema 4.26.0. Используйте виртуальное окружение и каждый раз выбирайте новое имя журнала вне репозитория.

```sh
node research/unified-core-run-suite.mjs
python3 -m pip install -r methodology/validator_tests/requirements.txt
python3 scripts/validate_all.py --log ../palpatine-check.json
```

[Проверка репозитория](docs/repo-engineering/README.md) · [Воспроизведение моделей](research/REPRODUCTION.md)

</details>

<a id="b19"></a>

## Воспроизведение

В демо мастерская выбирает график поставки картона. Достаточно Python 3.12 и стандартной библиотеки. После клонирования всё работает офлайн, без ключей API, базы данных и языковой модели.

```sh
git clone https://github.com/alfareroelfarero/palpatin.git
cd palpatin
python3 scripts/quickstart.py --lang ru
```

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

<details>
<summary>Сравнить запас по часам</summary>

<a href="docs/editorial/figures/decision-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/decision-ru-dark.svg">
  <img src="docs/editorial/figures/decision-ru.svg" width="100%" alt="На 72-м часу у WAIT пустой склад, а у SPLIT остаётся 480 листов.">
</picture></a>

[Условия задачи](docs/reader-paths/scenario.md) · [Данные и расчёты](docs/reader-paths/scenario_fixtures.json)

</details>

<a id="b06"></a>
<a id="полный-жизненный-цикл-агента"></a>

### Что делает симулятор при потере подтверждения

Симулятор предлагает разделить поставку. Реальному поставщику ничего не отправляется. Условный диспетчер может отклонить предложение до вызова инструмента. Если инструмент уже сработал, а подтверждение потерялось, симулятор запрашивает статус. При остановке до проверки результат остаётся неизвестным. **Потеря подтверждения не приводит к повторной отправке команды.**

<a href="docs/editorial/figures/receipts-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/receipts-ru-dark.svg">
  <img src="docs/editorial/figures/receipts-ru.svg" width="100%" alt="Отказ до вызова. При потере подтверждения один вызов и одна проверка статуса. При остановке после записи один вызов и неизвестный результат.">
</picture></a>

<details>
<summary>Повторить штатный запуск и три сбоя</summary>

```sh
python3 scripts/quickstart.py --json
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault deny_review
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault lost_receipt
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault abort_after_commit
```

Сравните `state`, `mock_tool_attempts` и `reconcile_probes`. В случае `lost_receipt` одна проверка возвращает подтверждение, итог — `COMPLETED`. В случае `abort_after_commit` инструмент уже выполнил действие, но вызывающая сторона видит `UNKNOWN_RECEIPT`, а список `local_knowledge` остаётся пустым.

</details>

<details>
<summary>Разобрать все 18 шагов штатного сценария</summary>

| Этап | Штатный ход симуляции |
|---|---|
| Данные | T01 Получить вопрос о поставке → T02 проверить доступ → T03 прочитать пять записей → T04 сохранить оба срока → T05 проверить объёмы и единицы измерения. |
| Контекст | T06 Связать объекты → T07 построить представление → T08 прочитать снимок → T09 собрать контекст. Эти четыре метки иллюстрируют проект. Движок онтологии и языковая модель не запускаются. |
| Предложение | T10 Рассчитать срок исчерпания запаса → T11 выбрать два графика → T12 сравнить → T13 предложить разделение при заданных условиях. |
| Согласование | T14 Привязать разрешение к снимку и предложению → T15 записать намерение в память. |
| Результат | T16 Проверить имитацию подтверждения → T17 сверить с прогнозом → T18 сохранить вывод только в рамках запуска. |

<a href="docs/editorial/figures/architecture-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/architecture-ru-dark.svg">
  <img src="docs/editorial/figures/architecture-ru.svg" width="100%" alt="Штатный путь симуляции от запроса до проверки результата.">
</picture></a>

[Симулятор](docs/agent-lifecycle/scenario_simulator/simulate.py) · [Ограничения](docs/agent-lifecycle/executable_subset.json) · [Все переходы](docs/agent-lifecycle/agent_lifecycle.md) · [Результаты тестов](docs/agent-lifecycle/scenario_tests/acceptance_result.json)

</details>

<a id="b02"></a>

## Границы исследования

В реестре 129 ссылок на источники и 112 наблюдений. Из них 5 сверены с опубликованными материалами, ещё 107 ожидают проверки. На материалы Palantir приходится 120 ссылок, поэтому число независимых источников значительно меньше.

Гипотезы относятся к периоду до 2026-08-23 включительно. Проверка документов от 2026-12-27 не позволяет задним числом установить, что тогда работало у поставщика.

[Протокол](methodology/PROTOCOL.md) · [Источники и даты](reconstruction/provenance/README.md)

<a id="b16"></a>

### Где заканчиваются свидетельства

**Все ли читатели одновременно увидят новую версию индекса?** Источник S-103 описывает координацию индексации (O-002). С описанием совместимы и одновременное переключение, и поэтапный переход. Различить их помогла бы гарантия того, какую версию увидит каждый читатель при переключении или сбое. Поэтому C-009 остаётся гипотезой.

[Наблюдение O-002](docs/EVIDENCE_MAP.md#o-002) · [Как проверить C-009](reconstruction/falsification/hypothesis_cards/C-009.md)

<a id="b14"></a>
<a id="ewtar-метод-реконструкции-с-учётом-свидетельств"></a>

### Как EWTAR оценивает свидетельства

**Evidence-Weighted Temporal Architectural Reconstruction** фиксирует источник описания, период его применимости, возможные объяснения и наблюдения, которые позволят их различить. Вес свидетельства задаётся качественно.

В пробном сравнении на материалах Marquez обычное чтение и EWTAR дали одинаковые ответы. Оба подхода верно ответили на 14 из 20 вопросов с известным ответом, в 6 случаях воздержались и нигде не ошиблись. Ещё для одного вопроса ответ установить не удалось. Сравнение проводили открыто на фиксированном наборе документов. Данных недостаточно для вывода о превосходстве или статистической эквивалентности.

[Метод](methodology/EWTAR_SPEC.md) · [Сравнение на Marquez](methodology/benchmark-control/benchmark_report.md)

<details>
<summary>Проверенные наблюдения и открытые вопросы</summary>

<a id="b15"></a>

### Что установлено

Проверенные описания охватывают интеграцию данных в онтологии (O-001), координацию индексации (O-002), настройку агентов (O-003), планы поставки ПО (O-004) и связь онтологий (O-005).

[Проверенные источники](docs/EVIDENCE_MAP.md#public-observations) · [Указатель](evidence/source-index.json) · [Статусы наблюдений](evidence/observations.json)

<a id="b17"></a>

### Что остаётся неизвестным

Из 24 утверждений в реестре 22 имеют статус гипотезы, ещё 2 помечены UNKNOWN. Отдельно собраны 12 открытых вопросов, включая восстановление после сбоя и внутреннюю память агента.

[Реестр утверждений](reconstruction/CLAIMS.json) · [Открытые вопросы](reconstruction/UNKNOWNS.md)

<a href="docs/editorial/figures/evidence-ru.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/evidence-ru-dark.svg">
  <img src="docs/editorial/figures/evidence-ru.svg" width="100%" alt="Публичные источники и собственные модели отвечают на разные вопросы.">
</picture></a>

</details>

<details>
<summary>Архивная схема обслуживания</summary>

[Светлая](docs/plates/map-ru.svg) · [Тёмная](docs/plates/map-ru-dark.svg)

</details>

<a id="b20"></a>

## Авторство и цитирование

PALPATINE — независимый проект без аффилиации с Palantir Technologies. Для цитирования укажите **alfareroelfarero, PALPATINE**, идентификатор изученного коммита и ссылку на конкретный материал. Открытая лицензия не назначена. У рукописи нет DOI и подтверждённого независимого рецензирования.

[Данные для цитирования](CITATION.cff) · [О версии](RELEASE.md) · [Путеводитель](docs/READING_GUIDE.md) · [Глоссарий](docs/GLOSSARY.md) · [Как внести правку](CONTRIBUTING.md) · [Безопасность](SECURITY.md)
