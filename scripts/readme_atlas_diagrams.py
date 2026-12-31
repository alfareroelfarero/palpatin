#!/usr/bin/env python3
"""Bilingual native README diagrams for the bounded PALPATINE research atlas.

The capability and interface inventories are exact projections of the public
research registers. Diagrams for the demo and independent design deliberately
do not assert vendor implementation, actual suppliers, network topology, or
production guarantees. No network or generated repository writes.
"""
from __future__ import annotations

from collections import Counter
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "G01": ("Data & compute", "Данные и вычисления"),
    "G02": ("Ontology & objects", "Онтология и объекты"),
    "G03": ("AI & workflows", "ИИ и процессы"),
    "G04": ("Identity & governance", "Права и управление"),
    "G05": ("Software delivery", "Поставка ПО"),
    "G06": ("Sharing & offline", "Обмен и офлайн"),
}
# Short display labels for the full map; immutable IDs resolve to the complete
# catalogue names and evidence independently of these display abbreviations.
NODE_LABELS = {
    "V01": ("Connectors", "Подключения"),
    "V02": ("Datasets", "Наборы данных"),
    "V03": ("Pipelines", "Конвейеры"),
    "V04": ("Metadata", "Метаданные"),
    "V05": ("Indexing", "Индексация"),
    "V06": ("Object queries", "Запросы"),
    "V07": ("Object actions", "Действия"),
    "V08": ("Streams", "Потоки"),
    "V09": ("Compute", "Вычисления"),
    "V10": ("Assistant", "Ассистент"),
    "V11": ("Context", "Контекст"),
    "V12": ("Tools", "Инструменты"),
    "V13": ("Automation", "Автоматизация"),
    "V14": ("Federated identity", "Федерация ID"),
    "V15": ("Authorization", "Авторизация"),
    "V16": ("Lineage", "Происхождение"),
    "V17": ("Retention", "Хранение"),
    "V18": ("Release", "Выпуск"),
    "V19": ("Apollo", "Apollo"),
    "V20": ("Peering", "Связь онтологий"),
    "V21": ("Offline", "Офлайн"),
    "V22": ("Backend generation", "Версия бэкенда"),
    "V23": ("Evaluation", "Оценка"),
    "V24": ("Transport APIs", "Транспортные API"),
    "V25": ("Object identity", "ID объектов"),
    "V26": ("Model assets", "Ресурсы моделей"),
    "V27": ("Dev tooling", "Инструменты разработки"),
    "V28": ("Resource catalogue", "Каталог ресурсов"),
    "A01": ("Inventory reader", "Оператор запасов"),
    "A02": ("Maintainer", "Разработчик"),
    "A03": ("Environment", "Среда"),
    "A04": ("Peer", "Участник обмена"),
}
TYPES = {
    "DOCUMENTED_CONTRACT": ("D", "Description", "Описание"),
    "BOUNDED_RECONSTRUCTION": ("H", "Hypothesis", "Гипотеза"),
    "ILLUSTRATIVE": ("I", "Illustration", "Иллюстрация"),
    "UNKNOWN": ("U", "Unknown", "Неизвестно"),
}


def _load(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))


def _check(condition, detail):
    if not condition:
        raise ValueError(f"Native atlas drift: {detail}")


def _mermaid(source, title, description):
    # Mermaid's native accessibility metadata, with direct Markdown equivalents.
    first, body = source.strip().split("\n", 1)
    return "```mermaid\n" + first + "\n    accTitle: " + title + "\n    accDescr: " + description + "\n" + body + "\n```"


