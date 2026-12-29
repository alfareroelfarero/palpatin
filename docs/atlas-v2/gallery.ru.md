# Семнадцать экспериментов

[Обзор](../../README.ru.md) · [Пересчёт](review.md) · [English](gallery.md)

У каждой доли свой знаменатель. Это результаты перебора в конечных моделях. По этим данным нельзя сравнивать реальные системы или судить о частоте сбоев.

[Память](#epistemic) · [Конкуренция изменений](#readset) · [Время](#normalization) · [Отправка](#bounded) · [История](#composition) · [Согласованность](#joint) · [Инварианты](#independence) · [Зависимости](#geometry) · [Планирование](#intelligence) · [Распределение](#optimization) · [Видимость](#privacy) · [Сроки](#liveness) · [Повторы](#contract) · [Делегирование](#authority) · [Бюджет](#resource) · [Оценка](#evolution) · [Хранение](#physical)

## epistemic

**Может ли вывод пережить свой единственный источник?**

Если начать с прошлого ответа, два утверждения в цикле могут поддержать друг друга. Пересчёт от оставшихся источников снимает оба. Проверены четыре литерала и правила с одной положительной предпосылкой.

Необоснованные выводы после отзыва — **17 668 / 131 072**

```sh
node research/unified-core-epistemic-model.mjs
```

[Код](../../research/unified-core-epistemic-model.mjs) · [Результат](../../research/formal-audit/runs/epistemic.stdout.json)

## readset

**Могут ли два верных решения оставить смену пустой?**

Оба дежурных видят напарника и одновременно решают уйти. Проверка только своей записи пропускает оба решения. Атомарная проверка обеих записей устранила все нарушения в шести вариантах.

Нарушения при локальной проверке — **2 / 6**

```sh
node research/unified-core-readset-model.mjs
```

[Код](../../research/unified-core-readset-model.mjs) · [Результат](../../research/formal-audit/runs/readset.stdout.json)

## normalization

**Когда запись можно использовать?**

Запись может прийти до выбранной даты, а попасть в реестр позже. Проверка обеих дат совпала с эталоном на сетке из четырёх моментов времени.

Преждевременное включение по времени получения — **10 / 40**

```sh
node research/unified-core-normalization-model.mjs
```

[Код](../../research/unified-core-normalization-model.mjs) · [Результат](../../research/formal-audit/runs/normalization.stdout.json)

## bounded

**Может ли повтор удвоить действие?**

У двух задач общий лимит в одну единицу. Поочерёдное ослабление контроля бюджета, полномочий и повтора даёт по контрпримеру. Базовая модель обходит 18 состояний.

Ослабленные варианты с контрпримером — **3 / 3**

```sh
node research/unified-core-bounded-model.mjs
```

[Код](../../research/unified-core-bounded-model.mjs) · [Результат](../../research/formal-audit/runs/bounded.stdout.json)

## composition

**Может ли сценарий попасть в историю как факт?**

Без проверки имитация действия попадает в наблюдения. Две другие системы проверяют потерю причины и доступ к будущей версии. Совместная работа трёх систем здесь не проверялась.

Ослабленные системы с контрпримером — **3 / 3**

```sh
node research/unified-core-composition-model.mjs
```

[Код](../../research/unified-core-composition-model.mjs) · [Результат](../../research/formal-audit/runs/composition.stdout.json)

## joint

**Как связаны проверки при исполнении?**

Базовый вариант охватывает 3 408 состояний и 14 168 переходов. У каждого ослабления есть контрпример, включая запись без исходящего события. Обновление у владельца считается атомарным.

Варианты с нарушением — **10 / 10**

```sh
node research/unified-core-joint-model.mjs
```

[Код](../../research/unified-core-joint-model.mjs) · [Результат](../../research/formal-audit/runs/joint.stdout.json)

## independence

**Может ли одна проверка заменить другую?**

Отключение каждой группы выявило нарушение только её условия. Так проверяются конкретные индикаторы. В одной группе отключаются сразу две проверки.

Группы с изолированным нарушением — **7 / 7**

```sh
node research/unified-core-independence-model.mjs
```

[Код](../../research/unified-core-independence-model.mjs) · [Результат](../../research/formal-audit/runs/independence.stdout.json)

## geometry

**Всегда ли доступные данные согласованы?**

Запись может быть видна без своей предпосылки. Отбор записей со всеми предками совпал с полным перебором подмножеств для 64 ациклических графов на четырёх вершинах.

Несогласованные наивные срезы — **516 / 1 024**

```sh
node research/unified-core-geometry-model.mjs
```

[Код](../../research/unified-core-geometry-model.mjs) · [Результат](../../research/formal-audit/runs/geometry.stdout.json)

## intelligence

**Может ли второй вопрос сделать первый полезным?**

Два по отдельности бесполезных ответа вместе определяют выбор. Динамическое программирование совпало с перебором деревьев глубины до двух в четырёх равновероятных мирах.

Случаи проигрыша жадной стратегии — **432 / 32 928**

```sh
node research/unified-core-intelligence-model.mjs
```

[Код](../../research/unified-core-intelligence-model.mjs) · [Результат](../../research/formal-audit/runs/intelligence.stdout.json)

## optimization

**Как общие данные влияют на выбор задач?**

Три задачи конкурируют за бюджет. Точный совместный выбор с общими данными иногда выигрывает у раздельного жадного. Меняются сразу два условия, поэтому весь выигрыш нельзя приписать алгоритму.

Победы совместного выбора — **38 961 / 296 352**

```sh
node research/unified-core-optimization-model.mjs
```

[Код](../../research/unified-core-optimization-model.mjs) · [Результат](../../research/formal-audit/runs/optimization.stdout.json)

## privacy

**Позволяют ли метаданные различить скрытые состояния?**

При раскрытии метаданных наблюдатель различает пары, совпадающие в строгом режиме. Сравнение заканчивается при первом разрешённом различающемся ответе.

Различимые пары при раскрытии метаданных — **3 706 / 14 043**

```sh
node research/unified-core-privacy-model.mjs
```

[Код](../../research/unified-core-privacy-model.mjs) · [Результат](../../research/formal-audit/runs/privacy.stdout.json)

## liveness

**Когда нужно сообщить о неопределённости?**

Без срока ответ может запоздать. При проверке на каждом такте строгий вариант укладывается в срок на горизонте пяти событий, даже когда итог неизвестен.

Нарушения без срока ответа — **1 600 / 3 125**

```sh
node research/unified-core-liveness-model.mjs
```

[Код](../../research/unified-core-liveness-model.mjs) · [Результат](../../research/formal-audit/runs/liveness.stdout.json)

## contract

**Означает ли один ключ один и тот же запрос?**

Без области действия новая команда может выглядеть повтором. Строгий вариант совпал с эталоном на всех последовательностях из трёх запросов в заданном алфавите.

Расхождения без учёта области действия — **672 / 4 096**

```sh
node research/unified-core-contract-model.mjs
```

[Код](../../research/unified-core-contract-model.mjs) · [Результат](../../research/formal-audit/runs/contract.stdout.json)

## authority

**Что произойдёт после отзыва родительского права?**

Проверка только дочернего разрешения может пропустить отзыв родительского. В строгом режиме нарушений не найдено при условии актуальной версии прав и атомарной проверки при выдаче.

Нарушения при проверке только дочернего права — **154 / 32 768**

```sh
node research/unified-core-authority-model.mjs
```

[Код](../../research/unified-core-authority-model.mjs) · [Результат](../../research/formal-audit/runs/authority.stdout.json)

## resource

**Освобождает ли тайм-аут резерв?**

После тайм-аута счёт ещё может прийти. Раннее снятие резерва оставляет работу без покрытия. В модели двух задач итоговая стоимость ограничена сверху.

Ошибочные переходы при раннем снятии резерва — **200 / 332**

```sh
node research/unified-core-resource-model.mjs
```

[Код](../../research/unified-core-resource-model.mjs) · [Результат](../../research/formal-audit/runs/resource.stdout.json)

## evolution

**Могут ли разные примеры иметь один источник?**

Шесть записей происходят из трёх источников. Деление по идентификатору допускает общий источник у обучения и теста. Лишь 216 разбиений разделяют источники. Статистическую независимость это не доказывает.

Разбиения с общими источниками — **386 / 602**

```sh
node research/unified-core-evolution-model.mjs
```

[Код](../../research/unified-core-evolution-model.mjs) · [Результат](../../research/formal-audit/runs/evolution.stdout.json)

## physical

**Может ли запись остаться без события?**

Раздельная запись данных и исходящего события допускает разрыв. В строгом варианте нарушений нет на 193 переходах. У каждого варианта своё множество достижимых состояний.

Разрывы при раздельной записи — **67 / 275**

```sh
node research/unified-core-physical-model.mjs
```

[Код](../../research/unified-core-physical-model.mjs) · [Результат](../../research/formal-audit/runs/physical.stdout.json)
