"""Rebuild the bilingual, light/dark, wide/compact diagrams used by GitHub."""
import argparse
from html import escape
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
from generate_readme_architecture import edges
from generate_readme_explainer import fixture, calc
from build_architecture_atlas import STOPS, ROWS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/editorial/guide'
CASES = json.loads((ROOT/'docs/agent-lifecycle/scenario_tests/acceptance_result.json').read_text(encoding='utf-8'))
RUN = {r['case']: r for r in CASES['results']}


class Plate:
    def __init__(self, ru, dark, compact):
        self.ru, self.small = ru, compact
        self.w = 400 if compact else 880
        self.m = 20 if compact else 34
        self.r = self.w-self.m
        self.mid = self.w//2
        self.bg, self.panel, self.fg, self.muted, self.rule, self.blue, self.amber, self.green = (
            ('#0D1117','#151B23','#F0F6FC','#B1BAC4','#38424F','#76B9FF','#FFBB67','#5BE0B2') if dark else
            ('#FFFFFF','#F6F8FA','#1F2328','#52606E','#CFD7E1','#085FCC','#9B4800','#006A55'))
        self.items = []

    def t(self, en, ru):
        return ru if self.ru else en

    def path(self, d, color=None, weight=1, dash=None):
        line = f' stroke-dasharray="{dash}"' if dash else ''
        self.items.append(f'<path d="{d}" stroke="{color or self.rule}" stroke-width="{weight}" fill="none" stroke-linecap="round" stroke-linejoin="round"{line}/>')

    def line(self, x,y,X,Y,*style):
        self.path(f'M{x} {y} L{X} {Y}',*style)

    def box(self,x,y,w,h,fill=None,rad=8):
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill or self.panel}"/>')

    def dot(self,x,y,r,c,fill=None,w=2):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or self.bg}" stroke="{c}" stroke-width="{w}"/>')

    def text(self,x,y,value,size=18,c=None,bold=False,anchor='start',mono=False):
        if self.small:
            size=max(size,17)
        family = 'Consolas, Liberation Mono, monospace' if mono else 'Arial, Liberation Sans, sans-serif'
        self.items.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{c or self.fg}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(value))}</text>')

    def center(self,x,y,value,*style):
        self.text(x,y,value,*style,'middle')

    def head(self,n,tag,title,description):
        self.title,self.desc = title,description
        big = not self.small
        self.text(self.m,33 if big else 28,'P / '+n,16 if big else 14,self.blue,True,'start',True)
        self.text(self.r,33 if big else 28,tag,15 if big else 13,self.muted,True,'end',True)
        self.line(self.m,47 if big else 40,self.r,47 if big else 40)
        self.text(self.m,94 if big else 76,title,34 if big else 23,self.fg,True)
        self.y = 126 if big else 104

    def finish(self,h):
        meta = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{h}" viewBox="0 0 {self.w} {h}" '
                f'role="img" aria-labelledby="title desc"><title id="title">{escape(self.title)}</title>'
                f'<desc id="desc">{escape(self.desc)}</desc>')
        frame = f'<rect x="0.5" y="0.5" width="{self.w-1}" height="{h-1}" rx="12" fill="{self.bg}" stroke="{self.rule}"/>'
        return ('\n'.join([meta,frame,*self.items,'</svg>'])+'\n').encode()


def fork(s):
    t = s.t
    a,b = RUN['R13'],RUN['R11']
    assert [r['mock_effect_count'] for r in (a,b)] == [1,1]
    assert [r['knowledge_count'] for r in (a,b)] == [1,0]
    s.head('01',t('SIMULATION','СИМУЛЯЦИЯ'),t('One change, two outcomes','Одно изменение, два исхода'),
           t('R13 recovers the receipt. R11 stops with an unknown outcome.','В R13 ответ найден. В R11 исход остался неизвестным.'))
    x,y = s.mid,s.y
    s.dot(x,y+10,7,s.blue,s.blue)
    s.center(x,y+44,t('The tool changes the order','Инструмент меняет заказ'),18 if s.small else 22,s.fg,True)
    s.center(x,y+69,t('The reply never arrives','Ответ не приходит'),16 if s.small else 18,s.muted,False)
    for i,(case,r,c,status,detail) in enumerate([
        ('R13',a,s.green,t('Receipt found','Ответ найден'),t('One lookup','Одна сверка')),
        ('R11',b,s.amber,t('Unknown','Неизвестно'),t('Run interrupted','Остановка'))]):
        X = s.w*(1+2*i)//4
        p = y+118
        s.path(f'M{x} {y+83} C{x} {p+6} {X} {p-27} {X} {p+8}',c,2.5,None if not i else '6 5')
        s.dot(X,p+10,7,c)
        if i:
            s.center(X,p+15,'?',15,c,True)
        else:
            s.path(f'M{X-3} {p+10}l2 2 4-5',c,2)
        s.center(X,p+44,case+'  /  '+detail,14 if s.small else 17,s.muted,False)
        s.center(X,p+78,status,20 if s.small else 30,c,True)
        s.center(X,p+108,t('In memory','В памяти')+'   '+str(r['knowledge_count']),16 if s.small else 19,s.fg,False)
    return s.finish(p+137)


