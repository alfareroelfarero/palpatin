# Architectural comparisons

[По-русски](#сопоставление-архитектур) · [Reference design](../../ARCHITECTURE.md) · [Research protocol](../../methodology/PROTOCOL.md)

Suppose a reviewer approves a change and the caller loses the reply. Four independent questions follow. The sources below describe different layers. No product benchmark, feature gap or integration test is implied.

| Question | Published approach | How to inspect PALPATINE |
|---|---|---|
| Which object and action are in scope? | [Foundry Ontology](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) connects data, logic, actions and security. [AIP agents](https://www.palantir.com/docs/foundry/agents/overview) expose configured tools. | Inspect [I08 and I10](../../reconstruction/system/interface_matrix.md). The configured tool is documented. The choice of context for a particular request remains a hypothesis. |
| Can a human pause and resume the workflow? | [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) save state and resume with an external value. The interrupted node starts again, so pre-interrupt effects require care. | [Mock approval](../agent-lifecycle/executable_subset.json) is bound to a proposal and snapshot. The simulation has no persistent resumable worker. |
| Is performing the operation again safe? | [Temporal Activities](https://docs.temporal.io/activity-definition) recommend idempotent implementations to handle repeated attempts. | A missing receipt triggers a bounded status check. [Scoped replay](gallery.md#contract) tests a different question — whether scope, key and payload identify the same operation. |
| What did a run actually observe? | [OpenLineage](https://openlineage.io/docs/spec/object-model/) describes runs of jobs with input and output datasets through events. | [Feedback](../../architecture/assurance/feedback-loops.md) asks what a specific result can support. The [retraction model](gallery.md#epistemic) asks what happens when support disappears. |

A software rollout has its own actors and status. [Apollo](https://www.palantir.com/docs/apollo/core/overview) describes software delivery. The bridge in I22 remains unknown. A deployment status cannot serve as the simulated order receipt.

## Сопоставление архитектур

Диспетчер одобрил изменение, а ответ потерялся. Что именно нужно проверить? Ниже сопоставлены задачи разных уровней. Производительность и полнота продуктов здесь не оценивались.

| Вопрос | Подход | Как его разобрать в PALPATINE |
|---|---|---|
| К какому объекту относится действие? | [Foundry Ontology](https://www.palantir.com/docs/foundry/architecture-center/ontology-system) связывает данные, логику, действия и права. [AIP](https://www.palantir.com/docs/foundry/agents/overview) поддерживает настроенные инструменты. | В [матрице](../../reconstruction/system/interface_matrix.md) вызов инструмента I10 описан в документации. Способ передачи контекста I08 остаётся гипотезой. |
| Как продолжить после согласования? | [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts) сохраняет состояние при прерывании. При возобновлении узел запускается сначала. | В [демо](../agent-lifecycle/executable_subset.json) разрешение относится к конкретной версии предложения и данных. Постоянного процесса для возобновления работы нет. |
| Можно ли повторить действие? | [Temporal](https://docs.temporal.io/activity-definition) рекомендует сделать операции идемпотентными, чтобы повтор не менял итог. | При потере ответа симулятор запрашивает статус. [Модель повторов](gallery.ru.md#contract) показывает, почему одного ключа недостаточно. |
| Что именно произошло? | [OpenLineage](https://openlineage.io/docs/spec/object-model/) связывает события запуска задания с его входными и выходными наборами данных. | [Оценка](../../architecture/assurance/feedback-loops.md) определяет, какой вывод допускает результат. [Модель памяти](gallery.ru.md#epistemic) проверяет последствия отзыва основания. |

[Apollo](https://www.palantir.com/docs/apollo/core/overview) отвечает за поставку ПО. Внутренняя связь I22 не установлена. Успешное развёртывание ПО не подтверждает изменение заказа.

These are live documentation links for reading context, not pinned document revisions. They do not change the frozen source register or establish the historical deployment of a capability. See [the pinned README comparison](../editorial/repository_comparison.md) for the eight-project editorial review.

Это текущие ссылки на документацию, а не закреплённые версии документов. Они не меняют зафиксированный реестр источников и не устанавливают историческое развёртывание функций. См. [сравнение восьми README с привязкой к коммитам](../editorial/repository_comparison.md#как-восемь-репозиториев-объясняют-свои-системы).
