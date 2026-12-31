#!/usr/bin/env python3
"""Read-only check or isolated projection of 20 semantic blocks and shared metrics.
No network, no vendor implementation claims, no release lock or canonical data mutation."""
from pathlib import Path
import argparse,collections,html,json,re,hashlib,sys
sys.dont_write_bytecode=True
from readme_chapters import chapters
from readme_atlas_diagrams import diagram_sections
from readme_atlas_ewtar import ewtar_sections
ROOT=Path(__file__).resolve().parents[1]
def load(root,p):return json.loads((root/p).read_text(encoding='utf-8'))
def need(x,msg):
 if not x:raise ValueError(msg)
def metrics(root):
 e=load(root,'evidence/manifest.json');sc=load(root,'evidence/source-index.json')['sources'];ob=load(root,'evidence/observations.json')['observations'];cl=load(root,'reconstruction/CLAIMS.json')['claims'];un=(root/'reconstruction/UNKNOWNS.md').read_text();f=load(root,'docs/reader-paths/scenario_fixtures.json');tr=load(root,'docs/reader-paths/scenario_trace.json');s=load(root,'reconstruction/system/system_map.json');at=load(root,'docs/visual-atlas/atlas_catalog.json');bm=load(root,'methodology/benchmark-control/scoring.json')['OSS'];replay=load(root,'evidence/model-replay-local.json');ep=next(x['output'] for x in replay['results'] if x['name']=='epistemic');acc=load(root,'docs/agent-lifecycle/scenario_tests/acceptance_result.json');levels=load(root,'docs/reader-paths/reading_map.json');g=load(root,'reconstruction/provenance/evidence_graph.json');tm=load(root,'docs/agent-lifecycle/agent_states.json')
 stat=collections.Counter(o['status'] for o in ob);cs=collections.Counter(x['status'] for x in cl)
 need(e['public_source_count']==len(sc) and e['observations_count']==len(ob) and e['reviewed_observations_count']==stat['PUBLISHED_CONTRACT_OBSERVED'] and e['proposed_observations_count']==stat['PROPOSED_SOURCE_OBSERVATION'],'evidence manifest mismatch')
 need(bm['baseline']['mechanism']['correct']==bm['ewtar']['mechanism']['correct'] and bm['baseline']['mechanism']['N']==bm['ewtar']['mechanism']['N'],'stored benchmark parity changed; editorial review needed')
 model_count=sum(x['path'].endswith('-model.mjs') for x in e['models']);need(model_count==replay['passed']==replay['total'],'model inventory mismatch')
 wait=f['checkpoint_results']['WAIT'];split=f['checkpoint_results']['SIMULATED_SPLIT']
 wh={x['hour']:x for x in wait};sh={x['hour']:x for x in split};h=f['planning_horizon_hours'];end=f['comparison_horizon_hours']
 receipt=[x for x in f['alternative_schedules'] if x['id']=='SIMULATED_SPLIT'][0]['receipts'];need(len({x['quantity'] for x in receipt})==1,'split not equal; review needed')
 rows={}
 def add(key,value,path,pointer,scope):rows[key]={'value':value,'path':path,'locator':pointer,'scope':scope}
 em='evidence/manifest.json';fp='docs/reader-paths/scenario_fixtures.json';rp='evidence/model-replay-local.json';bp='methodology/benchmark-control/scoring.json'
 for k,v,p in [('sources',e['public_source_count'],'/public_source_count'),('observations',e['observations_count'],'/observations_count'),('reviewed',e['reviewed_observations_count'],'/reviewed_observations_count'),('proposed',e['proposed_observations_count'],'/proposed_observations_count'),('models',model_count,'/models filter -model.mjs (runner excluded)'),('cutoff',e['evidence_cutoff'],'/evidence_cutoff'),('review_date',e['edition'],'/edition')]:add(k,v,em,p,'manifest describes bounded public research, not private implementation')
 add('baseline_sources',sum(x['baseline_member'] is True for x in sc),'evidence/source-index.json','/sources filter baseline_member','initial public pointers; not independent roots')
 # Scope counts come from immutable registry, not a new verification.
 add('claims',len(cl),'reconstruction/CLAIMS.json','/claims','registered claims')
 add('hypotheses',cs['HYPOTHESIS'],'reconstruction/CLAIMS.json','/claims filter status HYPOTHESIS','unchanged hypotheses')
 add('claim_unknowns',cs['UNKNOWN'],'reconstruction/CLAIMS.json','/claims filter status UNKNOWN','registered UNKNOWN claims, not broad U questions')
 add('unknowns',len(re.findall(r'^## U-\d+',un,re.M)),'reconstruction/UNKNOWNS.md','U-xx headings','separate open gaps')
 for k,n in [('components','components'),('interfaces','interfaces'),('opaque','opaque_boundaries'),('groups','groups')]:add(k,s['counts'][n],'reconstruction/system/system_map.json','/counts/'+n,'logical capabilities/interfaces, not physical topology')
 add('graph_nodes',g['counts']['node_total'],'reconstruction/provenance/evidence_graph.json','/counts/node_total','local provenance graph projection')
 add('graph_edges',g['counts']['edge_total'],'reconstruction/provenance/evidence_graph.json','/counts/edge_total','not actual runtime calls')
 add('exhibits',len(at['figures']),'docs/visual-atlas/atlas_catalog.json','/figures','new scientific illustrations')
 add('legacy_exhibits',len(at['legacy_figures']),'docs/visual-atlas/atlas_catalog.json','/legacy_figures','historical figures')
 add('trace_steps',len(tr['steps']),'docs/reader-paths/scenario_trace.json','/steps','synthetic trace, no vendor runtime')
 add('reader_levels',len(levels['levels']),'docs/reader-paths/reading_map.json','/levels','reading goals, not measured')
 add('mock_cases',acc['cases'],'docs/agent-lifecycle/scenario_tests/acceptance_result.json','/cases','local mock only')
 add('mock_passed',acc['passing'],'docs/agent-lifecycle/scenario_tests/acceptance_result.json','/passing','local mock only')
 for k,v,p in [('initial_stock',f['t0_stock'],'/t0_stock'),('rate',f['demand_sheets_per_hour'],'/demand_sheets_per_hour'),('order_qty',f['delay_notice']['quantity'],'/delay_notice/quantity'),('risk_h',h,'/planning_horizon_hours'),('delay_h',f['delay_notice']['eta_hour'],'/delay_notice/eta_hour'),('original_h',f['original_promise']['arrival_hour'],'/original_promise/arrival_hour'),('split_qty',receipt[0]['quantity'],'/alternative_schedules/1/receipts/0/quantity'),('unmet_wait',wh[end]['unmet_demand_cumulative'],'/checkpoint_results/WAIT/last/unmet_demand_cumulative'),('unmet_split',sh[end]['unmet_demand_cumulative'],'/checkpoint_results/SIMULATED_SPLIT/last/unmet_demand_cumulative'),('stock_split_h72',sh[h]['stock_after_receipt'],'/checkpoint_results/SIMULATED_SPLIT/at planning_horizon_hours/stock_after_receipt'),('stock_split_h96',sh[end]['stock_after_receipt'],'/checkpoint_results/SIMULATED_SPLIT/last/stock_after_receipt')]:add(k,v,fp,p,'CARTON-DEMO fictional assumptions/calculations')
 for k,q in [('benchmark_correct','correct'),('benchmark_known','N'),('benchmark_abstained','abstained'),('benchmark_unresolved','key_unresolved')]:add(k,bm['baseline']['mechanism'][q],bp,'/OSS/baseline/mechanism/'+q,'both arms equal; exploratory packet constrained NOT_BLIND; no superiority or equivalence')
 for k,q in [('model_graphs','graphs'),('model_retractions','retractions'),('model_unsupported','cyclicFalseSupport'),('model_basecases','baseCases')]:add(k,ep[q],rp,'/results[name=epistemic]/output/'+q,'finite stated graph domain; not actual platform rate')
 add('model_comparisons',ep['baseCases']+ep['retractions'],rp,'/results[name=epistemic]/output/baseCases+retractions','finite stated graph domain')
 add('stock_wait_h72',wh[72]['stock_after_receipt'],fp,'/checkpoint_results/WAIT hour 72','synthetic stock after receipts')
 add('stock_wait_h96',wh[96]['stock_after_receipt'],fp,'/checkpoint_results/WAIT hour 96','synthetic stock after receipts')
 add('vendor_sources',sum(x['root_id']=='ROOT-PALANTIR' for x in sc),'evidence/source-index.json','/sources filter root_id ROOT-PALANTIR','shared publisher')
 return rows
