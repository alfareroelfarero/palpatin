"""Build the EN/RU decision map and model gallery from checked local records."""
import csv
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from generate_readme_explainer import SVG
from generate_readme_architecture import labels, edges, actors

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/atlas-v2'
REPLAY = json.loads((ROOT / 'evidence/model-replay-local.json').read_text(encoding='utf-8'))
ROWS = {x['name']: x['output'] for x in REPLAY['results']}

# Each stop combines a question, the governing contract and its source.
STOPS = [
 ('Intent','Запрос','Goal and scope','Цель и доступ','Who may ask this question, and for what purpose?','Кто вправе задать вопрос и с какой целью?','architecture/core/trust-boundaries.md'),
 ('Data','Данные','Records and time','Записи и время','Which version was available at the decision cutoff?','Какая версия была доступна на момент решения?','architecture/data/temporal-consistency.md'),
 ('Ontology','Онтология','Objects and links','Объекты и связи','Do two records refer to the same object? Keep identity separate from the current view.','Относятся ли две записи к одному объекту? Отделите его идентичность от текущего представления.','architecture/semantic/ontology-engine.md'),
 ('Context','Контекст','Permitted view','Доступный срез','Which objects can the agent read under the current policy?','Какие объекты агент может прочитать по действующим правилам?','architecture/intelligence/agent-runtime.md'),
 ('Plan','План','Compare options','Выбор варианта','What alternatives are admissible, and would another observation change the choice?','Какие варианты допустимы? Изменится ли выбор после ещё одного наблюдения?','architecture/intelligence/active-intelligence-planner.md'),
 ('Approval','Разрешение','Separate reviewer','Проверка прав','Who authorized this exact proposal? An expired approval blocks dispatch.','Кто одобрил именно это предложение? Просроченное разрешение останавливает отправку.','architecture/core/trust-boundaries.md'),
 ('Execution','Исполнение','Record intent','Запись намерения','Has the request been committed for dispatch? A recorded intent alone cannot confirm an effect.','Зафиксирована ли команда на отправку? Запись намерения ещё не подтверждает исполнение.','architecture/execution/state-machines.md'),
 ('Receipt','Проверка','Match the result','Сверка результата','Does the receipt match the request? A missing receipt calls for a status lookup. An unresolved outcome stays unknown.','Соответствует ли подтверждение запросу? Если оно потерялось, проверяем статус. Без ответа результат остаётся неизвестным.','docs/visual-atlas/agent.md#a05'),
 ('Evaluation','Оценка','Compare forecast','Сверка прогноза','How does the observed outcome compare with the prediction? Keep synthetic outcomes separate.','Совпал ли результат с прогнозом? Исходы имитации учитываются отдельно.','architecture/assurance/feedback-loops.md'),
 ('Memory','Память','Admit evidence','Допуск сведений','What may be retained for a future decision? The demo retains only a local conclusion in memory.','Что можно сохранить для следующего решения? В демо вывод живёт только в памяти текущего запуска.','architecture/data/execution-procedural-memory.md')]


def glyph(s, x, y, i, color):
    s.a.append(f'<g transform="translate({x} {y})">')
    for r, c, width in ((54, s.rule, 1), (45, color, 2)):
        s.a.append(f'<circle r="{r}" fill="{s.panel}" stroke="{c}" stroke-width="{width}"/>')
    shapes = [
        'M-21 -17H21V10H-2L-14 22V10H-21Z M-10 -5H10',
        'M-22 -14C-22 -25 22 -25 22 -14S-22 -3 -22 -14V14C-22 25 22 25 22 14V-14 M-22 0C-22 11 22 11 22 0',
        'M0 -17L-20 16H20Z M0 -17V3L-20 16M0 3L20 16',
        'M-10 -20H-22V20H-10 M10 -20H22V20H10 M-10 0H10M0 -10V10',
        'M-24 0H-8L7 -16H24M-8 0L7 16H24M14 -25L24 -16L14 -7',
        'M0 -23L21 -15V-1Q21 13 0 24Q-21 13 -21 -1V-15Z M-10 -1L-2 7L11 -7',
        'M-22 -21L1 0L-22 21M5 -21L28 0L5 21',
        'M-17 -23H17V22L9 17L0 22L-9 17L-17 22Z M-9 -4L-2 3L10 -10',
        'M-22 -1H-10L-3 -21L7 21L13 -1H24',
        'M-24 -10L0 -22L24 -10L0 2Z M-24 1L0 13L24 1 M-24 12L0 24L24 12']
    s.path(shapes[i],color,3.4)
    s.a.append('</g>')


