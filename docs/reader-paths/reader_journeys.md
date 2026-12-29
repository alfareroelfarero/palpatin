# Seven reading levels / Семь уровней чтения

[One fictional scenario](scenario.md) · [Reading map JSON](reading_map.json) · [Reader test protocol](reader_test_protocol.md)

All levels concern CARTON-DEMO, a synthetic example only. Public documents, bounded reconstruction, hypothesis/unknown and independently authored designs/results remain separate. L means reader level, not C4 architecture notation. Durations are unmeasured design goals. Start wherever you like; no compulsory steps.

Все уровни относятся к одному вымышленному случаю. Свидетельства, реконструкция, гипотезы, неизвестное и собственная модель не смешиваются. Время — цель, а не замер. Можно выбрать любой уровень.

**Five kinds of knowledge / Пять уровней знания:** fact (direct scope-matched evidence) / факт; indirect trace / косвенное свидетельство; logical reconstruction / логическая реконструкция; tentative hypothesis / гипотеза; unknown / неизвестное. OWN_DESIGN and MODEL_RESULT are separately authored contributions, not vendor evidence. [Formal definitions](../../methodology/EWTAR_SPEC.md).

| Level | Audience | Target |
|---|---|---|
| [L0](#l0) | ordinary visitor / Посетитель | 15–30 seconds |
| [L1](#l1) | entrepreneur / Предприниматель | 2–3 minutes |
| [L2](#l2) | junior developer / Начинающий разработчик | 5–10 minutes |
| [L3](#l3) | AI engineer / AI-инженер | 15–30 minutes |
| [L4](#l4) | system architect / Системный архитектор | 30–120 minutes |
| [L5](#l5) | scientist / Учёный | deep engineering; duration unspecified |
| [L6](#l6) | Palantir specialist / Специалист Palantir | independent verification; duration unspecified |

## L0

**ordinary visitor / Посетитель · 15–30 seconds**

One independent investigation: public evidence → bounded reconstruction → our own design. A fictional carton workshop might exhaust 720 sheets at h72 (10/h), after a 960-sheet delivery is delayed to h96. Nothing proves a private Palantir mechanism.

Независимое исследование: публичные свидетельства → ограниченная реконструкция → собственный проект. Условный цех исчерпает 720 листов на час 72 при расходе 10/ч и задержке заказа до часа 96. Это не доказательство закрытого механизма.

**What is PALPATINE and what happened?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [README.md](../../README.md)
- [README.ru.md](../../README.ru.md)
- [docs/ATLAS.md#13--three-research-layers](../../docs/ATLAS.md#13--three-research-layers)

[L0 / Start](#l0) · [Next / Далее](#l1)

## L1

**entrepreneur / Предприниматель · 2–3 minutes**

Read stock and revised ETA; forecast shortage; compare waiting with hypothetical split; separately review a proposal; simulate and update only the fictional result. Waiting yields 240 unmet by h96; split preserves 480 at h72, without proving feasibility or ROI.

Читаем остаток и новый срок, прогнозируем дефицит, сравниваем ожидание с условным разделением, отдельно согласуем предложение и обновляем лишь условный результат. Ожидание — 240 непокрытых листов к часу 96; разделение — 480 остатка к часу 72. Реальная выгода не доказана.

**What decision does the example support, and who approves it?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [docs/READING_GUIDE.md](../../docs/READING_GUIDE.md)
- [docs/ATLAS.md#01--system-map](../../docs/ATLAS.md#01--system-map)
- [docs/ATLAS.md#06--agent-and-decision](../../docs/ATLAS.md#06--agent-and-decision)
- [docs/ATLAS.md#09--authority](../../docs/ATLAS.md#09--authority)

[L0 / Start](#l0) · [Previous / Назад](#l0) · [Next / Далее](#l2)

## L2

**junior developer / Начинающий разработчик · 5–10 minutes**

Follow T01–T18: intent, access, fixtures, versions, validation, entities, projection, query, context, forecast, options, simulation, proposal, review, mock intent, mock receipt, evaluation, synthetic knowledge. Fixture IDs are not S/O evidence IDs.

Проследите T01–T18: намерение, доступ, входы, версии, проверка, объекты, представление, запрос, контекст, прогноз, варианты, симуляция, предложение, согласование, условное намерение, условное получение, оценка и обновление знания. ID входов не являются S/O-свидетельствами.

**Which artifacts and stages connect records to effects?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [docs/GLOSSARY.md](../../docs/GLOSSARY.md)
- [docs/ATLAS.md#02--four-graphs](../../docs/ATLAS.md#02--four-graphs)
- [docs/ATLAS.md#04--ontology](../../docs/ATLAS.md#04--ontology)
- [docs/ATLAS.md#05--osv2-and-funnel](../../docs/ATLAS.md#05--osv2-and-funnel)
- [reconstruction/system/component_catalog.md](../../reconstruction/system/component_catalog.md)
- [reconstruction/system/interface_matrix.md](../../reconstruction/system/interface_matrix.md)

[L0 / Start](#l0) · [Previous / Назад](#l1) · [Next / Далее](#l3)

## L3

[Agent lifecycle, mock simulator / Жизненный цикл агента](../agent-lifecycle/agent_lifecycle.md)

**AI engineer / AI-инженер · 15–30 minutes**

At T09, the authorized context contains explicit values and version references. T13 proposes; T14 reviews local simulation only; T16 emits mock receipts. O-003 describes public configured agents; U-05–07 remain unknown. No actual model call or authority grant.

В T09 контекст содержит значения и версии. T13 лишь предлагает; T14 согласует только симуляцию; T16 создаёт условные поступления. O-003 описывает опубликованные возможности агентов; U-05–07 остаются неизвестными. Вызова модели и реальных полномочий нет.

**How do tool authority, model context and observed outcome differ?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [docs/ATLAS.md#06--agent-and-decision](../../docs/ATLAS.md#06--agent-and-decision)
- [docs/EVIDENCE_MAP.md#o-003](../../docs/EVIDENCE_MAP.md#o-003)
- [docs/EVIDENCE_MAP.md#c-015](../../docs/EVIDENCE_MAP.md#c-015)
- [reconstruction/UNKNOWNS.md#u-05--agent-context-compiler](../../reconstruction/UNKNOWNS.md#u-05--agent-context-compiler)
- [reconstruction/UNKNOWNS.md#u-06--model-router](../../reconstruction/UNKNOWNS.md#u-06--model-router)
- [reconstruction/UNKNOWNS.md#u-07--generic-agent-memory](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory)
- [ARCHITECTURE.md#7-путь-запроса-и-reasoning](../../ARCHITECTURE.md#7-путь-запроса-и-reasoning)
- [ARCHITECTURE.md#8-действия-и-внешние-эффекты](../../ARCHITECTURE.md#8-действия-и-внешние-эффекты)

[L0 / Start](#l0) · [Previous / Назад](#l2) · [Next / Далее](#l4)

## L4

**system architect / Системный архитектор · 30–120 minutes**

The four analytical views organize the same data by resources, operations, dependencies, execution. 28 capability cards and 36 typed interfaces are logical catalog entries, not verified internal services; e.g., U-02 is unresolved cutover/crash consistency. Software delivery is separate.

Четыре аналитических ракурса: ресурсы, операции, зависимости, исполнение. 28 карточек возможностей и 36 связей — логический каталог, не проверенные сервисы. U-02 — неизвестная устойчивость индексирования к сбоям. Доставка ПО отделена.

**What logical boundaries, alternatives and constraints exist?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [reconstruction/system/README.md](../../reconstruction/system/README.md)
- [reconstruction/system/system_map.json](../../reconstruction/system/system_map.json)
- [reconstruction/system/interface_matrix.json](../../reconstruction/system/interface_matrix.json)
- [reconstruction/system/reference_design_boundary.md](../../reconstruction/system/reference_design_boundary.md)
- [reconstruction/README.md#boundary-model](../../reconstruction/README.md#boundary-model)
- [docs/ATLAS.md#03--five-control-loops](../../docs/ATLAS.md#03--five-control-loops)
- [docs/ATLAS.md#07--apollo-delivery](../../docs/ATLAS.md#07--apollo-delivery)
- [docs/ATLAS.md#08--peering-and-edge](../../docs/ATLAS.md#08--peering-and-edge)

[L0 / Start](#l0) · [Previous / Назад](#l3) · [Next / Далее](#l5)

## L5

**scientist / Учёный · deep engineering; duration unspecified**

Inspect our own canonical state ownership, contracts and finite models. In the 4,096-graph finite experiment warm restart yielded 17,668 unsupported cases of 131,072 single-seed retractions. The carton arithmetic is a separate toy example, not that benchmark.

Изучите наши контракты, владение состоянием и конечные модели. В эксперименте на 4096 графах пересчёт со старым состоянием сохранил ложную поддержку в 17 668 из 131 072 удалений основания. Расчёт картона — отдельная условная задача.

**Can independent design assumptions and finite models be inspected or rerun?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [architecture/README.md](../../architecture/README.md)
- [architecture/core/formal-system-model.md](../../architecture/core/formal-system-model.md)
- [architecture/core/canonical-state-ownership.md](../../architecture/core/canonical-state-ownership.md)
- [specs/README.md](../../specs/README.md)
- [research/FOUNDATIONS.md](../../research/FOUNDATIONS.md)
- [research/formal-audit/README.md](../../research/formal-audit/README.md)
- [docs/RESEARCH_RESULTS.md](../../docs/RESEARCH_RESULTS.md)
- [research/REPRODUCTION.md](../../research/REPRODUCTION.md)

[L0 / Start](#l0) · [Previous / Назад](#l4) · [Next / Далее](#l6)

## L6

**Palantir specialist / Специалист Palantir · independent verification; duration unspecified**

Verify C-009 against O-002/S-103. Public coordination of indexing is compatible with atomic pointer, dual routing, or phased cutover. Seek scoped version/recovery evidence; later documentation does not establish historical deployment. Marquez control: both methods 14/20 known static keys, exploratory NOT_BLIND; no superiority or equivalence proven.

Проверьте C-009 против O-002/S-103. Документированная координация индексирования совместима с атомарным указателем, двойной маршрутизацией и поэтапным переходом. Нужны различающие сведения о версиях и восстановлении. Позднее чтение не датирует раннее внедрение. Marquez: оба метода 14/20 известных статических ключей; разведочный NOT_BLIND, превосходство и эквивалентность не доказаны.

**Which assertions can be checked, challenged, falsified, or reproduced?**

[Scenario / Сценарий](scenario.md) · [Trace / Цепочка](scenario_trace.json)

- [methodology/EWTAR_SPEC.md](../../methodology/EWTAR_SPEC.md)
- [methodology/benchmark-control/README.md](../../methodology/benchmark-control/README.md)
- [reconstruction/provenance/README.md](../../reconstruction/provenance/README.md)
- [reconstruction/falsification/README.md](../../reconstruction/falsification/README.md)
- [evidence/source-index.json](../../evidence/source-index.json)
- [evidence/observations.json](../../evidence/observations.json)
- [reconstruction/CLAIMS.json](../../reconstruction/CLAIMS.json)
- [reconstruction/UNKNOWNS.md](../../reconstruction/UNKNOWNS.md)
- [docs/EVIDENCE_MAP.md#c-009](../../docs/EVIDENCE_MAP.md#c-009)
- [docs/EVIDENCE_MAP.md#o-002](../../docs/EVIDENCE_MAP.md#o-002)
- [CONTRIBUTING.md](../../CONTRIBUTING.md)
- [scripts/validate-investigation.py](../../scripts/validate-investigation.py)

[L0 / Start](#l0) · [Previous / Назад](#l5)