def diagram_sections(ru: bool, root: Path | None = None) -> dict[str, str]:
    """Project native diagrams; fail rather than silently hide a registry change."""
    root = Path(root) if root is not None else ROOT
    def tr(en, rus):
        return rus if ru else en

    system = _load(root, "reconstruction/system/system_map.json")
    relations = _load(root, "reconstruction/system/interface_matrix.json")["interfaces"]
    components = system["components"]
    groups = system["groups"]
    group_counts = Counter(c["group"] for c in components)
    _check(set(GROUPS) == {g["id"] for g in groups} == set(group_counts), "group IDs")
    _check({c["id"] for c in components} == {f"V{i:02}" for i in range(1, 29)}, "component coverage")
    _check({a["id"] for a in system["actors"]} == {f"A{i:02}" for i in range(1, 5)}, "illustrative endpoint coverage")
    _check({i["id"] for i in relations} == {f"I{i:02}" for i in range(1, 37)}, "interface coverage")
    _check(len(components) == len({c["id"] for c in components}) == system["counts"]["components"], "unique components")
    _check(len(groups) == len(group_counts) == system["counts"]["groups"], "unique groups")
    _check(len(relations) == len({i["id"] for i in relations}) == system["counts"]["interfaces"], "unique relations")
    endpoints = {c["id"] for c in components} | {a["id"] for a in system["actors"]}
    _check(all(i["source"] in endpoints and i["target"] in endpoints for i in relations), "unknown interface endpoint")
    counts = Counter(i["type"] for i in relations)
    _check(set(counts) == set(TYPES), "relation classification")
    _check(all(i["evidence"] and all(e["review_state"] in
        {"PUBLISHED_CONTRACT_OBSERVED", "PROPOSED_SOURCE_OBSERVATION"} for e in i["evidence"])
        for i in relations), "review classification")

    # Group membership only: no dependency or deployment arrows.
    root_label = tr(f"{len(components)} capabilities", f"{len(components)} функций")
    taxonomy = ["flowchart TB", f'    Atlas["{root_label}"]']
    for group in groups:
        gid = group["id"]
        label = tr(*GROUPS[gid]).replace("&", "and" if not ru else "и")
        taxonomy.append(f'    Atlas --> {gid}["{gid} · {group_counts[gid]}<br/>{label}"]')
    group_rows = []
    for group in groups:
        gid = group["id"]
        ids = ", ".join(sorted(c["id"] for c in components if c["group"] == gid))
        product = tr(group['product_scope'], 'Сквозная область' if group['product_scope'] == 'Cross-cutting' else group['product_scope'])
        group_rows.append(f"| {gid} · {tr(*GROUPS[gid])} | {product} | {ids} |")

    def reviewed(i):
        return sum(e["review_state"] == "PUBLISHED_CONTRACT_OBSERVED" for e in i["evidence"])

    # One row per edge, duplicates in endpoints kept intentionally (different contracts).
    # All source/target identifiers and observation counts derive from the frozen matrix.
    # The table is the legible, exact-text alternative to the dense full graph.
    peering_scope = {
        "I24": tr("Source data, one-way under support conditions", "Исходные данные, одно направление при условиях поддержки"),
        "I25": tr("Outgoing action data, configured; eventual consistency", "Исходящие данные действий; при настройке, итоговая согласованность"),
        "I26": tr("Incoming action data only if bidirectional configured", "Входящие данные действий только при двунаправленной настройке"),
    }
    rows = []
    for i in sorted(relations, key=lambda x: x["id"]):
        short = TYPES[i["type"]][0]
        rows.append(f"| {i['id']} | {i['source']} → {i['target']} | {short} | {reviewed(i)}/{len(i['evidence'])} | {peering_scope.get(i['id'], '—')} |")
    # Native complete graph (optional expansion). The grouped layout is a
    # classification, not a physical boundary. Every relation is emitted once,
    # including the two different scopes with the same V20 -> A04 direction.
    _check(set(NODE_LABELS) == endpoints, "full-map labels")
    full_graph = ["flowchart TB"]
    for group in groups:
        gid = group["id"]
        group_title = tr(*GROUPS[gid]).replace("&", "and" if not ru else "и")
        full_graph.append(f'    subgraph {gid}["{gid} · {group_title}"]')
        for c in sorted((c for c in components if c["group"] == gid), key=lambda x: x["id"]):
            cid = c["id"]
            full_graph.append(f'        {cid}["{cid}<br/>{tr(*NODE_LABELS[cid])}"]')
        full_graph.append("    end")
    for a in sorted(system["actors"], key=lambda x: x["id"]):
        aid = a["id"]
        full_graph.append(f'    {aid}(["{aid}<br/>{tr(*NODE_LABELS[aid])}"])')
    for i in sorted(relations, key=lambda x: x["id"]):
        label = f"{i['id']} {TYPES[i['type']][0]}"
        arrow = "-->" if i["type"] == "DOCUMENTED_CONTRACT" else "-.->"
        full_graph.append(f"    {i['source']} {arrow}|{label}| {i['target']}")
    relation_doc = "docs/atlas-v2/relations" + (".ru" if ru else "") + ".md"
    # Exact edge partition, one group per source capability; actor sources use
    # their target group. Duplicated *nodes* across views are endpoint context.
    component_group = {c["id"]: c["group"] for c in components}
    group_blocks = []
    split_ids = []
    for gid in GROUPS:
        subset = sorted([i for i in relations if
            component_group.get(i["source"], component_group.get(i["target"])) == gid],
            key=lambda i: i["id"])
        split_ids.extend(i["id"] for i in subset)
        lines = ["flowchart TB"]
        relevant = {c["id"] for c in components if c["group"] == gid} | {
            x for i in subset for x in (i["source"], i["target"])}
        for cid in sorted(relevant):
            node = f'{cid}["{cid}<br/>{tr(*NODE_LABELS[cid])}"]'
            lines.append("    " + node)
        for i in subset:
            label = f"{i['id']} {TYPES[i['type']][0]}"
            arrow = "-->" if i["type"] == "DOCUMENTED_CONTRACT" else "-.->"
            lines.append(f"    {i['source']} {arrow}|{label}| {i['target']}")
        group_title = f"{gid} · {tr(*GROUPS[gid])}"
        desc = tr(f"{len(subset)} logical links belonging to this source group. External endpoints provide context only.",
                  f"{len(subset)} логических связей этой группы источников. Внешние узлы даны только для контекста.")
        group_blocks.append(f"<details>\n<summary>{group_title} · {len(subset)} {tr('links','связей')}</summary>\n\n" +
            _mermaid("\n".join(lines), group_title, desc) + "\n\n</details>")
    _check(len(split_ids)==len(set(split_ids))==36 and set(split_ids)=={i["id"] for i in relations}, "group edge partition")
    vector_base = "docs/editorial/architecture/"
    suffix = "-ru" if ru else ""
    vectors = tr("Full-size vectors", "Полноразмерные схемы") + ": " + (
        f"[{tr('capabilities / light','возможности / светлая')}]({vector_base}public-landscape{suffix}.svg) · "
        f"[{tr('dark','тёмная')}]({vector_base}public-landscape{suffix}-dark.svg) · "
        f"[{tr('relation index / light','реестр связей / светлая')}]({vector_base}interface-index{suffix}.svg) · "
        f"[{tr('dark','тёмная')}]({vector_base}interface-index{suffix}-dark.svg) · "
        f"[{tr('text transcript','текстовый реестр')}]({relation_doc})")
    split = tr("Inspect six smaller maps. Each relation belongs to its source group; actor sources use the target group. Repeated endpoint nodes are context, not duplicates or extra capabilities. The exact table below covers all 36 relations.",
               "Рассмотрите шесть меньших карт. Каждая связь отнесена к группе исходного узла, а для внешнего участника — к группе целевого. Повтор узлов даёт контекст, а не новые функции. Точная таблица ниже охватывает все 36 связей.")

    overview = "\n\n".join([
        "### " + tr("An inventory, not a deployment diagram", "Инвентаризация, не схема развёртывания"),
        tr("The arrows below mean **belongs to the catalogue**, not a service call or dependency. The six groups are research classifications of public capabilities. The four illustrative participants in the relation register (A01–A04) are not additional product capabilities.",
           "Стрелки ниже означают **принадлежность к каталогу**, а не вызов сервиса или зависимость. Шесть групп — исследовательская классификация публичных функций. Четыре условных участника в реестре связей (A01–A04) не являются дополнительными функциями продукта."),
        _mermaid("\n".join(taxonomy), tr("Public capability groups","Группы публичных возможностей"), tr("28 capabilities in six research groups, no deployment edges.","28 функций в шести исследовательских группах; не схема развёртывания.")),
        "<details>\n<summary>"+tr("Catalogue IDs and product scope","Идентификаторы каталога и области продукта")+"</summary>\n\n"+
        "\n".join([tr("| Group | Product scope | Catalogue IDs |", "| Группа | Область продукта | ID каталога |"),
                    "| --- | --- | --- |", *group_rows])+"\n\n</details>",
        tr("The relation type describes its scope and evidentiary kind, not a scalar confidence rating, independently of whether documents were reviewed. In particular, even a reviewed contextual observation cannot establish an unknown bridge or hidden mechanism.",
           "Тип связи показывает область и характер свидетельств, а не числовую меру уверенности, независимо от статуса проверки документов. В частности, даже сверенное контекстное наблюдение не устанавливает неизвестный интерфейс или скрытый механизм."),
        tr("Legend: **D** documented description · **H** bounded hypothesis · **I** illustration · **U** unknown. The reviewed/pending totals are in the earlier relationship table.",
           "Обозначения: **D** документальное описание · **H** ограниченная гипотеза · **I** иллюстрация · **U** неизвестное. Числа сверенных и предложенных наблюдений указаны в предыдущей таблице."),
        vectors,
        split,
        *group_blocks,
        "<details>\n<summary>" + tr("Full native map · 28 capabilities, 4 actors, 36 relations", "Полная схема Mermaid · 28 функций, 4 участника, 36 связей") + "</summary>\n\n" +
        tr("Node abbreviations resolve against the [component catalogue](reconstruction/system/component_catalog.md); A01–A04 are illustrative endpoints outside the six product-capability groups. Solid arrows denote D; dotted arrows carry H, I or U labels, as on the register below. Direction is logical, not an observed physical call. I24 is one-way source data. I25 is configured outgoing action data, I26 is incoming action data only if bidirectional action peering is configured. For the dense graph use the six smaller maps, full-size vectors or exact-text register.",
           "Короткие имена узлов расшифровывает [каталог компонентов](reconstruction/system/component_catalog.md); A01–A04 — условные участники вне шести групп функций продукта. Сплошные стрелки — D; пунктирные имеют метки H, I или U, как в реестре ниже. Направление логическое, не наблюдаемый физический вызов. I24 — однонаправленные исходные данные. I25 — исходящие данные действий при настройке, I26 — входящие только при двунаправленной настройке. Для плотного графа используйте шесть малых карт, полноразмерные схемы или текстовый реестр.") + "\n\n" +
        _mermaid("\n".join(full_graph), tr("Complete public relation catalogue","Полный публичный реестр связей"), tr("28 capabilities, 4 illustrative endpoints and 36 typed logical relationships. Text transcript is linked above.","28 функций, 4 условных участника и 36 типизированных логических связей. Текстовый реестр по ссылке выше.")) + "\n\n</details>",
        "<details>\n<summary>" + tr("All 36 logical relations: endpoints and evidence status", "Все 36 логических связей: направление и статус свидетельств") + "</summary>\n\n" +
        tr("D/H/I/U match the classification above. Review counts refer only to the observations referenced by each relation (reviewed/total), not independent sources or implementation guarantees. A01–A04 are fictional or illustrative external participants; I24 and I25 intentionally share endpoints but describe different scopes. The scope column explicitly distinguishes all three peering rows; eventual consistency applies to action-data synchronization, not global transactions.",
           "D/H/I/U соответствуют типам выше. Числа проверки относятся только к наблюдениям в ссылках данной связи (сверено/всего), а не к независимым источникам или гарантиям реализации. A01–A04 — вымышленные или условные внешние участники; I24 и I25 имеют совпадающее направление, но разные области применимости. Последний столбец различает три строки обмена; итоговая согласованность относится к данным действий, а не ко всем транзакциям.") + "\n\n" +
        "\n".join([tr("| ID | Logical direction | Type | Reviewed/total | Distinct scope |", "| ID | Логическое направление | Тип | Сверено/всего | Особая область |"),
                   "| --- | --- | --- | ---: | --- |", *rows]) + "\n\n" +
        tr("See the full [relation atlas]", "Подробный [атлас связей]") + f"({relation_doc})" + tr(" for scope, observations and source links.\n\n</details>", " содержит области применимости, наблюдения и ссылки на источники.\n\n</details>"),
        tr("Source: [28-capability registry](reconstruction/system/system_map.json) · [Component catalogue](reconstruction/system/component_catalog.md) · [Interface data](reconstruction/system/interface_matrix.json) · [Reconstruction boundary](reconstruction/system/reference_design_boundary.md).",
           "Основание: [реестр 28 функций](reconstruction/system/system_map.json) · [Каталог компонентов](reconstruction/system/component_catalog.md) · [Данные интерфейсов](reconstruction/system/interface_matrix.json) · [Граница реконструкции](reconstruction/system/reference_design_boundary.md).")
    ])

    state = _load(root, "docs/agent-lifecycle/agent_states.json")
    steps = _load(root, "docs/reader-paths/scenario_trace.json")["steps"]
    positive = {x["id"]: (x["from_state"], x["to_state"]) for x in state["transitions"]}
    negative = {(x["id"], x["from_state"], x["to_state"]) for x in state["negative_transitions"]}
    _check(list(positive) == [s["id"] for s in steps] == [f"T{i:02}" for i in range(1, 19)], "demo transition IDs")
    _check(state["limits"]["receipt_status_probes_max"] == 2 and state["limits"]["mock_redispatch_max"] == 0, "demo receipt limits")

    # These are actual transitions from the local specification. A selection,
    # not a claim that the diagram includes all 30 states or all failure rules.
    state_edges = [
        ("T14", "PROPOSAL_READY", "APPROVED", "Approved", "Согласовано"),
        ("NEG_DENY_REVIEW", "PROPOSAL_READY", "DENIED", "Review denied", "Отказ"),
        ("NEG_STALE_APPROVAL", "APPROVED", "STALE_DATA", "Stale approval", "Устаревшее согласие"),
        ("T15", "APPROVED", "MOCK_INTENT_COMMITTED", "Record intent", "Фиксация намерения"),
        ("T16", "MOCK_INTENT_COMMITTED", "MOCK_RECEIPT_CONFIRMED", "Visible receipt", "Видимое подтверждение"),
        ("NEG_LOST_RECEIPT", "MOCK_INTENT_COMMITTED", "RECEIPT_UNKNOWN", "Reply missing", "Ответ потерян"),
        ("NEG_ABORT_AFTER_COMMIT", "RECEIPT_UNKNOWN", "UNKNOWN_RECEIPT", "Interrupted", "Остановка"),
        ("RECONCILE_START", "RECEIPT_UNKNOWN", "RECONCILING", "Lookup only", "Только сверка"),
        ("RECONCILE_PROBE_UNKNOWN", "RECONCILING", "RECONCILING", "Bounded probe", "Ограниченная сверка"),
        ("RECONCILE_CONFIRMED", "RECONCILING", "MOCK_RECEIPT_CONFIRMED", "Matching receipt", "Найдено подтверждение"),
        ("NEG_RECONCILE_DENIED", "RECONCILING", "UNKNOWN_RECEIPT", "Lookup denied", "Сверка запрещена"),
        ("NEG_RECONCILE_EXHAUSTED", "RECONCILING", "UNKNOWN_RECEIPT", "Probe limit reached", "Исчерпан лимит"),
        ("T17", "MOCK_RECEIPT_CONFIRMED", "EVALUATED", "Compare prediction", "Сравнение с прогнозом"),
        ("NEG_KNOWLEDGE_DENIED", "EVALUATED", "DENIED", "Access revoked", "Доступ отозван"),
        ("T18", "EVALUATED", "COMPLETED", "Local conclusion", "Локальный вывод"),
    ]
    for eid, src, dst, _, _ in state_edges:
        _check(positive.get(eid) == (src, dst) or (eid, src, dst) in negative, f"transition {eid}")
    state_labels = {
        "PROPOSAL_READY": ("Proposal", "Предложение"),
        "APPROVED": ("Approved", "Согласовано"),
        "STALE_DATA": ("STALE DATA", "Данные устарели"),
        "MOCK_INTENT_COMMITTED": ("Mock intent", "Условное намерение"),
        "MOCK_RECEIPT_CONFIRMED": ("Mock receipt", "Условное подтверждение"),
        "RECEIPT_UNKNOWN": ("Receipt missing", "Ответ потерян"),
        "RECONCILING": ("Status lookup", "Сверка статуса"),
        "EVALUATED": ("Evaluated", "Оценено"),
        "DENIED": ("DENIED", "Отказ"),
        "UNKNOWN_RECEIPT": ("UNKNOWN RECEIPT", "Подтверждение неизвестно"),
        "COMPLETED": ("COMPLETED", "Завершено"),
    }
    state_lines = ["stateDiagram-v2"]
    for sid, (en, rus) in state_labels.items():
        state_lines.append(f'    state "{tr(en, rus)}" as {sid}')
    for eid, src, dst, en, rus in state_edges:
        label = (eid + " · " if eid.startswith("T") else "") + tr(en, rus)
        state_lines.append(f"    {src} --> {dst}: {label}")

    # Keep participant labels short enough for a narrow screen. Group the 18
    # pedagogical transition IDs; T06–T09 are logical steps, no LLM/ontology.
    sequence = [
        "sequenceDiagram",
        "    participant R as " + tr("Reader", "Читатель"),
        "    participant A as " + tr("Demo", "Демо"),
        "    participant V as " + tr("Review", "Контроль"),
        "    participant M as " + tr("Mock log", "Макет журнала"),
        "    R->>A: T01 " + tr("stock risk?", "риск дефицита?"),
        "    A->>A: " + tr("T02–T05 scope, read, versions, validate", "T02–T05 доступ, чтение, версии, проверка"),
        "    alt " + tr("Read forbidden or invalid inputs", "Доступ запрещён или входы неверны"),
        "        A-->>R: " + tr("Stop before any mock effect", "Остановка до условного эффекта"),
        "    else " + tr("Valid scoped fixture", "Допустимый набор данных"),
        "        A->>A: " + tr("T06–T09 link, view, query, context", "T06–T09 связи, вид, запрос, контекст"),
        "        A->>A: " + tr("T10–T13 compare plans", "T10–T13 сравнить планы"),
        "        A->>V: " + tr("Exact proposal and snapshot", "Предложение и точный снимок"),
        "        alt " + tr("Denied or stale review", "Отказ или устаревшее согласие"),
        "            V-->>A: " + tr("Stop", "Остановка"),
        "            A-->>R: " + tr("No dispatch", "Нет отправки"),
        "        else " + tr("T14 approval and current guards", "T14 согласие и актуальные проверки"),
        "            V-->>A: " + tr("Allow scoped proposal", "Разрешено точное предложение"),
        "            A->>M: T15 " + tr("record scoped intent", "фиксация намерения"),
        "            M->>M: " + tr("Apply mock effect at most once per matching key in this run", "Один условный эффект на совпавший ключ в запуске"),
        "            alt " + tr("Reply missing", "Ответ потерян"),
        "                M-->>A: " + tr("Receipt not visible", "Подтверждение не видно"),
        "                loop " + tr("At most 2 permitted status probes", "Не более 2 разрешённых сверок"),
        "                    A->>M: " + tr("Lookup only, no reapply", "Только сверка, без повтора действия"),
        "                    M-->>A: " + tr("Receipt or unknown", "Подтверждение или неизвестно"),
        "                end",
        "            else " + tr("Visible reply", "Ответ виден"),
        "                M-->>A: " + tr("Mock receipt", "Условное подтверждение"),
        "            end",
        "            alt " + tr("Visible T16 or reconciled receipt", "Видимое T16 или сверенное подтверждение"),
        "                A->>A: T17 " + tr("compare result", "сравнить результат"),
        "                alt " + tr("Current access permits local knowledge", "Текущий доступ допускает локальный вывод"),
        "                    A-->>R: T18 " + tr("retain local conclusion only", "сохранён только локальный вывод"),
        "                else " + tr("Access revoked or inadmissible label", "Отозван доступ или недопустима метка"),
        "                    A-->>R: " + tr("No knowledge append", "Нет записи вывода"),
        "                end",
        "            else " + tr("Receipt unresolved", "Исход не подтверждён"),
        "                A-->>R: UNKNOWN_RECEIPT",
        "            end",
        "        end",
        "    end",
    ]
    lifecycle = "\n\n".join([
        "### " + tr("Native sequence: one fictional delivery decision", "Последовательность: одно условное решение о поставке"),
        tr("This is a compact projection of the historical 18 labelled transitions, not a log of Palantir runtime calls. The normal-path IDs remain in v2; new failure guards are described separately. T06–T09 are explanatory stages: no actual ontology engine, LLM or supplier. The normal visible-receipt path has T16; the recovery path instead records RECONCILE_CONFIRMED. All reviews, data, requests and receipts are local synthetic artifacts.",
           "Это компактное представление исторических 18 переходов, а не журнал вызовов Palantir. ID штатного пути сохранены в v2; новые условия отказа описаны отдельно. T06–T09 — пояснительные этапы: реальные движок онтологии, LLM и поставщик не задействованы. При видимом ответе выполняется T16; при восстановлении вместо него записывается RECONCILE_CONFIRMED. Все согласования, данные, запросы и подтверждения условны и локальны."),
        _mermaid("\n".join(sequence), tr("Historical synthetic decision sequence","Историческая условная последовательность решений"), tr("Eighteen transition IDs for a fictional local delivery; failure branches in active v2 are linked separately.","Восемнадцать ID переходов вымышленной поставки; новые ветви отказа действующей v2 указаны отдельно.")),
        "### " + tr("State graph: authorization and uncertain receipt", "Автомат состояний: разрешение и неизвестный ответ"),
        tr("Selected transitions from the frozen historical state table. Active v2 adds a mismatched-receipt stop to UNKNOWN_RECEIPT; see the linked guard overlay. They show why a missing response must not be interpreted as a failed operation. A status lookup is not another execution. A post-commit interruption may stop immediately without any probe; denied or exhausted lookup leaves UNKNOWN_RECEIPT. The full 30-state specification contains other branches excluded here for legibility.",
           "Выбранные переходы зафиксированной исторической таблицы состояний. Действующая v2 добавляет остановку при несовпадении подтверждения с исходом UNKNOWN_RECEIPT; см. дополнительные условия. Они показывают, почему отсутствие ответа не следует считать неудачным исполнением. Сверка статуса не равна повторному исполнению. После фиксации намерения остановка может не включать ни одной сверки; запрещённая или исчерпанная сверка оставляет UNKNOWN_RECEIPT. Для читаемости другие ветви полной спецификации из 30 состояний здесь опущены."),
        _mermaid("\n".join(state_lines), tr("Historical receipt state graph","Исторический автомат подтверждения"), tr("A missing receipt is not a failed operation. Active v2 adds a mismatch stop.","Потерянное подтверждение не равно сбою операции. В действующей v2 добавлена остановка при несовпадении.")),
        tr("Source: [Full 18-step trace](docs/reader-paths/scenario_trace.json) · [State table and exact guards](docs/agent-lifecycle/agent_states.json) · [Historical subset and limitations](docs/agent-lifecycle/executable_subset.json) · [Active v2 guard overlay](docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Historical mock acceptance cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json). No external exactly-once or durability guarantee.",
           "Основание: [полная 18-шаговая трасса](docs/reader-paths/scenario_trace.json) · [Таблица состояний и точные условия](docs/agent-lifecycle/agent_states.json) · [Историческое подмножество и ограничения](docs/agent-lifecycle/executable_subset.json) · [Дополнительные условия действующей v2](docs/agent-lifecycle/scenario_simulator/v2_guards.json) · [Исторические сценарии приёмки](docs/agent-lifecycle/scenario_tests/acceptance_result.json). Нет гарантий внешнего однократного исполнения или долговечности.")
    ])

    # Functional path of the original normative design; not a mapping of the
    # source inventory. Separate logical owners, not deployment services.
    design_lines = [
        "flowchart TB",
        f'    O["{tr("Observe · evidence and versions", "Наблюдать · свидетельства и версии")}"]',
        f'    C["{tr("Scoped context snapshot", "Снимок контекста с правами")}"]',
        f'    L["{tr("External model · reasoning only", "Внешняя модель · только анализ")}"]',
        f'    P["{tr("Propose · candidate options", "Предложить · допустимые варианты")}"]',
        '    G{"' + tr("Authority and resource gates", "Права и бюджет") + '"}',
        f'    S["{tr("Stop or clarify", "Остановить или уточнить")}"]',
        f'    I["{tr("Owner commits intent", "Владелец фиксирует намерение")}"]',
        f'    X["{tr("Authorized dispatch", "Разрешённое исполнение")}"]',
        '    V{"' + tr("Outcome established?", "Исход установлен?") + '"}',
        f'    U["{tr("Reconcile or preserve unknown", "Сверить или сохранить неизвестность")}"]',
        f'    E["{tr("Independent evaluation", "Независимая оценка")}"]',
        f'    A["{tr("Scoped admissible knowledge", "Допустимое знание в пределах прав")}"]',
        "    O --> C", "    C --> P", "    C -.-> L", "    L -.-> P", "    P --> G",
        "    G -->|" + tr("Denied", "Отказ") + "| S",
        "    G -->|" + tr("Allowed", "Разрешено") + "| I",
        "    I --> X", "    X --> V",
        "    V -->|" + tr("Unknown", "Неизвестно") + "| U",
        "    U -.->|" + tr("Matching observation", "Подходящее наблюдение") + "| V",
        "    V -->|" + tr("Established", "Установлен") + "| E",
        "    E -->|" + tr("Policy admits", "Допуск политикой") + "| A",
        "    A -.->|" + tr("Future scoped read", "Будущее чтение с правами") + "| C",
    ]
    design = "\n\n".join([
        "### " + tr("Proposed PALPATINE decision and evidence loop", "Проект PALPATINE: контур решений и свидетельств"),
        tr("**OWN_DESIGN — normative proposal, not a production runtime.** The functional blocks are responsibilities, not processes or physical services. Dashed edges here are optional reasoning, reconciliation or future read paths; they never grant authority. The model proposes, but only the designated owner can commit a consequential change. A verified outcome still needs policy-bound admission before reuse.",
           "**OWN_DESIGN — нормативный проект, не промышленная реализация.** Блоки описывают ответственность, а не процессы или физические сервисы. Пунктир здесь — необязательные пути рассуждения, сверки или будущего чтения; они не дают полномочий. Модель предлагает, но только назначенный владелец может зафиксировать значимое изменение. Даже установленный исход проходит проверку допуска перед повторным использованием."),
        _mermaid("\n".join(design_lines), tr("Proposed decision loop","Проектный контур решения"), tr("Normative proposal: observe, propose, authorize, establish outcome, evaluate and admit scoped knowledge.","Нормативный проект: наблюдение, предложение, разрешение, установление исхода, оценка и допуск знания.")),
        tr("Design basis: [Architecture](ARCHITECTURE.md) · [Canonical ownership](architecture/core/canonical-state-ownership.md) · [Trust boundaries](architecture/core/trust-boundaries.md) · [Resource budget ledger](architecture/control/resource-budget-ledger.md) · [Functions and Actions](architecture/execution/functions-actions.md) · [Evaluation and feedback](architecture/assurance/feedback-loops.md). See the [normative separation](reconstruction/system/reference_design_boundary.md) and [historical local executable boundary](docs/agent-lifecycle/executable_subset.json) and [active v2 guards](docs/agent-lifecycle/scenario_simulator/v2_guards.json).",
           "Основание проекта: [Архитектура](ARCHITECTURE.md) · [Владение состоянием](architecture/core/canonical-state-ownership.md) · [Границы доверия](architecture/core/trust-boundaries.md) · [Реестр бюджета](architecture/control/resource-budget-ledger.md) · [Функции и действия](architecture/execution/functions-actions.md) · [Оценка и обратная связь](architecture/assurance/feedback-loops.md). См. [разделение нормативных областей](reconstruction/system/reference_design_boundary.md) и [исторические границы локального исполнения](docs/agent-lifecycle/executable_subset.json) и [условия действующей v2](docs/agent-lifecycle/scenario_simulator/v2_guards.json).")
    ])
    return {"overview": overview, "lifecycle": lifecycle, "design": design}


