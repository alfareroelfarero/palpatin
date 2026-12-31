# How eight repositories explain their systems

[English overview](../../README.md) · [По-русски](#как-восемь-репозиториев-объясняют-свои-системы) · [Architectural comparison](../atlas-v2/comparison.md)

Original qualitative comparison: 30 December 2026; no exact original README revisions were recorded. On 31 December 2026, the eight public README files below were re-read through GitHub at their verified default-branch head commits. Each linked section is pinned to that later revision; it does not retroactively date or authenticate the original comparison. This concerns documentation and entry points. No products were deployed or ranked.

| Project | How the README helps the reader | Application to PALPATINE |
|---|---|---|
| [OpenLineage](https://github.com/OpenLineage/OpenLineage/blob/9c9b7b539ee41a101e2b2c0c8f2584efc35c89d7/README.md#problem) | Shows the problem before introducing the core model. | Begin with a tool that acts and an agent that misses the reply. |
| [DataHub](https://github.com/datahub-project/datahub/blob/76293896f5bf3321a813171271f70f69dd11ad41/README.md#what-your-coding-agent-can-do-with-datahub) | Pairs routine user requests with the context needed to answer them. | Let the reader choose a question and jump to a concrete outcome. |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata/blob/a96ec8848a4b1785d63dd8e8c1321259ca42cd93/README.md#the-context-openmetadata-connects) | Follows metadata from collection through use and describes the entities in the graph. | Connect the overview to the actual component cards and their limits. |
| [Palantir OSDK](https://github.com/palantir/osdk-ts/blob/3f6fba6e59e0660ea1af0c59f2183c85b83453af/README.md#packages) | Distinguishes the library, packages, prerequisites and client setup. | State precisely which part runs and what it needs. |
| [LangGraph](https://github.com/langchain-ai/langgraph/blob/0c679ad980faf1102a74e78e9ac975061f06debc/README.md#why-use-langgraph) | Puts installation and a choice of libraries ahead of the broader explanation of stateful workflows. | Run a local example before introducing the full design. |
| [Temporal](https://github.com/temporalio/temporal/blob/3d5633b060526deb3c357ed5158a7518b1004c45/README.md#getting-started) | Gives the reader a local run, sample workflows and a way to inspect them. | Print the outcome, then inspect the simulator’s event log. |
| [Dagster](https://github.com/dagster-io/dagster/blob/f368dc5fc892f5de8ebfe2dd7d39fe668da0ef12/README.md#key-features) | Organizes its capabilities by responsibility. | Give planning, execution, permissions and memory distinct sections. |
| [Argo CD](https://github.com/argoproj/argo-cd/blob/5ae60a2fbbed46b9e6ab810ce76b8ed686dc1856/README.md#what-is-argo-cd) | Defines the deployment problem and explains the motivation early. | Explain why deploying scheduling software and changing an order need separate evidence. |

**What a research repository adds.** A tutorial can end when the first command works. A reviewer also needs to know what would change the conclusion. The [relationship guide](../atlas-v2/relations.md) separates hypotheses from source review. The [model gallery](../atlas-v2/gallery.md) provides code, recorded results and the limits of each enumeration.

## Как восемь репозиториев объясняют свои системы

Первоначальное качественное сравнение проведено 30 декабря 2026 года; точные редакции изученных тогда README не зафиксированы. 31 декабря 2026 года все восемь публичных README ниже повторно прочитаны через GitHub с привязкой к проверенным текущим коммитам веток по умолчанию. Ссылки закрепляют эти более поздние редакции и не подтверждают задним числом версии первоначального сравнения. Сравнивались документация и способы показать первый результат. Продукты не запускались, рейтинг производительности не составлялся.

| Проект | Как построен README | Что это даёт читателю PALPATINE |
|---|---|---|
| [OpenLineage](https://github.com/OpenLineage/OpenLineage/blob/9c9b7b539ee41a101e2b2c0c8f2584efc35c89d7/README.md#problem) | Сначала показана проблема, затем вводятся сущности модели. | Читатель видит потерю ответа и понимает, зачем нужен журнал. |
| [DataHub](https://github.com/datahub-project/datahub/blob/76293896f5bf3321a813171271f70f69dd11ad41/README.md#what-your-coding-agent-can-do-with-datahub) | Типовые запросы соседствуют с данными, необходимыми для решения. | Можно начать с вопроса и сразу перейти к проверяемому результату. |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata/blob/a96ec8848a4b1785d63dd8e8c1321259ca42cd93/README.md#the-context-openmetadata-connects) | Путь данных связан с описанием сущностей и отношений. | Из карты можно открыть любую из 28 карточек и увидеть её ограничения. |
| [Palantir OSDK](https://github.com/palantir/osdk-ts/blob/3f6fba6e59e0660ea1af0c59f2183c85b83453af/README.md#packages) | Разделены назначение библиотеки, пакеты и настройка клиента. | Видно, что можно запустить локально и какие нужны зависимости. |
| [LangGraph](https://github.com/langchain-ai/langgraph/blob/0c679ad980faf1102a74e78e9ac975061f06debc/README.md#why-use-langgraph) | Установка и выбор библиотеки предшествуют описанию возможностей. | Первое решение можно повторить до погружения в спецификацию. |
| [Temporal](https://github.com/temporalio/temporal/blob/3d5633b060526deb3c357ed5158a7518b1004c45/README.md#getting-started) | После запуска приведены примеры и способы проверить состояние процесса. | Результат можно сверить с журналом симулятора. |
| [Dagster](https://github.com/dagster-io/dagster/blob/f368dc5fc892f5de8ebfe2dd7d39fe668da0ef12/README.md#key-features) | Возможности сгруппированы по задачам. | У планирования, исполнения, полномочий и памяти есть свои разделы. |
| [Argo CD](https://github.com/argoproj/argo-cd/blob/5ae60a2fbbed46b9e6ab810ce76b8ed686dc1856/README.md#what-is-argo-cd) | В начале объясняется, какую задачу решает поставка ПО. | Проще увидеть разницу между обновлением программы и изменением заказа. |

**Что добавляет исследовательский репозиторий.** После запуска рецензенту нужно понять, какое наблюдение изменило бы вывод. [Карта связей](../atlas-v2/relations.ru.md) разделяет статус гипотезы и проверку источника. [Галерея моделей](../atlas-v2/gallery.ru.md) показывает код, сохранённый результат и границы каждого перебора.