def stock(s):
    t=s.t
    plans = {r['id']:calc(r) for r in fixture['alternative_schedules']}
    assert [plans[p][-1][3] for p in ('WAIT','SIMULATED_SPLIT')]==[240,0]
    s.head('02','CARTON-DEMO',t('Stock over 96 hours','Запас за 96 часов'),
           t('Waiting leaves 240 sheets of demand unmet. Splitting the delivery covers all demand.',
             'При ожидании дефицит составит 240 листов. Две поставки покрывают спрос.'))
    y=s.y
    for i,(key,c,name) in enumerate([('WAIT',s.amber,t('Wait','Ожидание')),('SIMULATED_SPLIT',s.blue,t('Split','Две партии'))]):
        x=s.m+i*(s.mid-6)
        s.line(x,y+4,x+30,y+4,c,3,'6 5' if not i else None)
        s.text(x+40,y+10,name,16 if s.small else 20,c,True)
    h=168 if s.small else 218
    top=y+47
    left=s.m+40
    right=s.r-12
    px=lambda hr:round(left+(right-left)*hr/96,2)
    py=lambda q:round(top+h*(1-q/960),2)
    for q in [0,240,480,720,960]:
        s.text(left-10,py(q)+5,q,15,s.muted,False,'end')
        s.line(left,py(q),right,py(q),s.rule,1,'2 5')
    for hr in [0,24,48,72,96]:
        s.line(px(hr),top,px(hr),top+h,s.rule,1)
        s.center(px(hr),top+h+25,str(hr)+t('h',' ч'),14 if s.small else 17,s.muted,False)
    for key,c in [('SIMULATED_SPLIT',s.blue),('WAIT',s.amber)]:
        rows=plans[key]
        path=' '.join(f'L{px(hr)} {py(before)} L{px(hr)} {py(after)}' for hr,before,after,_ in rows if hr in (0,48,72,96))
        s.path('M'+path[1:],c,3.5,'6 6' if key=='WAIT' else None)
        for hr in (72,96):
            s.dot(px(hr),py(rows[hr][2]),5,c,s.bg,3)
    y=top+h+52
    s.line(s.m,y,s.r,y)
    for i,(key,c) in enumerate([('WAIT',s.amber),('SIMULATED_SPLIT',s.blue)]):
        x=s.m+i*(s.mid-6)
        s.text(x,y+29,t('Unmet demand','Дефицит'),15 if s.small else 17,s.muted)
        s.text(x,y+65,str(plans[key][-1][3])+t(' sheets',' листов'),23 if s.small else 29,c,True)
    return s.finish(y+88)


