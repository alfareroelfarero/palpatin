#!/usr/bin/env python3
"""Deterministic, local README plates from canonical scenario and registry data.
Default check is read-only. --write explicitly refreshes the 12 directly used SVGs."""
from pathlib import Path
import argparse, html, json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/editorial/figures'
def load(p): return json.loads((ROOT/p).read_text())
fixture=load('docs/reader-paths/scenario_fixtures.json')
trace=load('docs/reader-paths/scenario_trace.json')
assert len(trace['steps'])==18
def esc(s): return html.escape(str(s),quote=True)
class SVG:
 def __init__(self, h, dark, title,desc):
  self.h=h
  self.bg,self.fg,self.muted,self.rule,self.panel,self.blue,self.amber,self.green=(
   ('#0C121A','#F3F6FB','#ACBCCC','#394857','#14202C','#77BEFF','#FFBF70','#71DDBF') if dark else
   ('#F8FAFC','#101E30','#465B71','#B8C6D3','#FFFFFF','#075EAF','#9D4B0D','#00735C'))
  self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title description"><title id="title">{esc(title)}</title><desc id="description">{esc(desc)}</desc>']
  self.rect(1,1,1198,h-2,self.bg,self.rule,16)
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
 s.head('01 / '+tr('SYSTEM AT A GLANCE','ОБЩАЯ СХЕМА'),tr('Data → decision → verified result','Данные → решение → подтверждённый результат'),tr('Our conceptual design; not a map of vendor services.','Наш концептуальный проект, не схема сервисов Palantir.'))
 w=352; xs=[42,424,806]; y=164; y2=363;h=166
 s.box(xs[0],y,w,h,'T01–T05',tr('Input & access','Вход и доступ'),[tr('Intent, scoped read','Задача, права чтения'),tr('Records, versions, checks','Записи, версии, проверки')],s.blue)
 s.box(xs[1],y,w,h,'T06–T09',tr('Operational context','Контекст'),[tr('Link objects, query','Связи объектов, запрос'),tr('Compile a scoped view','Ограниченный контекст')],s.blue)
 s.box(xs[2],y,w,h,'T10–T13',tr('Decision','Решение'),[tr('Forecast, test options','Прогноз, проверка вариантов'),tr('Propose; do not act','Предложить, не исполнить')],s.amber)
 s.box(xs[2],y2,w,h,'T14–T15',tr('Independent review','Согласование'),[tr('Check exact inputs','Проверка точных входов'),tr('Record mock intent','Условное намерение')],s.amber)
 s.box(xs[1],y2,w,h,'T16',tr('Mock receipt','Условное получение'),[tr('Confirm or reconcile','Подтвердить или сверить'),tr('Unknown → stop','Неизвестно → стоп')],s.green)
 s.box(xs[0],y2,w,h,'T17–T18',tr('Evaluate & retain','Оценка и вывод'),[tr('Compare with forecast','Сравнить с прогнозом'),tr('Branch-local knowledge','Локальный вывод ветки')],s.green)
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
 s.head('02 / CARTON-DEMO',tr('One decision, two modeled outcomes','Одно решение, два условных исхода'),tr('Stock (sheets), synthetic arithmetic. Before/after receipts are shown separately.','Запас (листы), условный расчёт. Поступления показаны вертикальными скачками.'))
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
 s.box(42,535,540,95,tr('WAIT · h96','ОЖИДАНИЕ · 96 ч'),tr('240 unmet','240 не покрыто'),[],s.amber)
 s.box(618,535,540,95,tr('SPLIT · h96','РАЗДЕЛЕНИЕ · 96 ч'),tr('0 unmet','0 не покрыто'),[],s.blue)
 return s.finish()
def evidence(ru,dark):
 tr=lambda en,rus:rus if ru else en
 s=SVG(597,dark,'EWTAR / '+tr('Evidence boundaries','Границы свидетельств'),tr('Public sources establish contracts; candidate mechanisms remain hypotheses when evidence cannot select between them. Independent design is a separate branch.','Публичные источники устанавливают контракты; механизмы остаются гипотезами при отсутствии различающих данных. Собственный проект — отдельная ветвь.'))
 s.head('03 / EWTAR',tr('How we reconstruct without inventing','Как мы реконструируем без выдумок'),tr('Example: C-009, index replacement.','Пример: C-009, смена индекса.'))
 s.box(42,166,520,148,'01 / '+tr('SOURCE','ИСТОЧНИК'),tr('Public contract','Публичный контракт'),[tr('O-002: indexing coordination','O-002: координация индексации')],s.blue)
 s.box(638,166,520,148,'02 / '+tr('ALTERNATIVES','АЛЬТЕРНАТИВЫ'),tr('Competing mechanisms','Конкурирующие механизмы'),[tr('Atomic, dual route, phased','Атомарная, двойная, поэтапная')],s.amber)
 s.arrow(562,240,636,240,s.blue)
 s.box(638,350,520,148,'03 / '+tr('WARRANT','ОБОСНОВАНИЕ'),tr('Unconfirmed hypothesis','Неподтверждённая гипотеза'),[tr('No discriminating evidence','Нет различающих свидетельств')],s.amber)
 s.arrow(898,314,898,348,s.amber)
 s.box(42,350,520,148,'04 / '+tr('OWN DESIGN','СВОЙ ПРОЕКТ'),tr('Test a proposed model','Проверить свою модель'),[tr('Explicit assumptions and replay','Явные допущения и повтор расчёта')],s.green)
 s.arrow(638,424,564,424,s.green)
 s.text(42,548,tr('Compatible ≠ confirmed. A model result ≠ a vendor implementation.','Совместимость ≠ подтверждение. Результат модели ≠ реализация вендора.'),26,s.muted,700)
 return s.finish()
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--write',action='store_true');a=ap.parse_args()
 out={}
 for name,fn in [('architecture',flow),('decision',chart),('evidence',evidence)]:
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
 print(json.dumps({'status':'PASS','figures':3,'variants':len(out),'scope':'local deterministic explanatory illustrations, not observed vendor behavior'}))
if __name__=='__main__': main()
