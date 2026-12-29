#!/usr/bin/env python3
"""Three editorial SVG plates for the README, projected from the existing public
capability catalogue and explicitly separate own-design specification. No
physical vendor topology, runtime calls or new scientific claim is inferred."""
from pathlib import Path
import json,html,argparse,xml.etree.ElementTree as ET
from collections import Counter
import sys
sys.dont_write_bytecode=True
from generate_readme_explainer import SVG
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/editorial/architecture'
def load(p): return json.loads((ROOT/p).read_text())
system=load('reconstruction/system/system_map.json')
interfaces=load('reconstruction/system/interface_matrix.json')['interfaces']
groups={g['id']:g for g in system['groups']}
nodes={x['id']:x for x in system['components']}
edges={x['id']:x for x in interfaces}
actors={x['id']:x for x in system['actors']}
statuses=Counter(e['status'] for e in interfaces)
assert len(nodes)==28 and len(groups)==6 and len(actors)==4 and len(edges)==36
assert statuses=={'DOCUMENT_DESCRIPTION_ONLY':18,'HYPOTHESIS':12,'ILLUSTRATIVE_ONLY':5,'UNKNOWN':1}
titles={
'G01':('Data & computation','Данные и расчёты'),'G02':('Ontology','Онтология'),'G03':('AI & workflows','ИИ и процессы'),
'G04':('Governance','Управление и контроль'),'G05':('Software delivery','Поставка ПО'),'G06':('Sharing & offline','Обмен и офлайн')}
labels={
'V01':('Connectors','Подключения'),'V02':('Datasets','Наборы данных'),'V03':('Pipelines','Конвейеры'),'V08':('Stream contracts','Потоки'),'V09':('Compute allocation','Вычислительные ресурсы'),'V24':('Transport interfaces','Транспортные API'),
'V04':('Schema & metadata','Схема и метаданные'),'V05':('Index coordination','Координация индекса'),'V06':('Object queries','Запросы объектов'),'V07':('Object actions','Действия объектов'),'V22':('Backend generation','Генерация сервера'),'V25':('Object identity','Идентичность объектов'),
'V10':('Configured assistant','Ассистент AIP'),'V11':('Retrieval & context','Поиск и контекст'),'V12':('Tools & functions','Инструменты и функции'),'V13':('Automation effects','Эффекты автоматизации'),'V23':('Evaluation surfaces','Оценка и сценарии'),'V26':('Model development','Разработка моделей'),
'V14':('Identity federation','Федерация идентичности'),'V15':('Authorization','Авторизация'),'V16':('Lineage & telemetry','Происхождение и телеметрия'),'V17':('Retention & recovery','Хранение и восстановление'),'V28':('Resource catalog','Каталог ресурсов'),
'V18':('Release workflow','Процесс выпуска'),'V19':('Apollo Hub–Spoke','Apollo Hub–Spoke'),'V27':('Developer tooling','Инструменты разработчика'),
'V20':('Ontology peering','Связь онтологий'),'V21':('Embedded/offline','Встроенные и офлайн')}
assert set(labels)==set(nodes)
def lang(a,ru): return a[1 if ru else 0]
def status_color(s,k):
 return {'DOCUMENT_DESCRIPTION_ONLY':s.blue,'HYPOTHESIS':s.amber,'ILLUSTRATIVE_ONLY':s.green,'UNKNOWN':s.muted}[k]
def status_letter(k):return {'DOCUMENT_DESCRIPTION_ONLY':'D','HYPOTHESIS':'H','ILLUSTRATIVE_ONLY':'I','UNKNOWN':'U'}[k]
def status_line(s,ru):
 t=lambda e,r:r if ru else e
 cats=[('D',s.blue,t('Description','Описание')),('H',s.amber,t('Hypothesis','Гипотеза')),('I',s.green,t('Illustration','Пример')),('U',s.muted,t('Unknown','Неизвестно'))]
 for j,(k,c,title) in enumerate(cats):
  x=42+j*282
  s.text(x,165,k,24,c,700);s.text(x+30,165,title,22,s.muted)
