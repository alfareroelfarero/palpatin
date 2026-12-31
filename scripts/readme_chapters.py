"""Paired GitHub chapters. All numerical tables use the archived runs and fixtures."""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from build_architecture_atlas import model_records
from generate_readme_architecture import labels, nodes, titles
from validate_links import slug

ROOT = Path(__file__).resolve().parents[1]
SIM = 'docs/agent-lifecycle/scenario_simulator/simulate_v2.py'
HISTORICAL_SIM = 'docs/agent-lifecycle/scenario_simulator/simulate.py'
CASES = 'docs/agent-lifecycle/scenario_tests/acceptance_result.json'
CAT = 'reconstruction/system/component_catalog.md'
LAB = """from runpy import run_path

demo = run_path("docs/agent-lifecycle/scenario_simulator/simulate_v2.py")
data = demo["fixture"]()
for hour in (48, 72, 73, 84):
    plan = {"receipts": [{"hour": hour, "quantity": 480},
                         {"hour": 96, "quantity": 480}]}
    last = demo["calculate"](data, plan)[-1]
    print(hour, last["unmet_demand_cumulative"])"""

# Repository, architectural scope, and a concrete question for this study.
PROJECTS = [
    ('Palantir OSDK', 'palantir/osdk-ts',
     'TypeScript access to Ontology objects and actions', 'Доступ к объектам и действиям онтологии из TypeScript',
     'Which order does a changed date belong to?', 'К какому заказу относится новый срок?', 'architecture/semantic/ontology-engine.md'),
    ('OpenMetadata', 'open-metadata/OpenMetadata',
     'A graph of assets, relationships and governed context', 'Граф ресурсов, связей и контекста с правилами доступа',
     'Which version could the planner see?', 'Какую версию видел планировщик?', 'architecture/data/temporal-consistency.md'),
    ('DataHub', 'datahub-project/datahub',
     'Metadata and downstream dependencies for agents', 'Метаданные и зависимые объекты для агентов',
     'What else depends on the changed fact?', 'Какие выводы зависят от изменённого факта?', 'research/unified-core-epistemic-model.mjs'),
    ('OpenLineage', 'OpenLineage/OpenLineage',
     'Events linking jobs, runs and datasets', 'События, связывающие задачи, запуски и наборы данных',
     'Can a simulated event enter the observation history?', 'Может ли симуляция попасть в историю наблюдений?', 'research/unified-core-composition-model.mjs'),
    ('Dagster', 'dagster-io/dagster',
     'Orchestration of data assets and pipelines', 'Оркестрация ресурсов данных и конвейеров',
     'Does a snapshot contain all prerequisites?', 'Есть ли в срезе все предпосылки?', 'research/unified-core-geometry-model.mjs'),
    ('LangGraph', 'langchain-ai/langgraph',
     'Stateful workflows with human intervention', 'Состояние процесса и участие человека',
     'What happens if approval expires?', 'Что случится, если одобрение истечёт?', SIM),
    ('Temporal', 'temporalio/temporal',
     'Durable workflows and retries after failure', 'Устойчивое выполнение и повтор после сбоя',
     'Is this the same request or a new one?', 'Это повтор запроса или новая команда?', 'research/unified-core-contract-model.mjs'),
    ('Argo CD', 'argoproj/argo-cd',
     'Declarative software delivery to Kubernetes', 'Декларативная поставка ПО в Kubernetes',
     'Which evidence concerns software deployment?', 'Что известно именно о развёртывании ПО?', 'docs/EVIDENCE_MAP.md#o-004'),
]

GROUPS = [
    ('How do records enter the system?', 'Как записи попадают в систему?'),
    ('How do two dates refer to one order?', 'Как связать две даты с одним заказом?'),
    ('Which tools can the assistant use?', 'Какие инструменты доступны ассистенту?'),
    ('Who may see a record and trace its origin?', 'Кто может прочитать запись и проверить её происхождение?'),
    ('How does a new software version reach an environment?', 'Как новая версия ПО попадает в среду?'),
    ('What crosses environment boundaries?', 'Что можно передать между средами?'),
]

MODEL_GROUPS = [
    ('Evidence and time', 'Основания и время', 'epistemic normalization geometry composition evolution'),
    ('Planning and constraints', 'Планирование и ограничения', 'intelligence optimization resource'),
    ('Execution and recovery', 'Исполнение и восстановление', 'readset bounded contract liveness physical'),
    ('Access and combined rules', 'Доступ и совместная работа правил', 'authority privacy independence joint'),
]