PAT=re.compile(r'\{\{([a-z0-9_]+)\}\}')
def subst(text,m):
 need(isinstance(text,str),'text must be string')
 def f(ma):
  k=ma[1];need(k in m,'unknown metric '+k);return str(m[k]['value'])
 out=PAT.sub(f,text);need('{{' not in out and '}}' not in out,'unresolved metric');return out
def anchor(title):return re.sub(r'[^\w -]','',title.lower()).replace(' ','-')
def release_badges(version, root):
 # Derive the runtime labels from the checked-in workflow; no static success claim.
 ci=(root/'.github/workflows/validate.yml').read_text(encoding='utf-8')
 python=re.search(r"python-version: '([^']+)'",ci).group(1)
 node=re.search(r"node-version: '([^']+)'",ci).group(1)
 labels=[('EDITION',version,102),('PYTHON',python,108),('NODE.JS',node,134)]
 x=0; parts=['<svg xmlns="http://www.w3.org/2000/svg" width="356" height="28" viewBox="0 0 356 28" role="img" aria-labelledby="title desc"><title id="title">PALPATINE '+html.escape(version)+'; Python '+html.escape(python)+'; Node.js '+html.escape(node)+'</title><desc id="desc">Edition and configured reproducibility runtimes; not a CI result.</desc>']
 for label,value,w in labels:
  parts.append(f'<rect x="{x}" y="1" width="{w}" height="26" rx="4" fill="#242A31" stroke="#64717E"/><rect x="{x+1}" y="2" width="4" height="24" rx="2" fill="#74A8E8"/>')
  parts.append(f'<text x="{x+11}" y="17.5" font-family="Arial, Liberation Sans, sans-serif" font-size="10" font-weight="700" fill="#D6DEE5">{label}</text><text x="{x+w-8}" y="18" text-anchor="end" font-family="monospace" font-size="12" font-weight="700" fill="#FFFFFF">{html.escape(value)}</text>')
  x+=w+6
 parts.append('</svg>')
 return ('\n'.join(parts)+'\n').encode('utf-8')

