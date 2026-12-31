#!/usr/bin/env python3
"""Deterministic, local README plates from canonical scenario and registry data.
Default check is read-only. --write explicitly refreshes 16 explanatory SVGs."""
from pathlib import Path
import argparse, html, json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/editorial/figures'
def load(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
fixture=load('docs/reader-paths/scenario_fixtures.json')
trace=load('docs/reader-paths/scenario_trace.json')
assert len(trace['steps'])==18
def esc(s): return html.escape(str(s),quote=True)
class SVG:
 def __init__(self, h, dark, title,desc):
  self.h=h
  self.bg,self.fg,self.muted,self.rule,self.panel,self.blue,self.amber,self.green=(
   ('#0D1117','#F0F6FC','#B1BAC4','#3D444D','#151B23','#79C0FF','#FFB757','#56D364') if dark else
   ('#ffffff','#1F2328','#59636E','#D1D9E0','#F6F8FA','#0969DA','#953800','#116329'))
  self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title description"><title id="title">{esc(title)}</title><desc id="description">{esc(desc)}</desc>']
  self.rect(1,1,1198,h-2,self.bg,self.rule,8)
 def rect(self,x,y,w,h,fill=None,stroke=None,r=8): self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or self.panel}" stroke="{stroke or self.rule}"/>')
 def text(self,x,y,s,size=25,fill=None,bold=400,anchor='start'):
  self.a.append(f'<text x="{x}" y="{y}" font-family="Arial, Liberation Sans, sans-serif" font-size="{size}" fill="{fill or self.fg}" font-weight="{bold}" text-anchor="{anchor}">{esc(s)}</text>')
 def path(self,d,c=None,w=3,dash=None):
  self.a.append(f'<path d="{d}" fill="none" stroke="{c or self.rule}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def arrow(self,x,y,X,Y,c=None):
  import math
  a=math.atan2(Y-y,X-x); self.path(f'M{x} {y}L{X} {Y}',c,3)
  self.path(f'M{X-12*math.cos(a-.52):.1f} {Y-12*math.sin(a-.52):.1f}L{X} {Y}L{X-12*math.cos(a+.52):.1f} {Y-12*math.sin(a+.52):.1f}',c,3)
 def head(self,tag,title,sub):
  self.text(42,43,tag,20,self.blue,700);self.text(42,91,title,37,self.fg,700);self.text(42,127,sub,23,self.muted)
 def box(self,x,y,w,h,tag,title,lines,color):
  self.rect(x,y,w,h);self.rect(x+1,y+1,6,h-2,color,color,2)
  self.text(x+22,y+31,tag,19,color,700)
  self.text(x+22,y+70,title,29,self.fg,700)
  for i,t in enumerate(lines):self.text(x+22,y+101+i*29,t,23,self.muted)
 def finish(self):return ('\n'.join(self.a+['</svg>'])+'\n').encode()
def flow(ru,dark):
 tr=lambda en,rus:rus if ru else en
 s=SVG(675,dark,'PALPATINE / '+tr('Agent architecture','Архитектура агента'),tr('A single scoped 18-step synthetic decision loop: input, context, proposal, authority, receipt and local feedback.','Один условный цикл из 18 шагов: вход, контекст, предложение, полномочие, получение и локальная обратная связь.'))
 s.head('01 / '+tr('SYNTHETIC TRACE','УСЛОВНАЯ ТРАССА'),tr('Data → decision → verified result','Данные → решение → подтверждённый результат'),tr('18 normal local transitions; no autonomous agent or vendor service.','18 штатных локальных переходов; не автономный агент и не сервисы Palantir.'))
 w=352; xs=[42,424,806]; y=164; y2=363;h=166
 s.box(xs[0],y,w,h,'T01–T05',tr('Input & access','Вход и доступ'),[tr('Intent, scoped read','Задача, права чтения'),tr('Records, versions, checks','Записи, версии, проверки')],s.blue)
 s.box(xs[1],y,w,h,'T06–T09',tr('Context labels','Метки контекста'),[tr('Link objects, query','Связи объектов, запрос'),tr('Trace only, not a compiler','Трасса, не компилятор')],s.blue)
 s.box(xs[2],y,w,h,'T10–T13',tr('Decision','Решение'),[tr('Forecast, test options','Прогноз, проверка вариантов'),tr('Propose; do not act','Предложить, не исполнить')],s.amber)
 s.box(xs[2],y2,w,h,'T14–T15',tr('Mock review','Условная проверка'),[tr('Check exact inputs','Проверка точных входов'),tr('Record mock intent','Условное намерение')],s.amber)
 s.box(xs[1],y2,w,h,'T16',tr('Mock receipt','Условное получение'),[tr('Confirm or reconcile','Подтвердить или сверить'),tr('Reconcile or UNKNOWN','Сверка или UNKNOWN')],s.green)
 s.box(xs[0],y2,w,h,'T17–T18',tr('Evaluate & retain','Оценка и вывод'),[tr('Recorded trace label','Метка трассы'),tr('Branch-local knowledge','Локальный вывод ветки')],s.green)
 s.arrow(394,247,422,247,s.blue);s.arrow(776,247,804,247,s.blue);s.arrow(982,330,982,361,s.amber);s.arrow(806,446,778,446,s.green);s.arrow(424,446,396,446,s.green)
 s.path('M218 529V552H24V247H40',s.green,2,'6 7')
 s.rect(42,570,1116,64,s.panel,s.rule,8)
 s.text(62,598,tr('SEPARATE SOFTWARE DELIVERY LOOP','ОТДЕЛЬНЫЙ ЦИКЛ ПОСТАВКИ ПО'),19,s.blue,700)
 s.text(62,622,tr('Apollo public contract: plans, constraints, reported state; no hidden topology assumed.','Публичный контракт Apollo: планы, ограничения, заявленное состояние; топология неизвестна.'),21,s.muted)
 return s.finish()
def calc(schedule):
 stock=fixture['t0_stock'];rate=fixture['demand_per_hour']; receipts={z['hour']:z['quantity'] for z in schedule['receipts']};unmet=0;rows=[]
 for h in range(fixture['comparison_horizon_hours']+1):
  if h:
   served=min(stock,rate);stock-=served;unmet+=rate-served
  before=stock;stock+=receipts.get(h,0);rows.append((h,before,stock,unmet))
 return rows
# Canonical fixture uses a stable rate key; read directly, never assume a plot value.
if 'demand_per_hour' not in fixture: fixture['demand_per_hour']=fixture['demand_sheets_per_hour']
def chart(ru,dark):
 tr=lambda en,rus:rus if ru else en
 s=SVG(656,dark,'CARTON-DEMO / '+tr('Stock comparison','Сравнение запасов'),tr('WAIT reaches 0 at hour 72 and leaves 240 unmet by hour 96. SPLIT leaves 480 at hour 72, 720 after hour 96 and no unmet demand.','Ожидание обнуляет остаток к часу 72 и оставляет дефицит 240 к часу 96. Разделение оставляет 480 к часу 72, 720 после часа 96 и нулевой дефицит.'))
 s.head('PALPATINE    /    CARTON-DEMO',tr('One decision, two modeled outcomes','Одно решение, два условных исхода'),tr('Stock (sheets), synthetic arithmetic. Before/after receipts are shown separately.','Запас (листы), условный расчёт. Поступления показаны вертикальными скачками.'))
 xx=lambda h:86+8.8*h;yy=lambda q:467-0.27*q
 for q in (0,240,480,720,960):
  y=yy(q);s.path(f'M86 {y}H931',s.rule,1,'4 7');s.text(72,y+7,q,20,s.muted,anchor='end')
 for h in (0,24,48,72,96):
  x=xx(h);s.path(f'M{x} 198V467',s.rule,1,'4 7');s.text(x,500,str(h)+(' ч' if ru else 'h'),22,s.muted,anchor='middle')
 schedules={a['id']:a for a in fixture['alternative_schedules']}
 for key,c in [('WAIT',s.amber),('SIMULATED_SPLIT',s.blue)]:
  rows=calc(schedules[key]);path=f'M{xx(0):.1f} {yy(rows[0][2]):.1f}'
  for h,b,a,u in rows[1:]:
   path+=f'L{xx(h):.1f} {yy(b):.1f}'
   if b!=a:path+=f'L{xx(h):.1f} {yy(a):.1f}'
  s.path(path,c,4,'10 5' if key=='WAIT' else None)
  s.text(951,yy(rows[-1][2])+7,str(rows[-1][2]),27,c,700)
  assert rows[-1][3]==(240 if key=='WAIT' else 0)
 s.text(86,176,tr('WAIT — delayed receipt','ОЖИДАНИЕ — задержка'),22,s.amber,700)
 s.text(538,176,tr('SPLIT — two assumed receipts','РАЗДЕЛЕНИЕ — два поступления'),22,s.blue,700)
 s.box(42,535,540,95,tr('WAIT · h96','ОЖИДАНИЕ · 96 ч'),tr('240 unmet','Дефицит 240 листов'),[],s.amber)
 s.box(618,535,540,95,tr('SPLIT · h96','РАЗДЕЛЕНИЕ · 96 ч'),tr('0 unmet','Спрос покрыт полностью'),[],s.blue)
 return s.finish()
def evidence(ru,dark):
 tr=lambda en,rus:rus if ru else en
 S=load('evidence/source-index.json')['sources'];O=load('evidence/observations.json')['observations'];C=load('reconstruction/CLAIMS.json')['claims']
 reviewed=sum(x['status']=='PUBLISHED_CONTRACT_OBSERVED' for x in O);hyp=sum(x['status']=='HYPOTHESIS' for x in C)
 G=load('reconstruction/provenance/evidence_graph.json');model=load('evidence/model-replay-local.json')
 assert (len(S),len(O),reviewed,len(C),hyp,model['passed'])==(129,112,5,24,22,17)
 assert len(G['nodes'])==519 and len(G['edges'])==526
 assert sum(v['root_id']=='ROOT-PALANTIR' for v in S)==120
 s=SVG(858,dark,'EWTAR / '+tr('Two separate research tracks','Две независимые линии работы'),tr('Public sources and conditional claims on one track, independently authored assumptions and local models on another. No vendor mechanism is confirmed by own-design models.','Публичные источники и гипотезы на одной линии; собственные допущения и локальные модели на другой. Модели не доказывают механизм вендора.'))
 s.head('05 / EWTAR',tr('From evidence to research results','От свидетельств к результатам'),tr('Public reconstruction and own design are separate; no proof arrow between them.','Публичная реконструкция и собственная разработка разделены; доказательной стрелки между ними нет.'))
 s.rect(42,158,1116,56,s.panel,s.rule,8)
 s.text(62,194,tr('PUBLIC EVIDENCE AND LOGICAL RECONSTRUCTION','ПУБЛИЧНЫЕ СВИДЕТЕЛЬСТВА И РЕКОНСТРУКЦИЯ'),23,s.blue,700)
 w=348;xs=(42,426,810);yy=240
 s.box(xs[0],yy,w,155,str(len(S))+' / '+tr('POINTERS','УКАЗАТЕЛЕЙ'),tr('Public sources','Источники'),[tr('Origin + date + scope','Происхождение, дата, рамки')],s.blue)
 s.box(xs[1],yy,w,155,str(len(O))+' / '+tr('OBSERVATIONS','НАБЛЮДЕНИЙ'),tr('Review states','Статусы проверки'),[tr('5 reviewed, 107 proposed','5 проверено, 107 предложено')],s.blue)
 s.box(xs[2],yy,w,155,str(len(C))+' / '+tr('CLAIMS','УТВЕРЖДЕНИЯ'),tr('Revisable claims','Утверждения'),[tr('22 hypotheses, 2 unknown','22 гипотезы, 2 неизвестных')],s.amber)
 s.arrow(390,315,424,315,s.blue);s.path('M774 315H808',s.amber,3,'6 5')
 s.text(42,435,tr('120/129 pointers share one vendor root; no admitted hidden-mechanism support.','120/129 указателей имеют общий корень; скрытые механизмы не подтверждены.'),22,s.muted)
 s.rect(42,465,1116,56,s.panel,s.rule,8)
 s.text(62,501,tr('INDEPENDENT OWN DESIGN AND LOCAL MODEL RESULTS','НЕЗАВИСИМЫЙ СОБСТВЕННЫЙ ПРОЕКТ И ЛОКАЛЬНЫЕ МОДЕЛИ'),23,s.green,700)
 yy=548
 s.box(xs[0],yy,w,155,'OWN DESIGN / SPEC',tr('Design rules','Правила проекта'),[tr('Explicit assumptions','Явные допущения')],s.green)
 s.box(xs[1],yy,w,155,str(model['passed'])+' / '+tr('FINITE MODELS','МОДЕЛЕЙ'),tr('Model replay','Повтор расчёта'),[tr('Bounded executable tests','Ограниченные тесты')],s.green)
 s.box(xs[2],yy,w,155,'LOCAL / 18',tr('Synthetic trace','Условная трасса'),[tr('No external writes','Нет внешних записей')],s.green)
 s.arrow(390,623,424,623,s.green);s.text(792,628,'+',26,s.green,700,'middle')
 s.text(42,748,tr('Five knowledge kinds (not a ladder):','Пять видов знания (не лестница доказательств):'),24,s.fg,700)
 for j,(en,ru2) in enumerate([('Fact','Факт'),('Trace','След'),('Reconstruction','Реконструкция'),('Hypothesis','Гипотеза'),('Unknown','Неизвестно')]):
  x=42+j*223;s.rect(x,773,207,54,s.panel,s.rule,6);s.text(x+104,807,tr(en,ru2),22,s.muted,700,'middle')
 return s.finish()
def receipts(ru,dark):
 tr=lambda en,rus:rus if ru else en
 records=load('docs/agent-lifecycle/scenario_tests/acceptance_result.json')
 cases={row['case']:row for row in records['results']}
 title=tr('One proposal, three outcomes','Одно предложение, три исхода')
 s=SVG(510,dark,title,tr('Recorded mock calls and status checks for three fault injections.','Вызовы инструмента и проверки статуса в трёх локальных тестах.'))
 s.text(40,47,'CARTON-DEMO    /    '+tr('SIMULATOR','СИМУЛЯТОР'),21,s.blue,700)
 s.text(40,103,title,43,s.fg,700)
 for x,label in [(40,tr('Event','Событие')),(497,tr('Calls','Вызовы')),(663,tr('Lookups','Проверки')),(806,tr('Caller sees','Итоговый статус'))]:
  s.text(x,166,label,24,s.muted,700,'middle' if x in (497,663) else 'start')
 rows=[
  ('R06','deny_review',tr('Review denied','Отказ диспетчера'),'DENIED',0,0,s.muted),
  ('R13','lost_receipt',tr('Receipt lost','Потеря подтверждения'),'COMPLETED',1,1,s.green),
  ('R11','abort_after_commit',tr('Stopped after commit','Остановка после записи'),'UNKNOWN_RECEIPT',1,0,s.amber)]
 for j,(key,fault,label,expected,calls,probes,col) in enumerate(rows):
  row=cases[key]
  assert row['fault']=={fault:True} and row['status']=='PASS'
  assert (row['terminal'],row['mock_tool_attempts'],row['reconcile_probes'])==(expected,calls,probes)
  assert row['knowledge_count']==int(expected=='COMPLETED')
  y=189+j*86
  s.path(f'M40 {y}H1160',s.rule,1.5)
  s.text(40,y+54,label,29,s.fg,700)
  for x,k in [(497,'mock_tool_attempts'),(663,'reconcile_probes')]:
   s.text(x,y+55,row[k],35,s.fg,700,'middle')
  s.text(806,y+54,row['terminal'],29,col,700)
 s.path('M40 447H1160',s.rule,1.5)
 s.text(40,485,tr('Calls apply the proposed change locally. Lookups only read its status.','Вызов меняет данные в симуляторе. Проверка только читает статус.'),24,s.muted)
 return s.finish()


def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--write',action='store_true');a=ap.parse_args()
 out={}
 for name,fn in [('architecture',flow),('decision',chart),('evidence',evidence),('receipts',receipts)]:
  for ru in (False,True):
   for dark in (False,True):
    p=OUT/(name+('-ru' if ru else '')+('-dark' if dark else '')+'.svg');data=fn(ru,dark)
    ET.fromstring(data);out[p]=data
 if a.write:
  OUT.mkdir(parents=True,exist_ok=True)
  for p,data in out.items():p.write_bytes(data)
 else:
  assert set(OUT.glob('*.svg'))==set(out),'unexpected or missing SVG'
  for p,data in out.items():assert p.read_bytes()==data,p
 print(json.dumps({'status':'PASS','figures':4,'variants':len(out),'scope':'local deterministic explanatory illustrations, not observed vendor behavior'}))
if __name__=='__main__': main()
