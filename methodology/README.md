# EWTAR — Evidence-Weighted Temporal Architectural Reconstruction

**03 / Methodology · Методология**

[Overview / EN](../README.md) · [Обзор / RU](../README.ru.md) · [Repository map / Карта](../docs/REPOSITORY_MAP.md) · [Русский](#русский)

**Research question:** when several explanations fit the same publicly observable software behavior, which explanations can we actually rule out, and which observation would reduce uncertainty next?

EWTAR is an author-proposed method for studying public, civilian software contracts and recording competing explanations. It is not a reconstruction oracle, a running vendor platform or a claim that the private implementation has been recovered. Its purpose is to make the reasoning behind an answer inspectable, including the decision to withhold an answer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/atlas/10-ewtar-dark.svg">
  <img src="../docs/atlas/10-ewtar.svg" width="100%" alt="EWTAR loop: collect public traces, check their scope, propose alternatives, test predictions and revise the record.">
</picture>

*Historical EWTAR 1.0 method diagram; the executable 2.0 candidate is a separate extension. / Историческая схема метода 1.0; исполняемая редакция 2.0 дополняет её отдельно.*

## Two editions, one research discipline

| Edition | What it does | Read or run |
| --- | --- | --- |
| **1.0 · research protocol** | Preserve evidence, classify knowledge, record alternatives and decide when a claim can change. | [Specification](EWTAR_SPEC.md) · [Protocol](PROTOCOL.md) · [Admission](source_admission.md) |
| **2.0 · executable candidate** | Given manually admitted observations and a finite catalogue, compute surviving alternatives, track support, assess withdrawals and plan further checks. | [Kernel and mathematics](ewtar2/README.md) · [Toy input](ewtar2/demo_packet.json) |
| **Applied study** | Replays 13 manually reviewed document statements from 12 public pages; preserves historical statuses. | [Public-document overlay](../reconstruction/ewtar2-application/README.md) |

The two editions share a distinction between the subject of a claim, evidence origin, review status and time. A document can establish what its publisher says; it does not by itself establish the actual implementation. Source-root labels are not votes or probabilities, and different labels are not proof of independence.

### Start with one question

Does a public description of index replacement establish that every reader switches to the new index at exactly the same instant? The existing [worked hypothesis](../docs/ATLAS.md#11--worked-hypothesis) shows why coordination is not sufficient to distinguish an atomic switch from alternative forms of rollout. An exact observable guarantee could distinguish them; without it, the mechanism remains unresolved.

The executable [toy packet](ewtar2/demo_packet.json) is deliberately simpler: the two declared worlds say that a synthetic document either contains a particular statement or does not. A reviewed “yes” removes the second world **within this declared closed catalogue**. A denied or unavailable read would not eliminate it. With an open unconstrained OTHER, hidden behavior remains UNKNOWN.

### What the kernel calculates

For a declared finite catalogue $W$, admitted active nonconflicting observations $E$, and allowed outcomes $P(q,w)$ for query $q$ in world $w$:

```math
W(E)=\{w\in W:\;\forall(q,y)\in E,\ y\in P(q,w)\}.
```

A determinate Boolean answer requires a nonempty consistent closed catalogue of survivors with unanimous explicit property values and no surviving OTHER. The [signed-rule engine](ewtar2/grounded.py) separately computes grounded consequences; [root sensitivity](ewtar2/root_sensitivity.py) measures dependence on declared root labels, not confidence. The [planner](ewtar2/planner.py) minimizes worst remaining ambiguity and then worst cost under the declared budget. Its bounds belong to the returned policy; fresh optimization after an observation does not inherit them.

Open the [mathematical specification](ewtar2/README.md#mathematical-specification) for precise definitions, scope and examples.

### Reproduce locally

From the repository root; the executable EWTAR controls use the Python standard library without network or new packages.

```sh
python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json
python3 -B methodology/ewtar2/validate.py
python3 -B reconstruction/ewtar2-application/replay.py --check
```

The first command reports a conditional toy answer. The second runs unit, finite benchmark and integration checks. The third replays the stored document overlay offline, not live sources. Current and historical test counts are distinguished in the [kernel report](ewtar2/README.md#results-and-limitations-of-the-first-pilot).

### What the controls do and do not establish

| Control | Observed outcome | Boundary |
| --- | --- | --- |
| [Marquez](benchmark-control/benchmark_report.md) | Both arms 14/20 correct, 6 abstentions, 0 wrong; one unresolved unit excluded. | Exploratory fixed packet, not blind. |
| [Exact-version OSS contract pilot](ewtar2/oss_pilot.md) | Both arms 9/12 correct, 3 abstentions, 0 wrong. | Shared author, manual encoding, not blind; no measured gain. |
| [Finite planning benchmark](ewtar2/benchmark_results.json) | Five synthetic cases, five arms, 112 terminal branches. | Declared finite models, not measured real-world search efficiency or independent calibration. |

Neither comparison establishes superiority or statistical equivalence. There is no combined accuracy score. [Next independent control requirements](ewtar2/README.md#epistemic-status-and-next-research) · [Prior work](ewtar2/PRIOR_ART.md).

## Русский

**Задача:** когда одним и тем же публичным данным соответствуют несколько объяснений, отделить то, что действительно установлено, от того, что ещё предстоит проверить.

- **EWTAR 1.0** определяет порядок сбора и проверки свидетельств, статусы и условия пересмотра гипотез.
- **EWTAR 2.0** добавляет исполняемые конечные модели: отбор совместимых вариантов, пересчёт после отзыва основания и выбор следующей проверки при заданном бюджете. Код не проверяет достоверность источников вместо исследователя.
- **Применение:** [публичный документальный слой](../reconstruction/ewtar2-application/README.md) содержит 13 проверенных формулировок из 12 страниц. Он не меняет исторический реестр.

**Пример:** из описания замены индекса не следует, что все читатели переключились в один момент. Для такого вывода нужен отдельный признак, отличающий атомарное переключение от поэтапного. Пока признак отсутствует, уникальный механизм не установлен. В [демо](ewtar2/demo_packet.json) один проверенный ответ «да» отбрасывает один из двух условных вариантов. Пример показывает логику, а не доказывает устройство платформы.

[Запустить три команды](#reproduce-locally) · [Формулы](ewtar2/README.md#mathematical-specification) · [Результаты экспериментов](../research/README.md)

**Проверки:** Marquez — обе стороны 14/20 верных, 6 воздержаний, 0 ошибок; второй контроль OSS — обе стороны 9/12, 3 воздержания, 0 ошибок. Это заданные небольшие выборки, не слепое независимое исследование. Превосходство метода не установлено.

## EWTAR 1.0 — формализованная редакция

Метод сохраняет оригинальное определение и тринадцать стадий. Формализованная [операциональная спецификация](EWTAR_SPEC.md) отделяет вид знания от состояния проверки и происхождения; [правила переходов](claim_transition_rules.json) задают пересмотр статуса с проверяемыми условиями, а [протокол допуска источников](source_admission.md) задаёт воспроизводимый поиск, предварительную регистрацию альтернатив, отрицательные результаты и условия остановки. [JSON Schema](epistemic_schema.json) и семантический валидатор делают проверки воспроизводимыми. Это собственный метод исследования, а не утверждение о внутренней архитектуре поставщика.

Исторический базовый реестр: 129 источников, 112 наблюдений (5 проверенных + 107 предложенных), 24 утверждения и 98 нормативных обязательств. Статусы сохраняются без изменений. Типизированная миграция создаёт отдельную проекцию, не переписывая реестр. Независимость корней, истинность предпосылок и смысловое следование требуют проверки исследователем; формат и код не доказывают их автоматически.

## Предмет и ограничения

Реконструируется множество допустимых архитектур, объясняющих наблюдаемые интерфейсы, ошибки, историю, документы и технические следы. Не утверждается тождество скрытому исходному коду. Допускаются только легально доступные публичные материалы, добровольно предоставленные документы и собственные локальные модели. Исключаются проникновение, обход контроля доступа, скрытое наблюдение людей, использование утечек и сбор персональных сведений, не относящихся к архитектуре.

## Эпистемический цикл

1. **Разложение неизвестного.** Составить карту функций, границ, состояний, версий, акторов, зависимостей и отказов. Поставить вопрос о механизме, а не о названии технологии.
2. **Сбор следов.** Документация, OSS и история Git, патенты, CVE и advisories, публичные troubleshooting/интерфейсы, доклады, вакансии, исторические документы, отчёты об аудите и закупках, интеграции и приобретения. Разные классы не означают независимость.
3. **Сохранение.** Не переписывать наблюдение интерпретацией; сохранить точный локатор, дату публикации/наблюдения, версию, происхождение, digest и способ доступа. URL без прочитанного документа — указатель.
4. **Триангуляция.** Построить граф свидетельств с первичными корнями; цитаты одной публикации, пересказ, семейство патентов и повторные копии не увеличивают число независимых корней.
5. **Анализ границ.** Восстановить видимые контракты: вход → авторизация → состояние/версия → результаты/ошибки → потребители → эффекты и восстановление. Исторический интерфейс не доказывает актуальную реализацию.
6. **Negative space.** Вывести минимальную необходимую функцию из наблюдаемого поведения, не отождествляя её с конкретным сервисом. Например, согласованное переключение индекса требует некоторой координации версий; это не доказывает существование конкретного журнала.
7. **Абдукция.** Предложить несколько механизмов, которые могли бы породить следы. Включить простую альтернативу, исторический механизм, вариант без предполагаемого компонента и вариант с недостаточными данными. Догадка — генератор проверяемых следствий, не свидетельство.
8. **Дедукция.** Для каждой гипотезы вывести наблюдаемые различия: формат состояний, последовательность публичных ACK, версии, условия отказа, ответы интерфейсов, существование документированного ограничения. Не подгонять предсказания после получения результата.
9. **Целевой поиск.** Ищем как подтверждение, так и опровержение гипотез. Только открытые источники. Отрицательный поиск документируется: запрос, покрытие, даты; отсутствие результата не эквивалентно отсутствию механизма.
10. **Фальсификация и ревизия.** Несовместимая независимая находка опровергает только ограниченную формулировку в её временном диапазоне. Совместимое наблюдение не доказывает уникальность объяснения. Обновить статусы, сохранить старые формулировки.
11. **Системный синтез.** Соединить установленные интерфейсы, необходимые функции и гипотезы в модели разных уровней. Проверить циклы, зависимости, правомерность границ доверия, согласованность версий, аварийное восстановление.
12. **Формализация.** Построить собственные абстракции; зафиксировать допущения, инварианты, конечную область, контрпримеры. Проверка модели может исключить гипотезу в рамках допущений, но не определяет, что именно реализует производитель.
13. **Консервация.** Выпускать датированный снимок с неподтверждёнными вопросами, источниками и воспроизводимыми проверками. Новый evidence cutoff порождает новую редакцию, не молчаливое обновление прошлого.

## Взвешивание

Оцениваются непрямые признаки: близость к механизму, первичность, независимость, точность локатора, временная совместимость, наблюдаемость, проверяемость, альтернативные объяснения и потенциальная заинтересованность источника. Вес не является вероятностью истины. Не суммировать маркетинг, вакансии и патенты как независимые голоса за наличие production-компонента.

Формально: пусть E — наблюдения, H — множество гипотез, K — ограничения контекста и времени. Сначала исключаются H, несовместимые с проверенными E при заданных K; оставшиеся ранжируются по объяснительной силе, специфичности предсказаний, числу дополнительных допущений и независимым корням. Неизвестные переменные сохраняются. Результат — множество допустимых объяснений, а не единственная искусственно определённая схема.

## Главное правило

**Сначала факты, потом догадки. Затем догадки должны вернуть исследователя к новым фактам.** Это итеративный научно-инженерный метод, а не способ превращать правдоподобный рассказ в доказательство.


## EWTAR 2.0 — executable research candidate

[Исполняемое ядро и эксперименты / Executable candidate](ewtar2/README.md) · [Применение / Applied study](../reconstruction/ewtar2-application/README.md) · [17 математических моделей / Mathematical models](../research/README.md)

Исходные свидетельства, предыдущие результаты и статусы гипотез сохранены. / Earlier evidence, results and claim statuses are preserved.
