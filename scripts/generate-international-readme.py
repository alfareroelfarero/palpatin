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
  p=r'\b(?:[SOCU]-\d{2,3}|T\d{2})\b'
  a=collections.Counter(re.findall(p,row['en']));b=collections.Counter(re.findall(p,row['ru']))
  need(a==b,'reference ID parity '+row['id'])
  refs=row['links']
  for x in refs:
   path=x['path'].split('#')[0];rp=Path(path);need(not rp.is_absolute() and '..' not in rp.parts and (root/rp).resolve().is_relative_to(root.resolve()),'unsafe section link '+path);need((root/rp).exists(),'missing section link '+path)
  parity.append({'id':row['id'],'heading_en':row['heading_en'],'heading_ru':row['heading_ru'],'metric_ids':dict(l),'evidence_and_trace_id_occurrences':dict(a),'shared_link_targets':[x['path'] for x in refs],'scientific_fact_ids':row.get('fact_ids',[]),'status':'STRUCTURAL_PARITY'})
 for lang in ('en','ru'):
  ru=lang=='ru';heading='heading_'+lang
  out=pic('cover',lang,'PALPATINE — скульптурный трон решений, художественная метафора управления и связей, не техническая схема.' if ru else 'PALPATINE — sculptural decision throne, a visual metaphor for control and relationships, not a technical diagram.')
  out+='\n<p align="center">\n  <a href="'+('README.md"'+'>English' if ru else 'README.ru.md"'+'>Русский')+'</a> · <a href="docs/visual-atlas/README.md">'+('Научный атлас' if ru else 'Scientific atlas')+'</a> · <a href="docs/EVIDENCE_MAP.md">'+('Свидетельства' if ru else 'Evidence')+'</a>\n</p>\n'
  route_labels=('Публичная карта','Наш проект','EWTAR','Математика','Пример','Запуск','Трасса') if ru else ('Public map','Own design','EWTAR','Math','Example','Run','Trace')
  route='\n'+('**Навигация:** ' if ru else '**Explore:** ')+' · '.join(f'[{label}](#{anchor(blocks[i-1][heading])})' for i,label in zip((3,5,14,18,4,19,6),route_labels))+'\n'
  order=[1,3,5,14,2,15,16,17,18,4,19,6,7,8,9,10,11,12,13,20]
  for i in order:
   row=blocks[i-1]
   if i==7:out+='\n## '+('Контракты собственного проекта (спецификации)' if ru else 'Own-design contracts (specifications)')+'\n'
   level='#' if i==1 else ('###' if 7<=i<=13 or i in (15,16,17) else '##')
   out+=f'\n<a id="{row["id"].lower()}"></a>\n\n{level} {row[heading]}\n\n'+subst(row[lang],m).strip()+'\n'
   if i in (3,5):
    charts=[('public-flow','Selected typed public relations, not observed runtime.','Выбранные типизированные публичные связи, не наблюдённая трасса.'),('public-landscape','All 28 capabilities in six reconstructed functional groups.','Все 28 возможностей в шести реконструированных функциональных группах.')] if i==3 else [('reference-design','Independent reference architecture: five blocks, control and external boundaries.','Собственный проект: пять блоков, контроль и внешние границы.')]
    suffix='-ru' if ru else ''
    for key,en_alt,ru_alt in charts:
     target=f'docs/editorial/architecture/{key}{suffix}'
     out+=f'\n<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{target}-dark.svg">\n  <img src="{target}.svg" width="100%" alt="{ru_alt if ru else en_alt}">\n</picture>\n\n[{("Полноразмерная схема" if ru else "Full-size diagram")}]({target}.svg)\n'
    if i==3:
     target=f'docs/editorial/architecture/interface-index{suffix}'
     out+='\n<details>\n<summary>'+('Все 36 типизированных связей (полный визуальный реестр)' if ru else 'All 36 typed relations (full visual register)')+'</summary>\n\n'
     out+=f'<picture>\n <source media="(prefers-color-scheme: dark)" srcset="{target}-dark.svg">\n <img src="{target}.svg" width="100%" alt="{("Полный реестр 36 связей с ID, статусами и данными" if ru else "Complete register of 36 relations with IDs, statuses and payload descriptions")}">\n</picture>\n\n[{("Полноразмерный реестр" if ru else "Full-size register")}]({target}.svg)\n\n</details>\n'
   if i in (6,4,14):
    key,alt_en,alt_ru={6:('architecture','Six phases of the normal 18-transition synthetic trace, separate software delivery loop.','Шесть фаз штатной условной трассы из 18 переходов, отдельно цикл поставки ПО.'),4:('decision','Stock curves for WAIT and SPLIT; 240 unmet versus zero at h96.','Кривые запасов: дефицит 240 против нуля к часу 96.'),14:('evidence','Separate evidence and own-design model tracks, five epistemic kinds.','Раздельные линии публичных свидетельств и собственных моделей, пять видов знания.')}[i]
    suffix='-ru' if ru else ''
    out+=f'\n<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="docs/editorial/figures/{key}{suffix}-dark.svg">\n  <img src="docs/editorial/figures/{key}{suffix}.svg" width="100%" alt="{alt_ru if ru else alt_en}">\n</picture>\n'
   if row['id']=='B06':
    out+='\n<details>\n<summary>'+('Историческая иллюстрация обслуживания — не текущий сценарий' if ru else 'Historical maintenance illustration — not the current case')+'</summary>\n\n'+pic('map',lang,'Прежняя условная схема обслуживания; не реальный рабочий процесс Palantir.' if ru else 'Historic illustrative maintenance schematic; not an actual Palantir workflow.')+'\n</details>\n'
   if row['id']=='B18':
    out+='\n'+pic('retraction',lang,'Конечный эксперимент с удалением основания, ложная поддержка только в заданном пространстве.' if ru else 'Finite seed-retraction experiment; unsupported warm results apply only to the enumerated domain.')
   if row['id']=='B19':
    out+='\n```sh\ngit clone https://github.com/alfareroelfarero/palpatin.git\ncd palpatin\npython3 scripts/quickstart.py'+(' --lang ru' if ru else '')+'\n```\n\n'
    out+=('**Результат:**' if ru else '**Output:**')+'\n\n```text\nWAIT  | h72:   0 | h96: 960 | '+('дефицит: 240' if ru else 'unmet: 240')+'\nSPLIT | h72: 480 | h96: 720 | '+('дефицит: 0' if ru else 'unmet: 0')+'\n```\n'
    out+='\n['+('Открыть офлайн-экспозицию (скачать HTML)' if ru else 'Open the offline exhibition (download HTML)')+'](docs/exhibition/index.html) · ['+('Полная проверка' if ru else 'Full verification')+'](docs/repo-engineering/README.md)\n'
    out+='\n<details>\n<summary>'+('Команды полной проверки' if ru else 'Full reproducibility commands')+'</summary>\n\n```sh\npython3 scripts/validate_all.py --log /tmp/palpatine-test-log.json\nnode research/unified-core-run-suite.mjs\n```\n\n</details>\n'
   if row['links']:
    out+='\n'+('Подробнее: ' if ru else 'Explore: ')+' · '.join(f'[{x[lang]}]({x["path"]})' for x in row['links'])+'\n'
   if row['id']=='B01':out+=route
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