def blueprint(lang,dark):
    def t(en,ru): return (en,ru)[lang]
    title=t('From intent to evidence','От запроса до проверенного результата')
    s=SVG(780,dark,title,t('Independent design. A verified receipt permits evaluation. Uncertainty blocks admission.','Собственный проект. Оценка требует подтверждения. Неизвестный результат не попадает в память.'))
    s.text(44,51,'PALPATINE    /    '+t('REFERENCE DESIGN','СОБСТВЕННАЯ АРХИТЕКТУРА'),21,s.blue,700)
    s.text(1156,51,t('SPECIFICATION','СПЕЦИФИКАЦИЯ'),20,s.muted,700,'end')
    s.text(44,111,title,43,s.fg,700)
    s.path('M44 142H1156',s.rule,1)
    # The upper rail is the read path. The lower rail runs right to left.
    s.path('M1104 225H1150Q1170 225 1170 245V467Q1170 487 1150 487H1120',s.amber,3)
    s.arrow(1120,487,1106,487,s.amber)
    for j in range(4):
        x=150+225*j
        s.arrow(x+55,225,x+168,225,s.blue)
        s.arrow(x+170,487,x+57,487,s.green if j!=3 else s.amber)
    s.path('M96 487H49V225H84',s.green,2.6,'6 7')
    s.arrow(78,225,95,225,s.green)
    for i,node in enumerate(STOPS):
        x=150+225*(i if i<5 else 9-i)
        y=225 if i<5 else 487
        c=s.blue if i<5 else s.amber if i<7 else s.green
        glyph(s,x,y,i,c)
        s.text(x,y+95,node[lang],30,s.fg,700,'middle')
        s.text(x,y+129,node[lang+2],22,s.muted,400,'middle')
    s.text(150,401,t('Next decision','Новое решение'),21,s.green,700,'middle')
    s.path('M642 521L708 552V650',s.amber,2,'5 7')
    s.rect(34,652,1132,96,s.panel,s.rule,8)
    s.text(58,692,t('NO RECEIPT','НЕТ ОТВЕТА'),21,s.amber,700)
    s.text(58,724,'UNKNOWN',20,s.muted,700)
    s.path('M268 670V730',s.rule,2)
    s.text(298,694,t('Check status before drawing a conclusion.','Проверяем статус перед тем, как сделать вывод.'),26,s.fg,700)
    s.text(298,726,t('If unresolved, stop. No blind retry or memory update.','Если статус неизвестен, останавливаемся без повтора и записи в память.'),22,s.muted)
    return s.finish()


def lookup(value, path):
    if path == 'count:violation':
        return sum(bool(row['violation']) for row in value)
    if path == 'isolated':
        return sum(row['violated']==[row['disabled']] for row in value)
    for k in path.split('.'):
        value=value[int(k) if k.isdigit() else k]
    return value


def model_records():
    rows=[]
    with (OUT/'models.tsv').open(encoding='utf8') as f:
        for name,en,ru,q,r,n,key,a,b,u,v in csv.reader(f,delimiter='\t'):
            value=lookup(ROWS[name],key)
            assert 0<=value<=int(n)
            rows.append(dict(id=name,title=[en,ru],question=[q,r],detail=[a,b],
                             metric=[u,v],value=value,total=int(n),field=key))
    assert len(rows)==17 and {r['id'] for r in rows}==set(ROWS)
    return rows


