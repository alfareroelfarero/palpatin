#!/usr/bin/env python3
"""Read-only check or isolated projection of 20 semantic blocks and shared metrics.
No network, no vendor implementation claims, no release lock or canonical data mutation."""
from pathlib import Path
import argparse,collections,html,json,re,hashlib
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
def pic(key,lang,alt):
 if key=='cover':
  return f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/palpatine-banner-dark.webp">\n  <img src="docs/plates/palpatine-banner-light.webp" width="100%" alt="{html.escape(alt,quote=True)}">\n</picture>\n'
 suffix='-ru' if lang=='ru' else '';return f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="docs/plates/{key}{suffix}-dark.svg">\n  <img src="docs/plates/{key}{suffix}.svg" width="100%" alt="{html.escape(alt,quote=True)}">\n</picture>\n'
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
  def figure(key,en,rus):
   folder='architecture' if key in ('public-flow','public-landscape','reference-design','interface-index') else 'figures'
   src=f'docs/editorial/{folder}/{key}'+tr('','-ru')
   alt=html.escape(tr(en,rus),quote=True)
   return (f'<a href="{src}.svg"><picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{src}-dark.svg">\n'
           f'  <img src="{src}.svg" width="100%" alt="{alt}">\n</picture></a>')
  def code(body,kind='sh'):
   return f'```{kind}\n{body}\n```'
  def val(key):
   return m[key]['value']
  sections=[]
  def add(item):
   sections.append(item.strip())
  add(pic('cover',lang,tr('PALPATINE. A sculptural throne framed by radial passages.','PALPATINE. Скульптурный трон в окружении радиальных галерей.')))
  nav=[tr('<a href="README.ru.md">Русский</a>','<a href="README.md">English</a>')]
  localized=tr('', '.ru')
  walk=f'docs/atlas-v2/walk{localized}.md'
  gallery=f'docs/atlas-v2/gallery{localized}.md'
  guide=f'docs/atlas-v2/relations{localized}.md'
  nav.append(f'<a href="{guide}">'+tr('36 relationships','36 связей')+'</a>')
  nav.append(f'<a href="{walk}">'+tr('Explore decisions','Пройти путь решения')+'</a>')
  nav.append(f'<a href="{gallery}">'+tr('17 models','17 моделей')+'</a>')
  for i,label in [(18,tr('Findings','Результаты')),(19,tr('Run demo','Запуск')),(2,tr('Evidence','Источники'))]:
   nav.append(f'<a href="#{anchor(blocks[i-1][heading])}">{label}</a>')
  add('<p align="center">\n  '+' · '.join(nav)+'\n</p>')
  def section(i,level=2):
   row=blocks[i-1]
   ids=[row['id'].lower()]
   if 'alias_'+lang in row:
    ids.append(row['alias_'+lang])
   if 'previous_'+lang in row:
    ids.append(row['previous_'+lang])
   anchors='\n'.join(f'<a id="{a}"></a>' for a in ids)
   return f'{anchors}\n\n{"#"*level} {row[heading]}\n\n'+subst(row[lang],m).strip()
  def linked(i,level=2):
   return section(i,level)+'\n\n'+links(i)

  add(section(1,1))
  example='docs/atlas-v2/interfaces'+tr('','-ru')
  alt=tr('Object query to AIP assistant is hypothetical. Configured tool use is described. Both cite O-003 and O-063.',
         'Передача данных ассистенту AIP — гипотеза. Вызов инструмента описан. Обе связи ссылаются на O-003 и O-063.')
  add(f'<a href="{guide}"><picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{example}-dark.svg">\n  <img src="{example}.svg" width="100%" alt="{alt}">\n</picture></a>')
  add('**['+tr('Trace all 36 relationships to sources','Проследить все 36 связей до источников')+']('+guide+')** · '+links(1))
  add(section(3))
  add('[O-003](docs/EVIDENCE_MAP.md#o-003) · [O-063](docs/EVIDENCE_MAP.md#o-063) · [Apollo](docs/EVIDENCE_MAP.md#o-004)')
  add(fold(tr('Trace a possible route from data to actions. Read the second row right to left.',
              'От данных до действия. Второй ряд схемы читайте справа налево.'),
           figure('public-flow','Possible public route. Apollo delivery is separate.','Возможный путь по публичным интерфейсам. Поставка через Apollo показана отдельно.')+'\n\n'+links(3)))
  add(fold(tr('Explore all capabilities and relationships','Посмотреть все функции и связи'),figure('public-landscape','All 28 capabilities grouped by function.','Все 28 функций по группам.')+'\n\n'+figure('interface-index','The 36 relationships with identifiers, status and payload.','Все 36 связей с идентификаторами, статусом и данными.')))
  add(section(5))
  main_map='docs/atlas-v2/decision-map'+tr('','-ru')
  alt=tr('Read data and object context, plan, authorize, execute, verify the receipt and evaluate before updating memory. If unresolved, stop.',
         'Запрос, данные, онтология, контекст, план, разрешение, исполнение, проверка, оценка и память. При неизвестном результате процесс останавливается.')
  add(f'<a href="{walk}"><picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{main_map}-dark.svg">\n  <img src="{main_map}.svg" width="100%" alt="{alt}">\n</picture></a>')
  add('['+tr('Explore the ten stages and choose an outcome','Пройти десять этапов и выбрать исход')+']('+walk+') · '+links(1))
  add(fold(tr('Five logical blocks and their responsibilities','Пять блоков и границы ответственности'),figure('reference-design','Control spans interface, knowledge, intelligence and execution. Only verified outcomes feed back into knowledge.','Контроль охватывает интерфейс, знания, интеллект и исполнение. Для обратной связи требуется проверка результата.')))
  add(links(5))
  add(fold(tr('Seven design decisions, from memory to permissions','Семь аспектов архитектуры от памяти до полномочий'),'\n\n'.join(linked(i,3) for i in range(7,14))))
  experiment=section(18)
  parts=experiment.split('\n\n',3)
  add('\n\n'.join(parts[:3]))
  cycle='docs/atlas-v2/cycle'+tr('','-ru')
  alt=tr('After the source of A is withdrawn, A and B support each other only when the previous result is reused.', 'После удаления источника A утверждения A и B удерживают друг друга только при старте с прежнего результата.')
  add(f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{cycle}-dark.svg">\n  <img src="{cycle}.svg" width="100%" alt="{alt}">\n</picture>')
  add(parts[3])
  add('**['+tr('Explore all 17 experiments','Все 17 экспериментов с кодом и результатами')+']('+gallery+')**')
  add(tr('Reproduce the graph example with Node.js or check all three results with the alternate Python implementation.','Воспроизведите пример с графом на Node.js или перепроверьте все три результата отдельной реализацией на Python.'))
  add(code('node research/unified-core-epistemic-model.mjs\npython3 scripts/recount_atlas.py'))
  add(links(18))
  add(fold(tr('Inspect the graph and reproduce all checks','Посмотреть граф и повторить все проверки'),
   pic('retraction',lang,tr('Finite experiment on circular support after removing a seed.','Эксперимент с циклической поддержкой после удаления основания.'))+'\n'+tr(
    'Tested with Python 3.12.16 and Node.js 24.24.0. The suite uses Node alone. The full audit also needs jsonschema 4.26.0. In a virtual environment, choose a new log path outside the repository for each run.',
    'Проверено на Python 3.12.16 и Node.js 24.24.0. Для моделей достаточно Node.js. Полная проверка также требует jsonschema 4.26.0. Используйте виртуальное окружение и каждый раз выбирайте новое имя журнала вне репозитория.')+'\n\n'+
    code('node research/unified-core-run-suite.mjs\npython3 -m pip install -r methodology/validator_tests/requirements.txt\npython3 scripts/validate_all.py --log ../palpatine-check.json')+
    '\n\n'+tr('[Verification guide](docs/repo-engineering/README.md) · [Reproduction notes](research/REPRODUCTION.md)','[Проверка репозитория](docs/repo-engineering/README.md) · [Воспроизведение моделей](research/REPRODUCTION.md)')))
  add(section(19))
  add(code('git clone https://github.com/alfareroelfarero/palpatin.git\ncd palpatin\npython3 scripts/quickstart.py'+tr('',' --lang ru')))
  label=tr('unmet','дефицит')
  rows=[f"{name.upper():5} | h72: {val('stock_'+name+'_h72'):>3} | h96: {val('stock_'+name+'_h96'):>3} | {label}: {val('unmet_'+name)}" for name in ('wait','split')]
  add(code('\n'.join(rows),'text'))
  add(tr('The two result rows show stock at hours 72 and 96 and cumulative unmet demand.',
         'В двух строках показаны остатки на 72-м и 96-м часах и накопленный дефицит.'))
  add(links(19))
  add(section(4,3))
  add(fold(tr('Compare inventory over time','Сравнить запас по часам'),figure('decision','WAIT runs out at hour 72. SPLIT has 480 sheets left at that point.','На 72-м часу у WAIT пустой склад, а у SPLIT остаётся 480 листов.')+'\n\n'+links(4)))
  lead,steps=section(6,3).split('\n\n|',1)
  add(lead)
  add(figure('receipts','Review denied, zero calls. Lost receipt, one call and one lookup. Interrupted after commit, one call and no confirmed outcome.',
             'Отказ до вызова. При потере подтверждения один вызов и одна проверка статуса. При остановке после записи один вызов и неизвестный результат.'))
  fault_commands=code('python3 scripts/quickstart.py --json\n'+'\n'.join('python3 docs/agent-lifecycle/scenario_simulator/simulate.py --fault '+f for f in ('deny_review','lost_receipt','abort_after_commit')))
  add(fold(tr('Replay the normal run and three failure cases','Повторить штатный запуск и три сбоя'),fault_commands+'\n\n'+tr(
   'Compare `state`, `mock_tool_attempts` and `reconcile_probes`. With `lost_receipt` the run ends in `COMPLETED` after one lookup. With `abort_after_commit` the mock records one effect, but the caller sees `UNKNOWN_RECEIPT` and `local_knowledge` stays empty.',
   'Сравните `state`, `mock_tool_attempts` и `reconcile_probes`. В случае `lost_receipt` одна проверка возвращает подтверждение, итог — `COMPLETED`. В случае `abort_after_commit` инструмент уже выполнил действие, но вызывающая сторона видит `UNKNOWN_RECEIPT`, а список `local_knowledge` остаётся пустым.')))
  add(fold(tr(f"Follow all {val('trace_steps')} steps of the normal run",f"Разобрать все {val('trace_steps')} шагов штатного сценария"),'|'+steps+'\n\n'+figure('architecture','The normal simulated path from request to verified local result.','Штатный путь симуляции от запроса до проверки результата.')+'\n\n'+links(6)))

  add(linked(2))
  add(linked(16,3))
  add(linked(14,3))
  add(fold(tr('Reviewed observations and open questions','Проверенные наблюдения и открытые вопросы'),'\n\n'.join(linked(i,3) for i in (15,17))+'\n\n'+figure('evidence','Public evidence and independent models answer different questions.','Публичные источники и собственные модели отвечают на разные вопросы.')))
  # Keep the original maintenance plate accessible without mixing it into CARTON-DEMO.
  prior='docs/plates/map'+tr('','-ru')
  add(fold(tr('Earlier maintenance example','Архивная схема обслуживания'),f'[{tr("Light","Светлая")}]({prior}.svg) · [{tr("Dark","Тёмная")}]({prior}-dark.svg)'))
  add(linked(20))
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
