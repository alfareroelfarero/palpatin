# How eight repositories explain their systems

[English overview](../../README.md) · [По-русски](#как-восемь-репозиториев-объясняют-свои-системы) · [Architectural comparison](../atlas-v2/comparison.md)

30 December 2026 · Qualitative reading of the public project READMEs. The links point to the projects’ live default branches. This comparison concerns documentation and entry points. No products were deployed or ranked.

| Project | How the README helps the reader | Application to PALPATINE |
|---|---|---|
| [OpenLineage](https://github.com/OpenLineage/OpenLineage) | Shows the problem before introducing the core model. | Begin with a tool that acts and an agent that misses the reply. |
| [DataHub](https://github.com/datahub-project/datahub) | Pairs routine user requests with the context needed to answer them. | Let the reader choose a question and jump to a concrete outcome. |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Follows metadata from collection through use and describes the entities in the graph. | Connect the overview to the actual component cards and their limits. |
| [Palantir OSDK](https://github.com/palantir/osdk-ts) | Distinguishes the library, packages, prerequisites and client setup. | State precisely which part runs and what it needs. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Puts installation and a choice of libraries ahead of the broader explanation of stateful workflows. | Run a local example before introducing the full design. |
| [Temporal](https://github.com/temporalio/temporal) | Gives the reader a local run, sample workflows and a way to inspect them. | Print the outcome, then inspect the simulator’s event log. |
| [Dagster](https://github.com/dagster-io/dagster) | Organizes its capabilities by responsibility. | Give planning, execution, permissions and memory distinct sections. |
| [Argo CD](https://github.com/argoproj/argo-cd) | Defines the deployment problem and explains the motivation early. | Explain why deploying scheduling software and changing an order need separate evidence. |

**What a research repository adds.** A tutorial can end when the first command works. A reviewer also needs to know what would change the conclusion. The [relationship guide](../atlas-v2/relations.md) separates hypotheses from source review. The [model gallery](../atlas-v2/gallery.md) provides code, recorded results and the limits of each enumeration.

## Как восемь репозиториев объясняют свои системы

Сравнение главных страниц на 30 декабря 2026 года. Ссылки ведут на текущие версии проектов. Сравнивались способы объяснить устройство системы и помочь читателю проверить первый результат. Продукты не запускались, рейтинг производительности не составлялся.

| Проект | Как построен README | Что это даёт читателю PALPATINE |
|---|---|---|
| OpenLineage | Сначала показана проблема, затем вводятся сущности модели. | Читатель видит потерю ответа и понимает, зачем нужен журнал. |
| DataHub | Типовые запросы соседствуют с данными, необходимыми для решения. | Можно начать с вопроса и сразу перейти к проверяемому результату. |
| OpenMetadata | Путь данных связан с описанием сущностей и отношений. | Из карты можно открыть любую из 28 карточек и увидеть её ограничения. |
| Palantir OSDK | Разделены назначение библиотеки, пакеты и настройка клиента. | Видно, что можно запустить локально и какие нужны зависимости. |
| LangGraph | Установка и выбор библиотеки предшествуют описанию возможностей. | Первое решение можно повторить до погружения в спецификацию. |
| Temporal | После запуска приведены примеры и способы проверить состояние процесса. | Результат можно сверить с журналом симулятора. |
| Dagster | Возможности сгруппированы по задачам. | У планирования, исполнения, полномочий и памяти есть свои разделы. |
| Argo CD | В начале объясняется, какую задачу решает поставка ПО. | Проще увидеть разницу между обновлением программы и изменением заказа. |

**Что добавляет исследовательский репозиторий.** После запуска рецензенту нужно понять, какое наблюдение изменило бы вывод. [Карта связей](../atlas-v2/relations.ru.md) разделяет статус гипотезы и проверку источника. [Галерея моделей](../atlas-v2/gallery.ru.md) показывает код, сохранённый результат и границы каждого перебора.