def gallery(rows,lang):
    def t(en,ru): return (en,ru)[lang]
    def link(m): return '[%s](#%s)'%(m['title'][lang],m['id'])
    lines=['# '+t('Seventeen experiments','Семнадцать экспериментов'),
           t('[Overview](../../README.md) · [Recount](review.md) · [Русский](gallery.ru.md)',
             '[Обзор](../../README.ru.md) · [Пересчёт](review.md) · [English](gallery.md)'),
           t('Each fraction has its own denominator. These are counts from finite models. These counts cannot rank real systems or estimate incident rates.',
             'У каждой доли свой знаменатель. Это результаты перебора в конечных моделях. По этим данным нельзя сравнивать реальные системы или судить о частоте сбоев.'),
           ' · '.join(map(link,rows))]
    for row in rows:
        name=row['id']
        lines.extend(['## '+name,'**'+row['question'][lang]+'**',
                      row['detail'][lang],
                      f"{row['metric'][lang]} — **{row['value']:,} / {row['total']:,}**".replace(',', ' ' if lang else ','),
                      '~~~sh\nnode research/unified-core-'+name+'-model.mjs\n~~~',
                      '['+t('Source','Код')+'](../../research/unified-core-'+name+'-model.mjs) · ['+t('Recorded output','Результат')+'](../../research/formal-audit/runs/'+name+'.stdout.json)'])
    return ('\n\n'.join(lines)+'\n').replace('~~~',chr(96)*3).encode()


def walkthrough(lang):
    def t(en,ru): return (en,ru)[lang]
    lines=['# '+t('Follow a decision','Проследить решение'),
           t('[Overview](../../README.md) · [Русский](walk.ru.md)',
             '[Обзор](../../README.ru.md) · [English](walk.md)'),
           t('Follow a proposal, choose how the system responds and inspect what the agent may remember. The map describes our design. The trace labels below refer to the local demo only.',
             'Пройдите путь предложения, выберите исход и проверьте, что останется в памяти. Карта описывает наш проект. Номера переходов относятся только к локальной симуляции.'),
           ' · '.join('['+s[lang]+'](#'+s[lang].lower()+')' for s in STOPS)]
    steps=['T01–T02','T03–T05','T06–T07','T08–T09','T10–T13','T14','T15','T16','T17','T18']
    for n,s in enumerate(STOPS):
        lines.extend(['## '+s[lang],s[lang+4],
                      '['+t('Design notes','Описание')+'](../../'+s[6]+') · ['+steps[n]+'](../agent-lifecycle/agent_lifecycle.md)'])
        if n==5:
            lines.append(t('[Reject](#denied) · [Approve](#execution)','[Отказать](#denied) · [Одобрить](#исполнение)'))
        elif n==7:
            lines.append(t('[Receipt matches](#evaluation) · [Reply lost](#lookup) · [Interrupted after dispatch](#unknown_receipt)',
                           '[Подтверждение получено](#оценка) · [Ответ потерялся](#lookup) · [Работа прервана после отправки](#unknown_receipt)'))
        elif n==9:
            lines.append(t('[See the effect of withdrawing evidence](gallery.md#epistemic)','[Что произойдёт при отзыве основания](gallery.ru.md#epistemic)'))
        else:
            target=STOPS[n+1][lang]
            lines.append('['+t('Continue to ','Далее — ')+target+'](#'+target.lower()+')')
    for name,fault,en,ru in [
      ('DENIED','deny_review','R06. Zero calls, zero effects, no conclusion. [Return to approval](#approval).','R06. Вызовов и действий нет, вывод отсутствует. [Вернуться к разрешению](#разрешение).'),
      ('LOOKUP','lost_receipt','R13. One call, one status lookup, one effect. The matching receipt permits [evaluation](#evaluation).','R13. Один вызов, один запрос статуса, одно действие. Подтверждение найдено. [Перейти к оценке](#оценка).'),
      ('UNKNOWN_RECEIPT','abort_after_commit','R11. The mock ledger records one effect but the caller has no receipt. The run stops before evaluation. [Compare with a lookup](#lookup).','R11. В журнале симулятора есть действие, но подтверждение недоступно. Выполнение остановлено до оценки. [Сравнить с проверкой статуса](#lookup).')]:
        lines.extend(['## '+name,t(en,ru),'~~~sh\npython3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault '+fault+'\n~~~'])
    return ('\n\n'.join(lines)+'\n').replace('~~~',chr(96)*3).encode()