def receipts(s):
    t=s.t
    s.head('03',t('EVENT LOG','ЖУРНАЛ СОБЫТИЙ'),t('What the agent can see','Что видит агент'),
           t('A refusal, a recovered receipt and an interrupted run.','Отказ, найденное подтверждение и прерванный запуск.'))
    y=s.y
    for key,label,result,c in [('R06',t('Review denied','Отказ диспетчера'),t('No call','Нет вызова'),s.muted),
                               ('R13',t('Reply lost','Ответ потерян'),t('Confirmed','Подтверждено'),s.green),
                               ('R11',t('Interrupted','Процесс прерван'),t('Unknown','Неизвестно'),s.amber)]:
        r=RUN[key]
        s.text(s.m,y+10,key,15,c,True,'start',True)
        s.text(s.m+46,y+10 if not s.small else y+35,label,16 if s.small else 20,s.fg,True)
        s.text(s.r,y+10,result,15 if s.small else 20,c,True,'end')
        if s.small:
            y+=22
        counts=[r['mock_tool_attempts'],r['mock_effect_count'],r['reconcile_probes'],r['knowledge_count']]
        words=t(['Call','Change','Lookup','Memory'],['Вызов','Изменение','Сверка','Память'])
        X=[s.m+32+j*(s.w-2*s.m-64)//3 for j in range(4)]
        for j,x in enumerate(X):
            if j:
                s.line(X[j-1]+17,y+49,x-17,y+49,c if counts[j] else s.rule,2,None if counts[j] else '3 5')
            s.dot(x,y+49,16,c if counts[j] else s.rule,s.panel)
            s.center(x,y+55,counts[j],18,c if counts[j] else s.muted,True)
            s.center(x,y+88,words[j],14 if s.small else 17,s.muted,False)
        if key!='R11':
            s.line(s.m,y+109,s.r,y+109)
        y+=138
    return s.finish(y-24)


def route(s):
    t=s.t
    s.head('04',t('PUBLIC MAP','КАРТА ИНТЕРФЕЙСОВ'),t('From records to actions','От записей до действия'),
           t('One possible route through the catalog, separate from software delivery.',
             'Возможный путь по каталогу. Поставка ПО показана отдельно.'))
    rows=[('V01','I02','Connector','Подключение'),('V02','I03','Dataset','Набор данных'),
          ('V03','I04','Pipeline','Конвейер'),('V05','I06','Index','Индекс'),
          ('V22','I07','Backend','Серверная часть'),('V06','I08','Object query','Запрос объектов'),
          ('V10','I10','AIP assistant','Ассистент AIP'),('V12','I11','Tool','Инструмент'),
          ('V07',None,'Action','Действие')]
    types={'HYPOTHESIS':(s.amber,t('hypothesis','гипотеза')),
           'DOCUMENT_DESCRIPTION_ONLY':(s.blue,t('description','описание')),
           'ILLUSTRATIVE_ONLY':(s.green,t('illustration','пример'))}
    y=s.y+3
    x=s.m+9
    for i,(vid,e,en,ru) in enumerate(rows):
        if e:
            edge=edges[e]
            assert (edge['source'],edge['target'])==(vid,rows[i+1][0])
            c,label=types[edge['status']]
            s.line(x,y+6,x,y+47,c,2.5,'4 5' if c==s.amber else None)
            s.path(f'M{x-4} {y+40}l4 5 4-5',c,2)
            s.line(x+18,y+26,s.r,y+26,s.rule)
            s.box(s.r-(145 if s.small else 198),y+13,145 if s.small else 198,24,s.bg)
            s.text(s.r,y+31,e+'  '+label,14 if s.small else 17,c,True,'end')
        s.dot(x,y,6,s.blue if i<5 else s.fg)
        s.text(x+22,y+6,vid,15 if s.small else 17,s.muted,False,'start',True)
        s.text(x+68,y+6,t(en,ru),17 if s.small else 21,s.fg,True)
        y+=54
    s.box(s.m,y-20,s.r-s.m,74)
    s.text(s.m+13,y+8,t('Software delivery','Поставка ПО'),17,s.fg,True)
    s.text(s.m+13,y+34,t('V18  ·  I22 unknown  ·  V19 Apollo','V18  ·  I22 неизвестно  ·  V19 Apollo'),16,s.muted)
    return s.finish(y+72)


def sources(s):
    t=s.t
    s.head('05',t('EVIDENCE','ИСТОЧНИКИ'),t('Two links, the same sources','Две связи, общие источники'),
           t('I08 is a hypothesis. I10 describes tool configuration.','I08 — гипотеза. I10 описывает настройку инструмента.'))
    for i,(key,name,kind,c) in enumerate([
        ('I08',t('Query → assistant','Запрос → ассистент'),t('Hypothesis','Гипотеза'),s.amber),
        ('I10',t('Assistant → tool','Ассистент → инструмент'),t('Description','Описание'),s.blue)]):
        assert {e['observation_id'] for e in edges[key]['evidence']}=={'O-003','O-063'}
        y=s.y+(92 if s.small else 70)*i
        s.text(s.m,y+7,key,16,c,True,'start',True)
        s.text(s.m+48,y+7,name,17 if s.small else 22,s.fg,True)
        s.line(s.m,y+28,s.r-7,y+28,c,2,None if i else '6 6')
        s.path(f'M{s.r-12} {y+22}l8 6-8 6',c,2)
        s.text(s.r,y+49 if s.small else y+7,kind,14 if s.small else 18,c,True,'end')
    y=s.y+(186 if s.small else 143)
    s.box(s.m,y,s.r-s.m,92)
    for i,(key,label,c) in enumerate([('O-003',t('Reviewed','Сверено'),s.green),
                                     ('O-063',t('Pending review','Ждёт проверки'),s.muted)]):
        x=(1+2*i)*s.w//4
        s.center(x,y+36,key,21,c,True)
        s.center(x,y+65,label,16,s.fg,False)
    s.line(s.mid,y+18,s.mid,y+74)
    return s.finish(y+112)


def decision(s):
    t=s.t
    s.head('06',t('DESIGN','ПРОЕКТ'),t('From intent to memory','От запроса до памяти'),
           t('Ten steps. A missing receipt stops the normal path at step eight.',
             'Десять этапов. Если подтверждения нет, штатный путь прерывается на восьмом этапе.'))
    if s.small:
        y=s.y+12
        for i,row in enumerate(STOPS):
            c=s.blue if i<5 else (s.amber if i<8 else s.green)
            x=s.m+22
            if i<9:
                s.line(x,y+17,x,y+44,c,2)
                s.path(f'M{x-4} {y+37}l4 5 4-5',c,2)
            s.dot(x,y,16,c,s.panel)
            s.center(x,y+5,f'{i+1:02}',17,c,True)
            s.text(x+30,y+6,row[s.ru],20,s.fg,True)
            y+=60
        s.box(s.m,y-13,s.r-s.m,98)
        s.text(s.m+13,y+15,t('08   /   No receipt?','08   /   Нет подтверждения?'),18,s.amber,True)
        s.text(s.m+13,y+42,t('Check status. Stop if','Сверить статус.'),18,s.fg)
        s.text(s.m+13,y+66,t('it remains unknown.','Без ответа остановиться.'),18,s.fg)
        return s.finish(y+102)
    spacing=80
    y=s.y+8
    for i,row in enumerate(STOPS):
        col=i//5
        x=s.m+20+col*(s.mid-8)
        j=i if i<5 else 9-i
        yy=y+j*spacing
        c=s.blue if i<5 else (s.amber if i<8 else s.green)
        if i not in (4,9):
            dy=1 if i<5 else -1
            s.line(x,yy+dy*16,x,yy+dy*(spacing-16),c,2)
            s.path(f'M{x-4} {yy+dy*(spacing-23)}l4 {dy*5} 4 {-dy*5}',c,2)
        s.dot(x,yy,16,c,s.panel)
        s.center(x,yy+5,f'{i+1:02}',14,c,True)
        s.text(x+25,yy+6 if s.small else yy-2,row[s.ru],16 if s.small else 21,s.fg,True)
        if not s.small:
            s.text(x+25,yy+22,row[2+s.ru],17,s.muted)
    y+=4*spacing
    x=s.m+20
    X=x+s.mid-8
    s.path(f'M{x} {y+18}v6q0 16 16 16H{X-16}q16 0 16-16v-5',s.amber,2)
    s.path(f'M{X-5} {y+25}l5-6 5 6',s.amber,2)
    s.box(s.m,y+64,s.r-s.m,74)
    s.text(s.m+13,y+91,t('08   /   No receipt?','08   /   Нет подтверждения?'),17,s.amber,True)
    s.text(s.m+13,y+119,t('Check status. Stop if still unknown.','Сверить статус. Без ответа остановиться.'),16,s.fg)
    return s.finish(y+158)


def blocks(s):
    t=s.t
    s.head('07',t('RESPONSIBILITIES','ОТВЕТСТВЕННОСТЬ'),t('Five responsibilities','Пять блоков системы'),
           t('Access control spans intake, knowledge, planning and execution.',
             'Контроль прав охватывает интерфейс, знания, планирование и исполнение.'))
    x,y=s.m,s.y-8
    w=s.r-x
    for i,(name,example) in enumerate([
        (t('Interface','Интерфейс'),t('Who asks about the order?','Кто спрашивает о заказе?')),
        (t('Knowledge','Знания'),t('Which version is valid?','Какая версия актуальна?')),
        (t('Planning','Планирование'),t('What are the alternatives?','Какие есть варианты?')),
        (t('Execution','Исполнение'),t('Was the order changed?','Изменился ли заказ?'))]):
        yy=y+i*80
        s.box(x+24,yy,w-24,70)
        s.line(x+5,yy+35,x+23,yy+35,s.blue,2)
        s.dot(x+5,yy+35,4,s.blue,s.blue)
        s.text(x+38,yy+28 if s.small else yy+42,f'0{i+1}',15,s.blue,True,'start',True)
        s.text(x+74,yy+28 if s.small else yy+42,name,19 if s.small else 22,s.fg,True)
        s.text(x+38 if s.small else x+335,yy+53 if s.small else yy+42,example,16 if s.small else 20,s.muted)
    s.line(x+5,y+35,x+5,y+326,s.blue,2)
    s.box(x,y+326,w,74)
    s.text(x+16,y+355,'05   /   '+t('Control','Контроль'),19,s.blue,True)
    s.text(x+16,y+382,t('Permissions, versions and the audit log','Права, версии и журнал операций'),16,s.fg)
    return s.finish(y+420)


def cycle(s):
    t=s.t
    assert ROWS['epistemic']['witness']['edges']==[[0,1],[1,0]]
    s.head('08',t('EXPERIMENT','ЭКСПЕРИМЕНТ'),t('After removing the only seed','Убрано исходное утверждение'),
           t('Reusing a result lets A and B support each other. Starting over removes both.',
             'Старый результат сохраняет A и B. Пересчёт с нуля снимает оба вывода.'))
    y=s.y+5
    for i,(name,caption,c) in enumerate([
        (t('Seed present','Есть основание'),t('Both supported','Есть основание'),s.blue),
        (t('Reuse result','Старый ответ'),t('Both persist','Цикл сохраняется'),s.amber),
        (t('Recompute','Пересчёт'),t('Both removed','Оба сняты'),s.green)]):
        if s.small:
            x=s.m+53
            cy=y+45+i*124
            s.text(210,cy-3,name,18,s.fg,True)
            s.text(210,cy+24,caption,16,c)
            if i<2:
                s.line(s.m,cy+62,s.r,cy+62)
        else:
            x=s.m+82+i*275
            cy=y+103
            s.center(x+43,cy-71,name,22,s.fg,True)
            s.center(x+43,cy+86,caption,19,c,False)
            if i<2:
                s.line(x+181,y,x+181,cy+100)
        cc=c if i<2 else s.muted
        s.path(f'M{x} {cy-19}c0-36 86-36 86 0',cc,2,'5 4' if i==2 else None)
        s.path(f'M{x+86} {cy+19}c0 36-86 36-86 0',cc,2,'5 4' if i==2 else None)
        s.path(f'M{x+80} {cy-28}l6 8 5-9 M{x-5} {cy+28}l5-8 6 9',cc,2)
        for j in range(2):
            s.dot(x+86*j,cy,18,cc,s.panel)
            s.center(x+86*j,cy+6,'AB'[j],18,cc,True)
        s.line(x-42,cy,x-19,cy,cc,2)
        if i:
            s.path(f'M{x-48} {cy-6}l12 12m0-12-12 12',s.muted,3)
        else:
            s.dot(x-42,cy,6,c,c)
    return s.finish(cy+(70 if s.small else 125))


def atlas_overview(s):
    t=s.t
    public=json.loads((ROOT/'reconstruction/system/system_map.json').read_text(encoding='utf-8'))['counts']
    model_count=len(ROWS)
    # The canonical contract catalogue is a normative inventory, not runtime coverage.
    contract_count=sum(1 for path in (ROOT/'specs').rglob('*.md')
                       if path.name not in {'README.md','contract-standard.md'})
    if contract_count!=67:
        raise ValueError(f'Update proposed contract count: {contract_count}')
    s.title=t('A research elevation · three separate outputs','Архитектурный разрез исследования · три результата')
    s.desc=t('One publication contains three distinct outputs: documented public capabilities and logical relations, independent proposed contracts, and executable finite models with a local simulator. The framing is editorial, not a dependency, proof or deployment diagram.',
             'В одном исследовательском атласе три отдельных результата: документированные публичные функции и логические связи, независимые проектные контракты и исполняемые конечные модели с локальным симулятором. Композиция редакционная, а не схема зависимостей, доказательств или развёртывания.')
    s.text(s.m,28,t('PALPATINE / ATLAS','PALPATINE / АТЛАС'),17 if s.small else 15,s.muted,True,'start',True)
    s.text(s.r,28,t('THREE OUTPUTS','ТРИ РЕЗУЛЬТАТА'),17 if s.small else 15,s.blue,True,'end',True)
    s.line(s.m,41,s.r,41)
    data=[
        ('A',t('PUBLIC STUDY','ПУБЛИЧНЫЙ ОБЗОР'),str(public['components']),t('capabilities','возможностей'),
         t(f"{public['groups']} groups · {public['interfaces']} logical links",f"{public['groups']} групп · {public['interfaces']} логических связей"),
         t('Published descriptions','Публичные описания'),s.blue),
        ('B',t('OWN DESIGN','СВОЯ АРХИТЕКТУРА'),str(contract_count),t('proposed contracts','проектных контрактов'),
         t('Normative, not deployed','Не развёрнута'),t('Reference specification','Спецификация'),s.amber),
        ('C',t('EXECUTABLE','ИСПОЛНЯЕМЫЙ КОД'),str(model_count),t('finite models','конечных моделей'),
         t('Local simulator v2','Локальный симулятор v2'),t('Synthetic experiments','Конечные эксперименты'),s.green),
    ]
    # A single architectural plate, not three unrelated UI cards. The chamfered
    # chambers echo the approved radial-gallery cover. Colored inlays identify
    # editorial outputs, with explicit text; no arrow is a claim of dependency.
    def chamber(x,y,w,h,c,cut=12):
        d=f'M{x} {y+cut}L{x+cut} {y}H{x+w}V{y+h-cut}L{x+w-cut} {y+h}H{x}Z'
        s.items.append(f'<path d="{d}" fill="{s.panel}" stroke="{s.rule}" stroke-width="1"/>')
        s.path(f'M{x+3} {y+cut+2}L{x+cut+2} {y+3}H{x+72}',c,3)
        s.path(f'M{x+w-26} {y+h-3}h{26-cut-3}l{cut-3} {-cut+3}v-12',c,2)
    if s.small:
        for i,(ident,kind,n,unit,detail,scope,c) in enumerate(data):
            y=52+i*105
            chamber(s.m,y,s.r-s.m,96,c)
            x=s.m+15
            s.text(x,y+24,f'{ident} / {kind}',17,c,True)
            s.text(x,y+61,n,30,s.fg,True)
            s.text(x+65,y+57,unit,19,s.fg,True)
            s.text(x+65,y+80,detail,17,s.muted)
        return s.finish(370)
    x=s.m
    w=(s.w-2*s.m-24)//3
    for i,(ident,kind,n,unit,detail,scope,c) in enumerate(data):
        X=x+i*(w+12)
        chamber(X,51,w,174,c,16)
        # Repeated datum line coordinates create a single coherent elevation.
        s.text(X+14,84,f'{ident} / {kind}',14,c,True)
        s.text(X+14,130,n,40,s.fg,True)
        s.text(X+14,153,unit,20,s.fg,True)
        s.line(X+14,165,X+w-14,165)
        s.text(X+14,189,detail,16,s.fg,False)
        s.text(X+14,210,scope,15,s.muted)
    return s.finish(242)


FIGURES={'outcome':fork,'decision':stock,'receipts':receipts,'public-flow':route,
         'interfaces':sources,'decision-map':decision,'reference-design':blocks,'cycle':cycle,'results-map':atlas_overview}


def render():
    for name, draw in FIGURES.items():
        for ru in (False,True):
            for compact in (False,True):
                for dark in (False,True):
                    path=OUT/('ru' if ru else 'en')/(name+('-compact' if compact else '')+('-dark' if dark else '')+'.svg')
                    data=draw(Plate(ru,dark,compact))
                    ET.fromstring(data)
                    yield path,data


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    expected=set()
    for path,data in render():
        expected.add(path)
        if args.write:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        if path.read_bytes()!=data:
            raise ValueError('Diagram drift '+str(path))
    # The 2.7 atlas introduces an exact, separately verified graphic set.
    # No other unexpected SVGs are admitted; see readme_atlas_results.py and
    # generate-international-readme.py for byte-for-byte regeneration checks.
    supplemental={OUT/'atlas-badges.svg'} | {
        OUT/lang/('atlas-results'+('-compact' if compact else '')+('-dark' if dark else '')+'.svg')
        for lang in ('en','ru') for compact in (False,True) for dark in (False,True)}
    if set(OUT.rglob('*.svg')) != expected|supplemental:
        raise ValueError('Unexpected or missing guide file')
    print(json.dumps({'status':'PASS','diagrams':len(FIGURES),'variants':len(expected)}))


if __name__=='__main__':
    main()
