# Проследить решение

[Обзор](../../README.ru.md) · [English](walk.md)

Пройдите путь предложения, выберите исход и проверьте, что останется в памяти. Карта описывает наш проект. Номера переходов относятся только к локальной симуляции.

[Запрос](#запрос) · [Данные](#данные) · [Онтология](#онтология) · [Контекст](#контекст) · [План](#план) · [Разрешение](#разрешение) · [Исполнение](#исполнение) · [Проверка](#проверка) · [Оценка](#оценка) · [Память](#память)

## Запрос

Кто вправе задать вопрос и с какой целью?

[Описание](../../architecture/core/trust-boundaries.md) · [T01–T02](../agent-lifecycle/agent_lifecycle.md)

[Далее — Данные](#данные)

## Данные

Какая версия была доступна на момент решения?

[Описание](../../architecture/data/temporal-consistency.md) · [T03–T05](../agent-lifecycle/agent_lifecycle.md)

[Далее — Онтология](#онтология)

## Онтология

Относятся ли две записи к одному объекту? Отделите его идентичность от текущего представления.

[Описание](../../architecture/semantic/ontology-engine.md) · [T06–T07](../agent-lifecycle/agent_lifecycle.md)

[Далее — Контекст](#контекст)

## Контекст

Какие объекты агент может прочитать по действующим правилам?

[Описание](../../architecture/intelligence/agent-runtime.md) · [T08–T09](../agent-lifecycle/agent_lifecycle.md)

[Далее — План](#план)

## План

Какие варианты допустимы? Изменится ли выбор после ещё одного наблюдения?

[Описание](../../architecture/intelligence/active-intelligence-planner.md) · [T10–T13](../agent-lifecycle/agent_lifecycle.md)

[Далее — Разрешение](#разрешение)

## Разрешение

Кто одобрил именно это предложение? Просроченное разрешение останавливает отправку.

[Описание](../../architecture/core/trust-boundaries.md) · [T14](../agent-lifecycle/agent_lifecycle.md)

[Отказать](#denied) · [Одобрить](#исполнение)

## Исполнение

Зафиксирована ли команда на отправку? Запись намерения ещё не подтверждает исполнение.

[Описание](../../architecture/execution/state-machines.md) · [T15](../agent-lifecycle/agent_lifecycle.md)

[Далее — Проверка](#проверка)

## Проверка

Соответствует ли подтверждение запросу? Если оно потерялось, проверяем статус. Без ответа результат остаётся неизвестным.

[Описание](../../docs/visual-atlas/agent.md#a05) · [T16](../agent-lifecycle/agent_lifecycle.md)

[Подтверждение получено](#оценка) · [Ответ потерялся](#lookup) · [Работа прервана после отправки](#unknown_receipt)

## Оценка

Совпал ли результат с прогнозом? Исходы имитации учитываются отдельно.

[Описание](../../architecture/assurance/feedback-loops.md) · [T17](../agent-lifecycle/agent_lifecycle.md)

[Далее — Память](#память)

## Память

Что можно сохранить для следующего решения? В демо вывод живёт только в памяти текущего запуска.

[Описание](../../architecture/data/execution-procedural-memory.md) · [T18](../agent-lifecycle/agent_lifecycle.md)

[Что произойдёт при отзыве основания](gallery.ru.md#epistemic)

## DENIED

R06. Вызовов и действий нет, вывод отсутствует. [Вернуться к разрешению](#разрешение).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault deny_review
```

## LOOKUP

R13. Один вызов, один запрос статуса, одно действие. Подтверждение найдено. [Перейти к оценке](#оценка).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault lost_receipt
```

## UNKNOWN_RECEIPT

R11. В журнале симулятора есть действие, но подтверждение недоступно. Выполнение остановлено до оценки. [Сравнить с проверкой статуса](#lookup).

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault abort_after_commit
```
