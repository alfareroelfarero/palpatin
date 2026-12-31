#!/usr/bin/env python3
"""Project the public interface matrix and observation register into GitHub Markdown."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from generate_readme_architecture import actors, edges, labels
from generate_readme_explainer import SVG

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/atlas-v2'
CHECKED = 'PUBLISHED_CONTRACT_OBSERVED'
PENDING = 'PROPOSED_SOURCE_OBSERVATION'
KINDS = {
    'DOCUMENT_DESCRIPTION_ONLY': ('Description', 'Описание'),
    'HYPOTHESIS': ('Hypothesis', 'Гипотеза'),
    'ILLUSTRATIVE_ONLY': ('Illustration', 'Иллюстрация'),
    'UNKNOWN': ('Unknown', 'Неизвестно'),
}
EXTERNAL = {
    'A01': ('Inventory operator', 'Специалист по запасам'),
    'A02': ('Maintainer', 'Разработчик'),
    'A03': ('Managed environment', 'Управляемая среда'),
    'A04': ('Peer enrollment', 'Подключение участника'),
}


def checked(row):
    return any(e['review_state'] == CHECKED for e in row['evidence'])


def audit():
    records = json.loads((ROOT/'evidence/observations.json').read_text(encoding='utf-8'))['observations']
    obs = {o['id']: o for o in records}
    if set(actors) != set(EXTERNAL) or set(edges) != {f'I{i:02}' for i in range(1,37)}:
        raise ValueError('Review actor names and coverage')
    counts = Counter()
    for key, row in edges.items():
        if not row['evidence'] or row['status'] not in KINDS:
            raise ValueError(key)
        for ref in row['evidence']:
            o = obs[ref['observation_id']]
            if (o['status'] not in (CHECKED, PENDING) or o['status'] != ref['review_state']
                    or o['source_id'] != ref['source_id']):
                raise ValueError((key, ref['observation_id']))
        counts[row['status'], checked(row)] += 1
    for key, a, b, kind in [('I08','V06','V10','HYPOTHESIS'),
                            ('I10','V10','V12','DOCUMENT_DESCRIPTION_ONLY')]:
        row = edges[key]
        refs = {(e['observation_id'], e['review_state']) for e in row['evidence']}
        if (row['source'],row['target'],row['status']) != (a,b,kind) or refs != {
                ('O-003',CHECKED),('O-063',PENDING)}:
            raise ValueError('Review cover example')
    if [counts[k, flag] for k in KINDS for flag in (True, False)] != [6,12,7,5,2,3,1,0]:
        raise ValueError('Review published totals in both READMEs')


def plate(ru, dark):
    def t(en, rus):
        return rus if ru else en
    title = t('What can an AIP assistant do?', 'Что умеет ассистент AIP?')
    desc = t('I08 is a hypothesis. I10 describes a configurable tool call.',
             'I08 — гипотеза. I10 описывает вызов настроенного инструмента.')
    s = SVG(386, dark, title, desc)
    s.text(40,46,'PALPATINE    /    '+t('PUBLIC INTERFACES','ПУБЛИЧНЫЕ ИНТЕРФЕЙСЫ'),21,s.muted,700)
    s.text(40,100,title,42,s.fg,700)
    for x, key, name in [(40,'V06',t('Object query','Запрос объектов')),
                         (468,'V10',t('AIP assistant','Ассистент AIP')),
                         (896,'V12',t('Tool','Инструмент'))]:
        s.rect(x,143,264,112)
        s.text(x+132,181,key,22,s.muted,700,'middle')
        s.text(x+132,222,name,28,s.fg,700,'middle')
    for x, key, color, label in [(304,'I08',s.amber,t('Hypothesis','Гипотеза')),
                                 (732,'I10',s.blue,t('Description','Описание'))]:
        s.text(x+82,176,key,26,color,700,'middle')
        s.path(f'M{x+5} 199h151',color,4,'7 10' if key=='I08' else None)
        s.path(f'M{x+143} 188l14 11-14 11',color,4)
        s.text(x+82,235,label,22,color,700,'middle')
    s.path('M40 298H1160',s.rule,1)
    s.text(40,349,t('Shared observations','Общие наблюдения'),25,s.fg,700)
    s.text(426,349,t('O-003  /  reviewed','O-003  /  сверено'),25,s.green,700)
    s.text(770,349,t('O-063  /  pending review','O-063  /  ждёт проверки'),25,s.muted,700)
    return s.finish()


def guide(ru):
    def t(en, rus):
        return rus if ru else en
    def name(key):
        return key + ' · ' + (labels if key in labels else EXTERNAL)[key][ru]
    def links(row, state):
        ids = [e['observation_id'] for e in row['evidence'] if e['review_state']==state]
        return ', '.join(f'[{i}](../EVIDENCE_MAP.md#{i.lower()})' for i in ids) or '—'
    lines = [
        t('[PALPATINE](../../README.md) / [Русский](relations.ru.md)',
          '[PALPATINE](../../README.ru.md) / [English](relations.md)'), '',
        '# '+t('36 relationships and their evidence','36 связей и их основания'), '',
        t('**Can an assistant call a tool?** O-003 describes configured tools. That supports a description of I10. It leaves the exact route from object queries into the assistant’s context (I08) open. Both rows cite the same observations.',
          '**Может ли ассистент вызвать инструмент?** В O-003 упомянуты настроенные инструменты. Это основание для описания I10. Каким путём результат запроса к объектам попадает в контекст ассистента (I08), остаётся гипотезой. У обеих строк одни и те же ссылки.'), '',
        t('The section identifies the kind of relationship. The last two columns track review of individual observations. A reviewed document may only supply background, even for the unknown I22. Click an observation for its scope and source. Arrows denote logical direction. A01–A04 are illustrative participants.',
          'Заголовок раздела указывает статус связи. Два последних столбца показывают, какие наблюдения сверили с документами. Даже для неизвестной связи I22 есть проверенный контекст. Это ещё не подтверждает саму связь. Откройте номер наблюдения, чтобы увидеть источник и ограничения. Направление связи логическое. A01–A04 — условные участники.'), '',
        t('**Peering scope (I24–I26):** I24 is mapped source data V20 → A04 in one direction, under support conditions. I25 is configured outgoing action-data synchronization V20 → A04; I26 is incoming action data A04 → V20 only where bidirectional action peering is configured. Eventual consistency and acknowledgment retries apply to the described action-data contract; neither establishes global transaction semantics or a private conflict-resolution algorithm. See [O-005](../EVIDENCE_MAP.md#o-005).',
          '**Область обмена (I24–I26):** I24 — отображённые исходные данные V20 → A04 в одном направлении при соблюдении условий поддержки. I25 — исходящая настроенная синхронизация данных действий V20 → A04; I26 — входящие данные действий A04 → V20 только при настроенном двунаправленном обмене данными действий. Итоговая согласованность и повторы до подтверждения относятся к описанному контракту данных действий; они не устанавливают общие транзакционные гарантии или закрытый алгоритм разрешения конфликтов. См. [O-005](../EVIDENCE_MAP.md#o-005).'), '',
        t('| Classification | Total | At least one reviewed | All pending |','| Статус связи | Всего | Сверено хотя бы одно наблюдение | Все ожидают проверки |'),
        '|---|---:|---:|---:|']
    groups = []
    for k, titles in KINDS.items():
        rows = [r for r in edges.values() if r['status']==k]
        n = sum(map(checked,rows))
        title = titles[ru]
        lines.append(f'| [{title}](#{title.lower()}) | {len(rows)} | {n} | {len(rows)-n} |')
        groups.extend(['','## '+title,'',t('| ID | From | To | Reviewed | Pending |',
                                         '| ID | Откуда | Куда | Сверено | Ожидает проверки |'),
                       '|---|---|---|---|---|'])
        for r in rows:
            cells = [r['id'],name(r['source']),name(r['target']),links(r,CHECKED),links(r,PENDING)]
            groups.append('| '+' | '.join(cells)+' |')
    lines += groups + ['',t('[Payloads and failure cases](../../reconstruction/system/interface_matrix.md) · [Observation register](../../evidence/observations.json) · [Generator](../../scripts/research_guide.py)',
                            '[Данные и возможные сбои](../../reconstruction/system/interface_matrix.md) · [Реестр наблюдений](../../evidence/observations.json) · [Генератор](../../scripts/research_guide.py)'),'']
    return '\n'.join(lines).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    audit()
    files = {}
    for ru in (False,True):
        language = '.ru' if ru else ''
        page = (ROOT/('README'+language+'.md')).read_text(encoding='utf-8')
        projection = guide(ru)
        for line in projection.decode().splitlines():
            if line.startswith('| ['):
                label, totals = line.split(') | ', 1)
                expected = '| '+label.split('[')[1].split(']')[0]+' | '+totals
                if expected not in page.splitlines():
                    raise ValueError('Review README count row '+expected)
        files['relations'+language+'.md'] = projection
        for dark in (False,True):
            files['interfaces'+('-ru' if ru else '')+('-dark' if dark else '')+'.svg'] = plate(ru,dark)
    for key, value in files.items():
        path = OUT/key
        if args.write:
            path.write_bytes(value)
        if path.read_bytes()!=value:
            raise ValueError('Stale projection '+key)
    print(json.dumps({'status':'PASS','relationships':len(edges),'files':len(files)}))


if __name__ == '__main__':
    main()