if __name__ == "__main__":
    sections = [diagram_sections(ru) for ru in (False, True)]
    for section in sections:
        assert set(section) == {"overview", "lifecycle", "design"}
        assert sum(part.count("```mermaid") for part in section.values()) == 11
        assert sum(part.count("```") for part in section.values()) == 22
        assert all(f"| I{i:02} |" in section["overview"] for i in range(1, 37))
        full = next(b for b in re.findall(r"```mermaid\n(.*?)\n```", section["overview"], re.S) if "subgraph" in b)
        data = _load(ROOT, "reconstruction/system/interface_matrix.json")["interfaces"]
        declared = set(re.findall(r"^\s*([VA]\d{2})[\[(]", full, re.M))
        assert declared == {f"V{i:02}" for i in range(1,29)} | {f"A{i:02}" for i in range(1,5)}
        assert re.findall(r"^\s*subgraph (G\d{2})\[", full, re.M) == list(GROUPS)
        drawn = re.findall(r"^\s*([VA]\d{2}) (?:-->|-\.->)\|(I\d{2}) ([DHIU])\| ([VA]\d{2})$", full, re.M)
        assert drawn == [(i["source"], i["id"], TYPES[i["type"]][0], i["target"]) for i in sorted(data,key=lambda x:x["id"])]
    print(json.dumps({"status":"PASS","native_diagram_blocks":22,"languages":2,"map_components":28,"map_groups":6,"illustrative_participants":4,"map_interfaces":36,"exact_relation_rows":36,"selected_state_table_transitions":15,"scope":"deterministic source projection, not evidence of vendor runtime or hosted Mermaid rendering"}))