def chapters(ru):
    def t(en, rus):
        return rus if ru else en

    def table(head, rows):
        return '\n'.join('| '+' | '.join(row)+' |' for row in [head, ['---']*len(head), *rows])

    def heading(en, rus):
        return '## '+t(en,rus)

    def block(*items):
        return '\n\n'.join(items)

    def fmt(n):
        return f'{n:,}'.replace(',', ' ' if ru else ',')

    cases = {c['case']:c for c in json.loads((ROOT/CASES).read_text(encoding='utf-8'))['results']}
    runs = []
    for key in ('R01','R06','R06-expired','R08','R11','R13','R14','R18'):
        c = cases[key]
        code = ' + '.join(f'`{x}`' for x in c['fault']) or t('Normal run','Штатный запуск')
        runs.append([key+' · '+code, str(c['mock_tool_attempts']), str(c['mock_effect_count']),
                     str(c['reconcile_probes']), '`'+c['terminal']+'`',str(c['knowledge_count'])])
    cases_table = block(
        heading('What the tool did and what the caller knows','Что сделал инструмент и что об этом знает агент'),
        t('The R01–R18 figures below are selected cases from the **frozen historical acceptance baseline (31/31)**. It is not a test result for v2. The current isolated simulator preserves the scenario and adds explicit receipt-binding regressions.',
          'R01–R18 ниже — выбранные сценарии из **зафиксированной исторической приёмки (31/31)**. Это не результат испытаний v2. В действующем локальном симуляторе сохранён сценарий и добавлены регрессионные проверки привязки подтверждения.'),
        t('Read **R11** across the row. A simulated change happened once. The caller stopped before checking the receipt, so it has no basis for recording success. **R13** has the same number of effects. One lookup recovers the receipt and changes what the caller knows.',
          'Прочитайте строку **R11** слева направо. Инструмент один раз изменил условный заказ. Агент остановился до проверки подтверждения, поэтому у него нет оснований записать успех. В **R13** количество изменений такое же. Одна проверка статуса возвращает подтверждение, и агент узнаёт результат.'),
        table(t(['Case','Calls','Effects','Lookups','Final state','Memory entries'],
                ['Сценарий','Вызовы','Изменения','Сверки','Итог','Записи в памяти']),runs),
        t('**R08** sends the same request twice. The local ledger recognizes its key and payload, so there is one effect. **R18** loses access after a receipt arrives. A matching simulated receipt alone cannot authorize a new memory entry. All counters refer to one isolated run.',
          '**R08** дважды отправляет одинаковый запрос. Локальный журнал узнаёт ключ и содержимое команды, поэтому изменение одно. В **R18** после получения подтверждения доступ отозван. Само подтверждение не даёт права сохранить вывод. Все счётчики относятся к одному изолированному запуску.'),
        t(f'[Inspect all {len(cases)} historical cases]({CASES}) · [Frozen simulator]({HISTORICAL_SIM}) · [Active v2 simulator]({SIM})',
          f'[Исторические сценарии ({len(cases)})]({CASES}) · [Зафиксированный симулятор]({HISTORICAL_SIM}) · [Действующий симулятор v2]({SIM})'))
    lab = block(
        '### '+t('Try changing the first delivery date','Что изменит один час задержки?'),
        t('The warehouse can cover **720 ÷ 10 = 72 hours**. Over 96 hours the workshop needs 960 sheets. A first batch of at least 240 sheets by hour 72 covers the gap under constant demand. The proposed batch of 480 leaves a margin of 240. The simulator compares two fixed plans. It does not optimize batch size.',
          'Запаса хватит на **720 ÷ 10 = 72 часа**. За 96 часов мастерской нужны 960 листов. При постоянном расходе достаточно получить хотя бы 240 листов к 72-му часу. Первая партия из 480 даёт запас ещё в 240 листов. Симулятор сравнивает два заданных графика. Оптимальный размер партии он не ищет.'),
        t('Run this Python snippet from the repository root. Only the first arrival time changes. Each hour consumes stock before deliveries are added.',
          'Запустите этот фрагмент Python из корня репозитория. Меняется только время первого прибытия. В начале каждого шага модель списывает расход за час, затем принимает поставку.'),
        '```python\n'+LAB+'\n```',
        table(t(['First arrival, h','Unmet demand by hour 96, sheets'],['Первая поставка, час','Дефицит к 96-му часу, листов']),
              [['48','0'],['72','0'],['73','10'],['84','120']]),
        t('The one-hour slip from 72 to 73 costs ten sheets of unserved demand. Looking only at the final stock hides the interruption. This experiment calls the inventory calculator directly. It never dispatches a change.',
          'Опоздание с 72-го на 73-й час оставляет без покрытия десять листов спроса. Если смотреть только на конечный запас, простой легко пропустить. Здесь вызывается только функция расчёта остатков. Команда на изменение заказа не отправляется.'))

    anchors = {s[:3]:slug(s) for s in re.findall(r'^## (V\d\d .+)$',(ROOT/CAT).read_text(encoding='utf-8'),re.M)}
    if set(anchors)!=set(labels):
        raise ValueError('component headings changed')
    groups = []
    for key, question in zip(sorted(titles),GROUPS,strict=True):
        refs = [f'[{labels[k][ru]}]({CAT}#{anchors[k]})' for k in labels if nodes[k]['group']==key]
        groups.append([titles[key][ru],question[ru],' · '.join(refs)])
    catalog = block(
        '### '+t('28 capabilities in six groups','28 функций в шести группах'),
        t('Start with a question. Each link opens a component card with inputs, outputs, a possible failure and evidence that could change the interpretation. A card names a logical capability. Several may share an implementation.',
          'Выберите вопрос. Каждая ссылка ведёт к карточке с входными данными, результатом, возможным сбоем и условиями пересмотра вывода. Карточка обозначает логическую функцию. Несколько функций могут иметь общую реализацию.'),
        '\n\n'.join(f'**{name}** — {question}\n\n{refs}' for name,question,refs in groups))
    related = block(
        heading('How eight related projects approach the problem','Как устроены восемь смежных проектов'),
        t('Suppose the delivery date changes. Different projects help with different parts of that decision. The first link in each row opens the project’s current GitHub homepage. The last opens the corresponding question in PALPATINE. [Pinned README snapshots from the 31 December 2026 reread](docs/editorial/repository_comparison.md) provide the comparison record. These are architectural comparisons drawn from documentation. We did not benchmark the products or connect them to the simulator.',
          'Представьте, что срок поставки изменился. Разным частям этой задачи соответствуют разные проекты. Слева — текущая главная страница проекта на GitHub, справа — конкретный вопрос в PALPATINE. [Зафиксированные версии README при повторной сверке 31 декабря 2026 года](docs/editorial/repository_comparison.md) сохраняют основания сравнения. Сравнение основано на документации. Мы не измеряли производительность продуктов и не подключали их к симулятору.'),
        table(t(['Repository','Relevant mechanism','Question in PALPATINE'],['Репозиторий','Какой механизм разбираем','Вопрос в PALPATINE']),
              [[f'[{name}](https://github.com/{repo})', t(en,rus),f'[{t(q,r)}]({path})'] for name,repo,en,rus,q,r,path in PROJECTS]),
        t('**A checkpoint and a receipt answer different questions.** A workflow may resume at the correct step while an external effect is still unknown. The next check is whether the original operation has a matching receipt. The local example lets you inspect both sides of that boundary.',
          '**Точка восстановления и подтверждение отвечают на разные вопросы.** Можно точно знать, с какого шага продолжить процесс, и всё ещё не знать, изменился ли заказ. Следующий вопрос — есть ли подтверждение именно у исходной операции. В локальном примере можно увидеть обе стороны этого расхождения.'),
        t('[Compare approval, retries and provenance](docs/atlas-v2/comparison.md) · [Compare the eight READMEs](docs/editorial/repository_comparison.md)',
          '[Согласование, повторы и происхождение данных](docs/atlas-v2/comparison.md) · [Сравнение восьми README](docs/editorial/repository_comparison.md)'))
    models = {r['id']:r for r in model_records()}
    matrix = [heading('All 17 experiments, with code and outputs','Все 17 экспериментов с кодом и результатами'),
              t('The left link opens the executable model. The number opens its recorded JSON output. Read the middle column before interpreting a fraction. Depending on the row, it counts schedules, weakened rules, pairs or transitions. There is no shared denominator.',
                'Ссылка слева открывает код, число справа — сохранённый результат в JSON. Сначала прочитайте средний столбец. В разных строках подсчитываются расписания, ослабленные правила, пары или переходы. Общего знаменателя у этих долей нет.')]
    for en,rus,names in MODEL_GROUPS:
        matrix.append('### '+t(en,rus))
        section = []
        for name in names.split():
            record = models.pop(name)
            q,metric = record['question'][ru],record['metric'][ru]
            result = fmt(record['value'])+' / '+fmt(record['total'])
            section.append([f'[{q}](research/unified-core-{name}-model.mjs)',metric,
                            f'[{result}](research/formal-audit/runs/{name}.stdout.json)'])
        matrix.append(table(t(['Question and code','What was counted','Output'],['Вопрос и код','Что подсчитали','Результат']),section))
    if models:
        raise ValueError('Missing model in README')
    return dict(lab=lab, cases=cases_table, catalog=catalog, related=related, models=block(*matrix))