def witness(lang,dark):
    def t(en,ru): return (en,ru)[lang]
    case=ROWS['epistemic']['witness']
    assert case['edges']==[[0,1],[1,0]] and (case['seed'],case['removed'],case['correct'],case['warm'])==(1,0,0,3)
    s=SVG(492,dark,t('Circular support','Циклическая поддержка'),t('A and B depend on each other. Only a fresh start removes both after retraction.','A и B поддерживают друг друга. После отзыва источника расчёт с нуля снимает оба утверждения.'))
    s.text(40,50,'PALPATINE   /   '+t('MODEL   ·   EPISTEMIC','МОДЕЛЬ   ·   EPISTEMIC'),20,s.blue,700)
    s.text(40,106,t('Remove the only source. What survives?','Что останется после отзыва источника?'),41,s.fg,700)
    for i,x in enumerate((210,600,990)):
        c=[s.blue,s.amber,s.green][i]
        if i: s.path(f'M{x-195} 150V452',s.rule,1)
        s.text(x,177,[t('Before removal','До отзыва'),t('Reuse old state','Из старого состояния'),t('Start empty','Расчёт с нуля')][i],29,s.fg,700,'middle')
        s.text(x-98,230,t('Source','Источник'),22,c,700,'middle')
        if i==0:
            s.arrow(x-98,241,x-98,273,c)
        else:
            s.path(f'M{x-160} 223H{x-36}',s.muted,3)
        for j,letter in enumerate(('A','B')):
            pos=x+(j*2-1)*98
            s.a.append(f'<circle cx="{pos}" cy="315" r="38" stroke="{c}" stroke-width="3" fill="{s.panel if i==2 else c}"/>')
            s.text(pos,326,letter,32,s.muted if i==2 else s.bg,700,'middle')
        s.arrow(x-56,301,x+56,301,s.muted)
        s.arrow(x+56,329,x-56,329,s.muted)
        s.text(x,409,[t('A and B supported','Есть основание'),t('Both persist','Оба остаются'),t('Neither survives','Оба исчезают')][i],26,c,700,'middle')
        s.text(x,448,[t('Source supports A','Источник даёт A'),t('No external support','Внешней опоры нет'),t('No active claims','Нет активных выводов')][i],22,s.muted,400,'middle')
    return s.finish()

def build():
    models=model_records()
    out={}
    for lang in (0,1):
        suffix=('-ru' if lang else '')
        for dark in (False,True):
            out['cycle'+suffix+('-dark' if dark else '')+'.svg']=witness(lang,dark)
            out['decision-map'+suffix+('-dark' if dark else '')+'.svg']=blueprint(lang,dark)
        out['walk'+('.ru' if lang else '')+'.md']=walkthrough(lang)
        out['gallery'+('.ru' if lang else '')+'.md']=gallery(models,lang)
    names={**labels,**{k:(x['name'],x['name']) for k,x in actors.items()}}
    links=[dict(id=k,start=names[r['source']],end=names[r['target']],status=r['status'],
                payload=r['payload'],scope=r['scope'],refs=[e['observation_id'] for e in r['evidence']]) for k,r in edges.items()]
    data={'models':models,'stops':STOPS,'links':links}
    out['atlas.js']=('const ATLAS = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n').encode()
    return out


if __name__=='__main__':
    outputs=build()
    for name,value in outputs.items():
        if '--write' in sys.argv:
            (OUT/name).write_bytes(value)
        elif (OUT/name).read_bytes()!=value:
            raise ValueError('atlas drift '+name)
    print(json.dumps({'status':'PASS','models':len(ROWS),'files':len(outputs)}))