def card(s,g,x,y,w,h,ru,rank=None):
 ids=[n for n in nodes if nodes[n]['group']==g]
 s.rect(x,y,w,h,s.panel,s.rule,10)
 s.text(x+20,y+28,g+'  /  '+groups[g]['product_scope'],17,s.blue,700)
 s.text(x+20,y+64,lang(titles[g],ru),29,s.fg,700)
 s.path(f'M{x+20} {y+80}H{x+w-20}',s.rule,1)
 for j,n in enumerate(ids):
  yy=y+109+j*33
  s.text(x+20,yy,n,17,s.blue,700)
  s.text(x+65,yy,lang(labels[n],ru),22,s.fg)
 return ids
def route(s,edgeid,x,y,X,Y):
 e=edges[edgeid];c=status_color(s,e['status'])
 if e['status']=='HYPOTHESIS':s.path(f'M{x} {y}L{X} {Y}',c,3,'7 5')
 else:s.path(f'M{x} {y}L{X} {Y}',c,3)
 import math
 a=math.atan2(Y-y,X-x)
 s.path(f'M{X-10*math.cos(a-.52):.1f} {Y-10*math.sin(a-.52):.1f}L{X} {Y}L{X-10*math.cos(a+.52):.1f} {Y-10*math.sin(a+.52):.1f}',c,3)
 s.text((x+X)/2,(y+Y)/2-12,edgeid+' '+status_letter(e['status']),15,c,700,'middle')