def render(root,c):
 m=metrics(root); blocks=c['blocks'];need([x['id'] for x in blocks]==[f'B{i:02d}' for i in range(1,21)],'20 stable blocks')
 results={};parity=[]
 for row in blocks:
  l=collections.Counter(PAT.findall(row['en']));r=collections.Counter(PAT.findall(row['ru']))
  need(l==r,'metric placeholder parity '+row['id']+str((l,r)))
  for k in l:need(k in m,'unknown metric '+k)
  # Explicit registered evidence IDs and step IDs, not matching translated prose alone.
  p=r'\b(?:[SOCU]-\d{2,3}|[TI]\d{2})\b'
  a=collections.Counter(re.findall(p,row['en']));b=collections.Counter(re.findall(p,row['ru']))
  need(a==b,'reference ID parity '+row['id'])
  refs=row['links']
  for x in refs:
   path=x['path'].split('#')[0];rp=Path(path);need(not rp.is_absolute() and '..' not in rp.parts and (root/rp).resolve().is_relative_to(root.resolve()),'unsafe section link '+path);need((root/rp).exists(),'missing section link '+path)
  parity.append({'id':row['id'],'heading_en':row['heading_en'],'heading_ru':row['heading_ru'],'metric_ids':dict(l),'evidence_and_trace_id_occurrences':dict(a),'shared_link_targets':[x['path'] for x in refs],'scientific_fact_ids':row.get('fact_ids',[]),'status':'STRUCTURAL_PARITY'})
 for lang in ('en','ru'):
  ru=lang=='ru'
  heading='heading_'+lang
  def tr(en,rus):
   return rus if ru else en
  def links(i):
   return ' · '.join(f'[{x[lang]}]({x["path"]})' for x in blocks[i-1]['links'])
  def fold(title,content):
   return f'<details>\n<summary>{title}</summary>\n\n{content.strip()}\n\n</details>'
  def code(body,kind='sh'):
   return f'```{kind}\n{body}\n```'
  def val(key):
   return m[key]['value']
  sections=[]
  def add(item):
   sections.append(item.strip())
  def section(i,level=2):
   row=blocks[i-1]
   ids=[row['id'].lower()]
   if 'alias_'+lang in row:
    ids.append(row['alias_'+lang])
   if 'previous_'+lang in row:
    ids.append(row['previous_'+lang])
   if i==1:
    ids.append('palpatine')
   if i==3:
    ids.append(tr('how-to-read-the-map','как-читать-карту'))
   if i==1 and not ru:
    ids.append('inside-palantirs-public-architecture')
   anchors='\n'.join(f'<a id="{a}"></a>' for a in ids)
   return f'{anchors}\n\n{"#"*level} {row[heading]}\n\n'+subst(row[lang],m).strip()
  def linked(i,level=2):
   return section(i,level)+'\n\n'+links(i)

  book=chapters(ru)
  def plate(src,alt,dark=None,compact=False,width='100%'):
   dark=dark or src.replace('.svg','-dark.svg')
   lines=['<picture>']
   for small in ([True,False] if compact else [False]):
    for theme,path in [('dark',dark),('light',src)]:
     media=f'(prefers-color-scheme: {theme})'
     if small:
      media='(max-width: 640px) and '+media
      path=path.replace('-dark.svg','-compact-dark.svg') if theme=='dark' else path.replace('.svg','-compact.svg')
     lines.append(f'  <source media="{media}" srcset="{path}">')
   lines.extend([f'  <img src="{src}" width="{width}" alt="{html.escape(alt,quote=True)}">','</picture>'])
   return '\n'.join(lines)
  def show(key,en,rus):
   return plate(f'docs/editorial/guide/{lang}/{key}.svg',tr(en,rus),compact=True)
  add(plate('docs/plates/palpatine-banner-light.webp',
            tr('PALPATINE. A sculptural throne in a radial gallery.','PALPATINE. Скульптурный трон в окружении радиальных галерей.'),
            'docs/plates/palpatine-banner-dark.webp'))
  first=section(1,1).split('\n\n')
  need(len(first)==6,'opening structure changed')
  add(first[0]+'\n<a id="'+anchor(blocks[0][heading])+'"></a>\n\n# '+tr('PALPATINE — Architecture Atlas','PALPATINE — архитектурный атлас'))
  add(first[2])
  example=first[3]
  localized=tr('', '.ru')
  walk=f'docs/atlas-v2/walk{localized}.md'
  gallery=f'docs/atlas-v2/gallery{localized}.md'
  guide=f'docs/atlas-v2/relations{localized}.md'
  nav=[tr('**[Русский](README.ru.md)**','**[English](README.md)**')]
  for target,label in [
    (blocks[18][heading],tr('Run','Запуск')),
    (blocks[2][heading],tr('Palantir map','Карта Palantir')),
    (blocks[4][heading],tr('Design','Архитектура')),
    (book['related'].splitlines()[0][3:],tr('Related projects','Аналоги')),
    (book['models'].splitlines()[0][3:],tr('17 models','17 моделей')),
    (blocks[1][heading],tr('Evidence','Источники')),
    (blocks[13][heading],tr('EWTAR 2.0','EWTAR 2.0'))]:
   nav.append(f'[{label}](#{anchor(target)})')
  nav.append(tr('[Technology](#technology-map)','[Технологии](#technology-map)'))
  add(' · '.join(nav))
  edition_match=re.search(r'^# .*?Edition (\d+\.\d+(?:\.\d+)?)\b',(root/'RELEASE.md').read_text(encoding='utf-8'),re.M)
  need(edition_match,'release edition missing')
  edition=edition_match.group(1)
  results['docs/editorial/guide/atlas-badges.svg']=release_badges(edition,root)
  add('<img src="docs/editorial/guide/atlas-badges.svg" width="356" alt="'+tr('Edition '+edition+'; Python 3.12; Node.js 24.24.0','Редакция '+edition+'; Python 3.12; Node.js 24.24.0')+'">')
  add(tr('[![Main branch CI](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml) · Public main status; not a candidate test.',
         '[![CI ветки main](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/alfareroelfarero/palpatin/actions/workflows/validate.yml) · Статус опубликованной main, не черновика.'))
  atlas=diagram_sections(ru,root)

  add(tr(f'**[Executable EWTAR 2.0](methodology/ewtar2/README.md) · [Applied study](reconstruction/ewtar2-application/README.md) · [Edition {edition}](RELEASE.md)**',
         f'**[Исполняемый EWTAR 2.0](methodology/ewtar2/README.md) · [Применение метода](reconstruction/ewtar2-application/README.md) · [Редакция {edition}](RELEASE.md)**'))
  add(tr('**Research atlas · three different layers of evidence**','**Исследовательский атлас · три разных уровня результата**'))
  add(tr(
    f"| Research layer | Inspect the result |\n| --- | --- |\n| **Public reconstruction** | [{val('components')} capabilities / {val('groups')} groups](#b03) · [{val('interfaces')} logical relationships](docs/atlas-v2/relations.md) |\n| **Own reference design** | [67 proposed logical contracts](specs/README.md) · [Ownership and memory](#b05) |\n| **Executable research** | [{val('models')} finite models](#b18) · [{val('mock_passed')}/{val('mock_cases')} local mock cases](docs/agent-lifecycle/scenario_tests/acceptance_result.json) |",
    f"| Уровень | Посмотреть результат |\n| --- | --- |\n| **Реконструкция** | [{val('components')} функций / {val('groups')} групп](#b03) · [{val('interfaces')} логических связей](docs/atlas-v2/relations.ru.md) |\n| **Авторский проект** | [67 проектных контрактов](specs/README.md) · [Владение и память](#b05) |\n| **Исполняемые модели** | [{val('models')} конечных моделей](#b18) · [{val('mock_passed')}/{val('mock_cases')} локальных сценариев](docs/agent-lifecycle/scenario_tests/acceptance_result.json) |"))
  add(tr(f"**Evidence ledger:** [{val('sources')} source pointers](evidence/source-index.json) · [{val('observations')} observations](evidence/observations.json) ({val('reviewed')} reviewed, {val('proposed')} proposed) · [{val('graph_nodes')} records / {val('graph_edges')} relations](reconstruction/provenance/evidence_graph.json). 13 later documentary observations from 12 public pages are a separate overlay.",
         f"**Реестр свидетельств:** [{val('sources')} ссылок](evidence/source-index.json) · [{val('observations')} наблюдений](evidence/observations.json) ({val('reviewed')} сверены, {val('proposed')} предложены) · [{val('graph_nodes')} записей / {val('graph_edges')} связей](reconstruction/provenance/evidence_graph.json). 13 наблюдений из 12 позднее прочитанных публичных страниц составляют отдельный слой."))
  add(tr("> [!IMPORTANT]\n> This is a public-document investigation and an independent civilian design with executable finite models. It is not Palantir's source code, a deployed platform or proof of its closed architecture.",
         "> [!IMPORTANT]\n> Это исследование публичных документов, собственный гражданский проект и исполняемые конечные модели. Это не исходный код Palantir, не развёрнутая платформа и не доказательство её закрытого устройства."))
  add(tr('**[Explore the offline exhibition](docs/exhibition/README.md)**: download the HTML and open it locally to inspect an interactive evidence graph and decision walkthrough. Or try the runnable example below.',
         '**[Изучить офлайн-экспозицию](docs/exhibition/README.md)**: скачайте HTML и откройте локально интерактивный граф свидетельств и ход решения. Или продолжите знакомство на примере ниже.'))
  add(example)
  add(show('outcome','One change. R13 recovers a receipt, R11 stops with the result unknown.',
           'Заказ изменён один раз. В R13 подтверждение найдено, в R11 результат неизвестен.'))
  add('\n\n'.join(first[-2:]))
  add(tr("""- **[Compare two plans](#reproduce)** — why did a full warehouse still mean 240 sheets of unmet demand?
- **[Trace the lost reply](#what-the-tool-did-and-what-the-caller-knows)** — which run recovered the receipt?
- **[Remove the only source](#experiment)** — can two claims keep each other alive?""",
         """- **[Сравнить два графика](#воспроизведение)** — почему полный склад скрыл дефицит в 240 листов?
- **[Проследить потерю ответа](#что-сделал-инструмент-и-что-об-этом-знает-агент)** — когда агент смог восстановить подтверждение?
- **[Убрать единственный источник](#эксперимент)** — смогут ли два утверждения поддерживать друг друга?"""))
  add(section(19))
  add(code('git clone https://github.com/alfareroelfarero/palpatin.git\ncd palpatin\ngit rev-parse HEAD\npython3 scripts/quickstart.py'+tr('',' --lang ru')))
  add(tr('For a citation or exact replay, retain the printed commit SHA; if replaying a different pinned result, check out its exact commit first. Previous editions: [2.6](https://github.com/alfareroelfarero/palpatin/tree/f2eb68423c1f3d011ef97d454293342fa2a839e2) and historically frozen [2.5](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843).',
         'Для цитирования и точного повторения сохраните напечатанный SHA. Если воспроизводите другую зафиксированную редакцию, сначала переключитесь локально на её точный коммит. Предыдущие редакции: [2.6](https://github.com/alfareroelfarero/palpatin/tree/f2eb68423c1f3d011ef97d454293342fa2a839e2) и историческая зафиксированная [2.5](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843).'))
  label=tr('unmet','дефицит')
  rows=[f"{name.upper():5} | h72: {val('stock_'+name+'_h72'):>3} | h96: {val('stock_'+name+'_h96'):>3} | {label}: {val('unmet_'+name)}" for name in ('wait','split')]
  add(code('\n'.join(rows),'text'))
  add(tr('The two result rows show stock at hours 72 and 96 and cumulative unmet demand.',
         'В двух строках показаны остатки на 72-м и 96-м часах и накопленный дефицит.'))
  add(links(19))
  add(section(4,3))
  add(show('decision','The wait plan runs dry at hour 72. The split plan still has 480 sheets.','На 72-м часу в варианте WAIT картон закончился. В варианте SPLIT осталось 480 листов.'))
  add(links(4))
  add(book['lab'])
  lead,steps=section(6,3).split('\n\n|',1)
  add(lead)
  add(show('receipts','Denial stops dispatch. A lost reply prompts a lookup. An interruption can leave the outcome unknown.',
           'Отказ блокирует отправку. При потере ответа агент сверяет статус. При остановке результат может остаться неизвестным.'))
  add(code('python3 scripts/quickstart.py --json\n'+'\n'.join('python3 -X utf8 docs/agent-lifecycle/scenario_simulator/simulate.py --fault '+f for f in ('deny_review','lost_receipt','abort_after_commit'))))
  add(tr('Compare the JSON fields for tool calls, effects, status checks and memory. The simulator can count effects even when the caller cannot see the receipt.',
         'Сопоставьте в JSON число вызовов, изменений, сверок и записей в памяти. Симулятор считает изменения даже тогда, когда агент не видит подтверждения.'))
  add(book['cases'])
  add('### '+tr('The 18 transitions in a normal run','18 переходов штатного сценария'))
  add('|'+steps)
  add(links(6))
  add(fold(tr('Explore the native sequence and state machine (Mermaid)','Раскрыть последовательность и автомат состояний (Mermaid)'),atlas['lifecycle']))
  before,after=section(3).split('\n\n### ',1)
  add(before)
  add(tr('Follow the numbered connections from the connector to the action. A dashed line marks a hypothesis. Use the connection number to find the corresponding row in the interface matrix.',
         'Проследите путь от подключения данных до действия. Пунктир обозначает гипотезу. По номеру связи можно найти соответствующую запись в матрице интерфейсов.'))
  add(show('public-flow','One possible path from records through queries to actions. Software delivery is separate.',
           'Возможный путь от записей через запросы к объектам до действий. Поставка ПО показана отдельно.'))
  add(links(3))
  title,rest=after.split('\n\n',1)
  add('### '+title)
  add(show('interfaces','An object query feeding the assistant is hypothetical. Tool configuration is described.',
           'Передача данных от запроса ассистенту предполагается. Настройка инструмента описана.'))
  add(rest)
  add('**['+tr('Trace all 36 relationships to sources','Проследить все 36 связей до источников')+']('+guide+')** · [O-003](docs/EVIDENCE_MAP.md#o-003) · [O-063](docs/EVIDENCE_MAP.md#o-063) · [Apollo](docs/EVIDENCE_MAP.md#o-004)')
  add(book['catalog'])
  add(atlas['overview'])
  add(section(5))
  add(show('decision-map','Ten stages from intent to memory, including a stop when a receipt is missing.',
           'Десять этапов от вопроса до памяти. Без подтверждения процесс останавливается.'))
  add('**['+tr('Follow the ten stages and choose an outcome','Пройти десять этапов и выбрать исход')+']('+walk+')** · '+links(5))
  add(tr('The ten stages explain the design. The 18 transitions above are the simulator’s event log. For example, authorization and execution span proposal review, a record of intent and a mock tool call.',
         'Десять этапов объясняют устройство системы. Восемнадцать переходов выше показывают журнал симулятора. Например, за согласованием и исполнением стоят проверка предложения, запись намерения и вызов условного инструмента.'))
  add(show('reference-design','Five responsibilities, shared controls and feedback after verification.',
           'Пять блоков, общие проверки и обратная связь после сверки результата.'))
  add(fold(tr('Explore the proposed decision loop (Mermaid)','Раскрыть проектный контур решения (Mermaid)'),atlas['design']))
  for i in (8,9,13,10,11,7,12):
   add(linked(i,3))
  add('<a id="technology-map"></a>\n\n## '+tr('Technology and implementation map','Карта технологий и реализации'))
  add(tr(
      "| Technology | Status and purpose | Entry point |\n| --- | --- | --- |\n| Python 3.12 | Executed: finite logic, planning, synthetic simulator and verification | [EWTAR](methodology/ewtar2/core.py) · [Simulator](docs/agent-lifecycle/scenario_simulator/simulate.py) |\n| Node.js 24.24.0 / JavaScript | Executed: finite formal model replay; browser-local exhibition | [Model suite](research/unified-core-run-suite.mjs) · [Exhibition](docs/exhibition/README.md) |\n| JSON / JSON Schema / jsonschema | Executed: input contracts, structured evidence, validation | [Schema tests](methodology/validator_tests/README.md) · [Source index](evidence/source-index.json) |\n| SHA-256 / deterministic serialization | Executed: integrity lock and reproducible projection; not cryptographic source authentication | [Release lock](repo_manifest.json) · [Verifier](scripts/release_manifest.py) |\n| SVG / WebP, Markdown, Mermaid and LaTeX | Documentation, diagrams and mathematical notation | [Atlas](docs/visual-atlas/README.md) · [Reader guide](docs/READING_GUIDE.md) |\n| GitHub Actions | Public main branch automated validation | [Workflow](.github/workflows/validate.yml) |",
      "| Технология | Статус и назначение | Вход в код |\n| --- | --- | --- |\n| Python 3.12 | Реализовано: конечная логика, планирование, симулятор и проверки | [EWTAR](methodology/ewtar2/core.py) · [Симулятор](docs/agent-lifecycle/scenario_simulator/simulate.py) |\n| Node.js 24.24.0 / JavaScript | Реализовано: повтор конечных моделей, локальная браузерная экспозиция | [Запуск моделей](research/unified-core-run-suite.mjs) · [Экспозиция](docs/exhibition/README.md) |\n| JSON / JSON Schema / jsonschema | Реализовано: форматы входа, реестр данных и проверка схем | [Тесты схем](methodology/validator_tests/README.md) · [Источники](evidence/source-index.json) |\n| SHA-256 / детерминированная сериализация | Реализовано: контроль целостности и воспроизводимые проекции, не подлинность источника | [Реестр файлов](repo_manifest.json) · [Проверка](scripts/release_manifest.py) |\n| SVG / WebP, Markdown, Mermaid и LaTeX | Документация, схемы и математическая нотация | [Атлас](docs/visual-atlas/README.md) · [Путеводитель](docs/READING_GUIDE.md) |\n| GitHub Actions | Автоматическая проверка опубликованной main | [Workflow](.github/workflows/validate.yml) |"))
  add(tr('**Proposed, not deployed:** a single-node-first modular monolith, a transactional PostgreSQL-class store (engine/version undecided), durable queue and isolated parser. No production database, LLM, microservices, vector cluster, vendor deployment or real external action is running in this repository. [V0 profile](architecture/implementation/v0-profile.md).',
         '**Запроектировано, но не развёрнуто:** модульный монолит с одним основным узлом, транзакционное хранилище класса PostgreSQL (конкретная СУБД и версия не выбраны), очередь и изолированный парсер. В репозитории не запущены промышленная БД, LLM, микросервисы, векторный кластер, система Palantir или реальное внешнее действие. [Профиль V0](architecture/implementation/v0-profile.md).'))
  add(fold(tr('Inspect the actual synthetic tool boundary (JSON)','Посмотреть реальную границу условного инструмента (JSON)'),
     tr('These fields are present in the local receipt subset. Complete contract, input identity, hash semantics and limits are in the linked file.', 'Эти поля входят в локальную модель подтверждения. Полный контракт, идентификация входа, правила хеширования и ограничения — в указанном файле.')+'\n\n'+code(json.dumps(load(root,'docs/agent-lifecycle/executable_subset.json')['actual_receipt']['constant_values'],ensure_ascii=False,indent=2),'json')+'\n\n[Executable subset](docs/agent-lifecycle/executable_subset.json) · [Spec catalog](specs/README.md)'))
  add(book['related'])
  parts=section(18).split('\n\n',3)
  add('\n\n'.join(parts[:3]))
  add(show('cycle','After the source disappears, the previous result can keep A and B alive in a cycle.',
           'После исчезновения источника прошлый результат может удержать два утверждения в цикле.'))
  add(parts[3])
  add(tr('Suppose a supplier is marked reliable because a plan assumes an on-time delivery. If that assumption came from the reliability label, neither record independently supports the other. The graph experiment isolates this pattern with four vertices.',
         'Представьте, что поставщика считают надёжным, потому что в плане стоит доставка вовремя. Но срок в план внесли именно из-за отметки о надёжности. У двух записей нет независимого основания. Эксперимент с четырьмя вершинами позволяет разобрать такую зависимость.'))
  add(code('node research/unified-core-epistemic-model.mjs\npython3 scripts/recount_atlas.py'))
  add(links(18))
  model_title,model_body=book['models'].split('\n\n',1)
  add(model_title)
  add(tr('The plates show all seventeen recorded counts with their individual denominators. They visualize separate finite spaces, not a shared benchmark or vendor failure rate.',
         'Атлас показывает все семнадцать результатов с индивидуальными знаменателями. Это разные конечные пространства, а не общий бенчмарк и не частота отказов Palantir.'))
  add(plate(f'docs/editorial/guide/{lang}/atlas-results.svg',tr('Seventeen bounded-model counts, each with a separate denominator; exact results follow in tables.','Семнадцать результатов конечных моделей с отдельными знаменателями; точные значения в таблицах ниже.'),compact=True))
  add(model_body)
  add('**['+tr('Open the assumptions and interpretation for each experiment','Открыть условия и разбор каждого эксперимента')+']('+gallery+')**')
  add(linked(2))
  for i in (15,16,17,14):
   add(linked(i,3))
  add(ewtar_sections(ru))
  add('## '+tr('How to review the study','Как перепроверить исследование'))
  add(tr("""1. **Check a claim.** Open [C-009](reconstruction/falsification/hypothesis_cards/C-009.md), read [O-002](docs/EVIDENCE_MAP.md#o-002) and look for a guarantee about what a reader sees during a failure.
2. **Check a result.** Compare the [graph model](research/unified-core-epistemic-model.mjs) with the [separate Python calculation](scripts/recount_atlas.py). Check the denominator as well as the count.
3. **Check the scope.** The [executable subset](docs/agent-lifecycle/executable_subset.json) describes what runs locally. The [V0 profile](architecture/implementation/v0-profile.md) describes proposed work. No production service or live integration is included.""",
  """1. **Проверьте гипотезу.** Откройте [C-009](reconstruction/falsification/hypothesis_cards/C-009.md), прочитайте [O-002](docs/EVIDENCE_MAP.md#o-002) и найдите, что гарантировано читателю при сбое. Какое наблюдение позволило бы различить две версии?
2. **Проверьте число.** Сопоставьте [модель графа](research/unified-core-epistemic-model.mjs) с [отдельной реализацией на Python](scripts/recount_atlas.py). Сравните и число нарушений, и количество рассмотренных случаев.
3. **Проверьте границы.** В [описании симулятора](docs/agent-lifecycle/executable_subset.json) перечислено, что работает локально. [Профиль V0](architecture/implementation/v0-profile.md) описывает проект следующей реализации. Промышленного сервиса и подключения к поставщику в репозитории нет."""))
  add(tr('The model suite uses Node.js alone. For the full audit, use a clean checkout and a new log path outside the repository. Tested with Python 3.12.16, Node.js 24.24.0 and jsonschema 4.26.0.',
         'Для запуска моделей достаточно Node.js. Для полной проверки нужна чистая копия проекта и новое имя журнала за её пределами. Проверено с Python 3.12.16, Node.js 24.24.0 и jsonschema 4.26.0.'))
  add(code('node research/unified-core-run-suite.mjs\npython3 -m venv ../palpatine-env\n../palpatine-env/bin/python -m pip install -r methodology/validator_tests/requirements.txt\n../palpatine-env/bin/python scripts/validate_all.py --log ../palpatine-check.json'))
  add(tr('[Setup including Windows](docs/repo-engineering/README.md) · [Reproduction notes](research/REPRODUCTION.md) · [Complete repository map](docs/REPOSITORY_MAP.md)',
         '[Настройка, включая Windows](docs/repo-engineering/README.md) · [Воспроизведение моделей](research/REPRODUCTION.md) · [Карта репозитория](docs/REPOSITORY_MAP.md)'))
  add(links(1))
  add(tr('[Technical diagrams](docs/editorial/guide/README.md)','[Подробные схемы](docs/editorial/guide/README.md)'))
  prior='docs/plates/map'+tr('','-ru')
  legacy='docs/plates/retraction'+tr('','-ru')
  add(fold(tr('Additional figures and earlier examples','Дополнительные схемы и ранние примеры'),
    '\n\n'.join([tr('Maintenance example','Пример обслуживания')+f' · [Light]({prior}.svg) · [Dark]({prior}-dark.svg)',
                 tr('Retraction graph','Граф отзыва')+f' · [Light]({legacy}.svg) · [Dark]({legacy}-dark.svg)']+
                [f'[{tr(en,rus)}](docs/editorial/{folder}/{key}'+tr('','-ru')+'.svg)' for folder,key,en,rus in [
                 ('architecture','public-landscape','Capability map','Карта функций'),
                 ('architecture','interface-index','Interface index','Указатель интерфейсов'),
                 ('figures','architecture','Simulation trace','Шаги симуляции'),
                 ('figures','evidence','Evidence and experiments','Источники и эксперименты')]])))
  add(linked(20))
  add('**['+tr('Back to the top','Вернуться к началу')+'](#'+anchor(blocks[0][heading])+')**')
  out='\n\n'.join(sections)+'\n'
  need(all(out.count(f'id="b{i:02}"')==1 for i in range(1,21)),'missing or repeated block')

  headings=[anchor(r[heading]) for r in blocks]
  need(len(set(headings))==20 and set(c['legacy_anchors']['RU' if ru else 'EN'])<=set(headings),'duplicate/lost compatibility heading')
  need([re.findall(r'\bT\d{2}\b',r[lang]) for r in blocks if r['id']=='B06']==[[f'T{i:02}' for i in range(1,19)]],'agent trace sequence mismatch')
  results['README.ru.md' if ru else 'README.md']=out.encode('utf-8')
 paritydoc={'schema_version':1,'scope':'Same 20 sections, source-derived metric placeholders, IDs and common links; semantic equivalence requires independent editorial review, not inferred from token parity. No vendor implementation claim.','metrics':m,'blocks':parity,'legacy_anchors':c['legacy_anchors'],'semantic_review':c.get('semantic_review',{})}
 results['docs/editorial/translation_parity.json']=(json.dumps(paritydoc,ensure_ascii=False,indent=2)+'\n').encode()
 return results
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--root',type=Path,default=ROOT);a.add_argument('--output-dir',type=Path);args=a.parse_args();root=args.root.resolve();c=load(root,'docs/editorial/readme_content.json');outputs=render(root,c)
 if args.output_dir:
  d=args.output_dir.resolve();need(not d.is_relative_to(root),'output directory must be outside repository');need(not d.exists() or not any(d.iterdir()),'output directory must be fresh or empty')
  for p,body in outputs.items():x=d/p;x.parent.mkdir(parents=True,exist_ok=True);x.write_bytes(body)
  status='PASS'
 else:
  drift=[p for p,v in outputs.items() if not (root/p).is_file() or (root/p).read_bytes()!=v];need(not drift,'projection drift: '+str(drift));status='PASS'
 print(json.dumps({'status':status,'blocks':20,'metrics':len(metrics(root)),'outputs':len(outputs),'scope':'local editorial structure, not translation certification or public truth'},ensure_ascii=False))
if __name__=='__main__':main()