def landscape(ru,dark):
 t=lambda e,r:r if ru else e
 s=SVG(1100,dark,t('Public capability landscape','Карта публичных возможностей'),t('All 28 logical capabilities in six research groups, selected typed relationships. Not deployed services.','Все 28 логических возможностей в шести исследовательских группах, выбранные типизированные связи. Не развёрнутые сервисы.'))
 s.head('02 / '+t('PUBLIC RECONSTRUCTION','ПУБЛИЧНАЯ РЕКОНСТРУКЦИЯ'),t('What the investigation found','Что удалось найти в исследовании'),t('28 capabilities · 6 groups · 36 relations · 13 opaque boundaries','28 возможностей · 6 групп · 36 связей · 13 непрозрачных границ'))
 status_line(s,ru)
 y=192;w=348;xs=(42,426,810);seen=[]
 for g,x in zip(('G01','G02','G03'),xs):seen+=card(s,g,x,y,w,312,ru)
 # Only actual catalogue edges; cross-group placement is an analytical summary.
 route(s,'I04',390,285,426,285);route(s,'I08',774,285,810,285);route(s,'I11',810,390,774,390)
 s.text(42,540,t('Selected links','Выбранные связи'),25,s.fg,700)
 for j,(iid,en,r) in enumerate([('I04','V03→V05 · possible derived data','V03→V05 · производные данные'),('I08','V06→V10 · possible query context','V06→V10 · контекст запроса'),('I11','V12→V07 · configured action','V12→V07 · разрешённое действие')]):
  x=42+j*384;s.text(x,574,iid+' '+status_letter(edges[iid]['status']),20,status_color(s,edges[iid]['status']),700)
  s.text(x,602,t(en,r),19,s.muted)
 s.path('M42 620H1158',s.rule,1)
 # Governance is horizontal: contextual selected authorization and lineage links.
 s.rect(42,640,1116,176,s.panel,s.rule,10)
 s.text(62,672,'G04 / '+t('CROSS-CUTTING','СКВОЗНОЙ КОНТУР'),19,s.blue,700)
 s.text(62,709,titles['G04'][1 if ru else 0],29,s.fg,700)
 for j,n in enumerate([n for n in nodes if nodes[n]['group']=='G04']):
  x=62+(j%3)*366;y=750+(j//3)*37;s.text(x,y,n+'  '+lang(labels[n],ru),21,s.fg)
 seen += [n for n in nodes if nodes[n]['group']=='G04']
 s.text(62,843,t('I16 H: V15→V06 authorization scope   ·   I19 D: V03→V16 lineage metadata','I16 H: V15→V06 область доступа   ·   I19 D: V03→V16 метаданные происхождения'),19,s.muted)
 for g,x in [('G05',42),('G06',618)]:
  seen+=card(s,g,x,861,540,184,ru)
 s.text(62,1073,t('I22 U: V18→V19 bridge unknown  ·  I27 H: V21→V04 possible reconnect','I22 U: V18→V19 связь неизвестна  ·  I27 H: V21→V04 возможное переподключение'),19,s.muted)
 assert sorted(seen)==sorted(nodes)
 return s.finish()
def public_flow(ru,dark):
 t=lambda e,r:r if ru else e
 s=SVG(880,dark,t('Selected functional connections','Выбранные функциональные связи'),t('A possible logical composition of public contracts with exact relation IDs and statuses. Not an observed runtime sequence.','Возможная логическая композиция публичных контрактов с точными ID и статусами связей. Не наблюдённая трасса.'))
 s.head('01 / '+t('PUBLIC RECONSTRUCTION','ПУБЛИЧНАЯ РЕКОНСТРУКЦИЯ'),t('How data can become an action','Как данные могут стать действием'),t('Selected relations from the 36-interface catalogue; no universal execution sequence.','Выборка из 36 связей; универсальная последовательность исполнения не доказана.'))
 status_line(s,ru)
 positions={'V01':(42,205),'V02':(330,205),'V03':(618,205),'V05':(906,205),'V22':(906,395),'V06':(618,395),'V10':(330,395),'V12':(42,395),'V07':(42,585)}
 names={'V01':('Connectors','Подключения'),'V02':('Dataset','Набор данных'),'V03':('Pipeline','Конвейер'),'V05':('Index','Индекс'),'V22':('Object backend','Backend'),'V06':('Object query','Запрос'),'V10':('AIP assistant','Ассистент AIP'),'V12':('Tools','Инструменты'),'V07':('Object action','Действие')}
 desc={'V01':('Acquire records','Принять записи'),'V02':('Versioned data','Версии данных'),'V03':('Transform / check','Преобразовать'),'V05':('Coordinate index','Координация индекса'),'V22':('Object representation','Объектные данные'),'V06':('Read permitted view','Разрешённое чтение'),'V10':('Configured context','Заданный контекст'),'V12':('Configured function','Заданная функция'),'V07':('Scoped effects','Ограниченный эффект')}
 w=252; h=120
 for n,(x,y) in positions.items():
  g=nodes[n]['group'];s.rect(x,y,w,h,s.panel,s.rule,10);s.text(x+18,y+28,n+' / '+g,19,s.blue,700);s.text(x+18,y+63,lang(names[n],ru),27,s.fg,700);s.text(x+18,y+93,lang(desc[n],ru),20,s.muted)
 # Unique selected route arrows with typed status and exact endpoints.
 for eid in ('I02','I03','I04','I06','I07','I08','I10','I11'):
  e=edges[eid];a,b=positions[e['source']],positions[e['target']]
  if a[1]==b[1]:
   if a[0]<b[0]:route(s,eid,a[0]+w,a[1]+h/2,b[0],b[1]+h/2)
   else:route(s,eid,a[0],a[1]+h/2,b[0]+w,b[1]+h/2)
  else:
   x=a[0]+w/2;route(s,eid,x,a[1]+h,x,b[1])
 s.rect(330,585,828,120,s.panel,s.rule,10)
 s.text(350,620,t('Cross-cutting contracts','Сквозные контракты'),25,s.fg,700)
 s.text(350,652,t('I13 D  V08→V05  •  stream updates      I16 H  V15→V06  •  permission scope','I13 D  V08→V05  •  поток      I16 H  V15→V06  •  область доступа'),20,s.muted)
 s.text(350,683,t('I12 D  V07→V05  •  edits in indexed view; no global transaction','I12 D  V07→V05  •  изменения в индексе; не глобальная транзакция'),20,s.muted)
 s.rect(42,745,1116,91,s.panel,s.rule,10)
 s.text(62,775,t('SEPARATE SOFTWARE DELIVERY LOOP','ОТДЕЛЬНЫЙ КОНТУР ПОСТАВКИ ПО'),19,s.blue,700)
 s.text(62,809,t('V18 release workflow   ·   I22 U (unidentified bridge)   ·   V19 Apollo Hub/Spoke','V18 выпуск ресурсов   ·   I22 U (мост неизвестен)   ·   V19 Apollo Hub/Spoke'),23,s.fg)
 return s.finish()

def own_design(ru,dark):
 t=lambda e,r:r if ru else e
 s=SVG(1160,dark,t('PALPATINE reference architecture','Собственная архитектура PALPATINE'),t('Our five logical blocks, separate external model and cross-cutting assurance. Specification only, not a deployed system.','Пять собственных логических блоков, отдельная внешняя модель и сквозной контроль. Спецификация, не развёрнутая система.'))
 s.head('04 / OWN DESIGN',t('Our independent architecture','Наша собственная архитектура'),t('Five logical blocks · 14 design planes · specified, not implemented as a platform','5 логических блоков · 14 проектных плоскостей · не реализованная платформа'))
 # External interaction and model call; explicit trust boundary.
 # External participants and boundaries (software design, not vendor systems).
 for x,title,sub,col in [(42,t('Users & systems','Пользователи'),t('Scoped request','Запрос по цели'),s.blue),(327,t('Sources','Источники'),t('Data and evidence','Данные и свидетельства'),s.blue),(612,t('External model','Внешняя модель'),t('No write authority','Нет прав записи'),s.amber),(897,t('Tools / compute','Инструменты'),t('Scoped I/O','Разрешённый вызов'),s.muted)]:
  s.rect(x,160,260,92,s.panel,s.rule,8);s.text(x+18,194,title,26,s.fg,700);s.text(x+18,225,sub,19,col)
 w=260;xs=(42,327,612,897);yy=300;hh=332
 names=[('01',t('Interface','Интерфейс'),[t('Applications','Приложения'),t('API contracts','API-контракты'),t('SDK / schema','SDK / схемы')]),('02',t('Knowledge','Знание'),[t('Data / observations','Данные / наблюдения'),t('Evidence','Свидетельства'),t('Claims / belief','Утверждения / оценки'),t('Ontology / query','Онтология / запросы'),t('Derived views','Проекции')]),('03',t('Intelligence','Интеллект'),[t('Context compiler','Сборка контекста'),t('Agent runtime','Среда агента'),t('Model gateway','Шлюз моделей'),t('Planner','Планировщик')]),('04',t('Execution','Исполнение'),[t('Workflow','Процессы'),t('Tools / compute','Инструменты'),t('Action coordinator','Координатор действий'),t('Branches / scenarios','Ветки / сценарии')])]
 for x,(num,name,items) in zip(xs,names):
  s.rect(x,yy,w,hh,s.panel,s.rule,10);s.text(x+18,yy+34,num+' / SPEC',20,s.blue,700);s.text(x+18,yy+78,name,31,s.fg,700)
  for j,v in enumerate(items):
   s.text(x+18,yy+119+j*44,v,21,s.fg);s.path(f'M{x+18} {yy+136+j*44}H{x+w-18}',s.rule,1)
 # Linear arrows are own-design logical flows, not deployed calls.
 for x in xs[:-1]:s.arrow(x+w,466,x+w+25,466,s.blue)
 s.arrow(172,252,172,298,s.blue)
 s.arrow(457,252,457,298,s.blue)
 s.arrow(715,298,715,252,s.amber);s.arrow(766,252,766,298,s.amber);s.text(615,282,t('Context','Контекст'),17,s.amber);s.text(780,282,t('Candidate','Кандидат'),17,s.amber)
 s.arrow(1008,298,1008,252,s.muted);s.arrow(1045,252,1045,298,s.muted)
 s.path('M1027 632V655H457V632',s.green,3,'7 5');s.text(742,688,t('Verified outcome may inform knowledge; UNKNOWN stops admission','Проверенный исход может уточнить знание; UNKNOWN блокирует допуск'),20,s.green,700,'middle')
 s.rect(42,715,1116,168,s.panel,s.rule,10)
 s.text(62,750,'05 / SPEC  ·  '+t('CONTROL & ASSURANCE','КОНТРОЛЬ И ПРОВЕРКА'),23,s.amber,700)
 for j,v in enumerate([t('IAM / policy / privacy','IAM / политики / приватность'),t('Budget / resource control','Бюджет / ресурсы'),t('Audit / evaluation / recovery','Аудит / оценка / восстановление'),t('Deployment / federation','Поставка / федерация')]):
  x=62+(j%2)*555;y=790+(j//2)*48;s.text(x,y,v,24,s.fg)
 s.text(42,930,t('Authority, versions and ownership constrain each block. No model writes to canonical state.','Права, версии и владение ограничивают все блоки. У модели нет прямой записи.'),23,s.muted)
 s.rect(42,955,1116,112,s.panel,s.rule,10)
 s.text(62,988,t('Four parallel views of our state — not four databases','Четыре параллельных представления — не четыре базы'),24,s.fg,700)
 for j,lab in enumerate([t('Resources','Ресурсы'),t('Objects / actions','Объекты / действия'),t('Dependencies','Зависимости'),t('Execution / outcomes','Исполнение / исходы')]):s.text(62+j*272,1035,lab,22,s.blue,700)
 s.text(42,1117,t('Executable subset: finite models + fixed local mock scenario. Full architecture remains a design.','Исполняемый срез: конечные модели и локальная условная трасса. Полный проект не реализован.'),23,s.muted)
 return s.finish()

PAYLOADS = {'I01': ('Sample stock record', 'Пример записи склада'), 'I02': ('Record → dataset', 'Запись → набор данных'), 'I03': ('Transform input', 'Вход преобразования'), 'I04': ('Derived datasource', 'Производные данные'), 'I05': ('Index schema/config', 'Схема / настройка индекса'), 'I06': ('Indexed representation', 'Индексированное представление'), 'I07': ('Query representation', 'Данные для запроса'), 'I08': ('Query context', 'Контекст запроса'), 'I09': ('Session/retrieval context', 'Контекст сессии / поиска'), 'I10': ('Configured tool inputs', 'Входы инструмента'), 'I11': ('Allowed object action', 'Разрешённое действие'), 'I12': ('Edits in index view', 'Изменения в индексе'), 'I13': ('Configured stream updates', 'Обновления потока'), 'I14': ('Project compute usage', 'Вычисления проекта'), 'I15': ('Identity/group information', 'Идентичность / группы'), 'I16': ('Query authorization scope', 'Доступ к запросу'), 'I17': ('Action permission scope', 'Полномочие действия'), 'I18': ('Effect/action request', 'Запрос действия'), 'I19': ('Build checks and lineage', 'Проверки / происхождение'), 'I20': ('Retention policy', 'Политика хранения'), 'I21': ('Sample config revision', 'Пример версии конфигурации'), 'I22': ('Unidentified bridge', 'Неизвестный мост'), 'I23': ('Sample plan/report', 'Пример плана / отчёта'), 'I24': ('Mapped source data', 'Сопоставленные данные'), 'I25': ('Configured action data sync', 'Синхронизация действий'), 'I26': ('Incoming action data', 'Входящие данные действий'), 'I27': ('Local subset on reconnect', 'Подмножество при подключении'), 'I28': ('Object subscription', 'Подписка на объекты'), 'I29': ('Evaluation context', 'Контекст оценки'), 'I30': ('Sample inventory query', 'Пример результата запроса'), 'I31': ('Sample reviewed request', 'Пример согласованного запроса'), 'I32': ('Possible automation', 'Возможная автоматизация'), 'I33': ('Typed identifier', 'Типизированный ID'), 'I34': ('Configured model asset', 'Настроенный ресурс модели'), 'I35': ('Versioned release package', 'Пакет версии выпуска'), 'I36': ('Project access boundary', 'Граница доступа проекта')}
assert set(PAYLOADS)==set(edges)

def full_index(ru,dark):
 t=lambda e,r:r if ru else e
 s=SVG(1575,dark,t('Full interface register','Полный реестр интерфейсов'),t('All 36 relations grouped by canonical status. Endpoints are logical capability or illustrative actor IDs.','Все 36 связей сгруппированы по статусу. Концы — ID логических возможностей или условных участников.'))
 s.head('03 / '+t('RELATION INDEX','РЕЕСТР СВЯЗЕЙ'),t('All 36 typed relations','Все 36 типизированных связей'),t('Endpoint IDs correspond to the public map; these are not observed network calls.','ID концов соответствуют публичной карте; это не наблюдённые сетевые вызовы.'))
 status_line(s,ru)
 def box(k,x,y,items):
  c=status_color(s,k);h=88+len(items)*51
  s.rect(x,y,540,h,s.panel,s.rule,8)
  titles={'DOCUMENT_DESCRIPTION_ONLY':t('Documented descriptions','Описанные контракты'),'HYPOTHESIS':t('Bounded hypotheses','Ограниченные гипотезы'),'ILLUSTRATIVE_ONLY':t('Illustrative only','Только примеры'),'UNKNOWN':t('Unknown boundary','Неизвестная граница')}
  s.text(x+20,y+31,status_letter(k)+' / '+str(len(items)),20,c,700);s.text(x+20,y+64,titles[k],28,s.fg,700)
  for j,e in enumerate(items):
   yy=y+106+j*51;s.text(x+22,yy-9,e['id'],20,c,700);s.text(x+105,yy-9,e['source']+' → '+e['target'],24,s.fg,700);s.text(x+105,yy+12,lang(PAYLOADS[e['id']],ru),18,s.muted)
   if j<len(items)-1:s.path(f'M{x+22} {yy+20}H{x+518}',s.rule,1)
  return h
 left=190;right=190;seen=[]
 for k in ('DOCUMENT_DESCRIPTION_ONLY','HYPOTHESIS','ILLUSTRATIVE_ONLY','UNKNOWN'):
  items=[e for e in interfaces if e['status']==k]
  if k=='DOCUMENT_DESCRIPTION_ONLY':left+=box(k,42,left,items)+18
  else:right+=box(k,618,right,items)+18
  seen += [e['id'] for e in items]
 assert sorted(seen)==sorted(edges)
 # Actor legend: names retained as actor roles rather than physical systems.
 s.text(42,1465,t('A01 Operator   A02 Software maintainer   A03 Managed environment   A04 Peer enrollment','A01 Оператор   A02 Сопровождение ПО   A03 Среда управления   A04 Внешний участник'),22,s.muted)
 s.text(42,1508,t('D = documented description only. H = bounded reconstruction. I = illustrative. U = unknown.','D = описание контракта; H = гипотеза; I = иллюстрация; U = неизвестно.'),22,s.muted,700)
 s.text(42,1540,t('No relation is evidence of a universal vendor transaction or private topology.','Ни одна связь не доказывает универсальную транзакцию или скрытую топологию.'),22,s.muted)
 return s.finish()

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--write',action='store_true');a=ap.parse_args();out={}
 for name,fn in [('public-flow',public_flow),('public-landscape',landscape),('reference-design',own_design),('interface-index',full_index)]:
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
 print(json.dumps({'status':'PASS','figures':4,'variants':len(out),'capability_nodes':len(nodes),'typed_relation_rows':len(edges),'scope':'public reconstructed catalog and separate own-design topology; no new canonical evidence'}))
if __name__=='__main__':main()
