(function (global) {
"use strict";
const RU = {
skip:"Перейти к содержанию",brandNote:"Независимая экспозиция · локальная версия",themeLight:"Светлая тема",themeDark:"Тёмная тема",staticOpen:"Текстовая версия",staticClose:"Скрыть текстовую версию",
heroEyebrow:"15 / Интерактивная экспозиция",heroTitle:"От свидетельства к решению.",heroBody:"Публичная документация, допустимые гипотезы и собственные математические модели — разные уровни знания. Проследите синтетический сценарий, исследуйте происхождение записи и сравните альтернативы.",
localBadge:"ТОЛЬКО ЛОКАЛЬНО",historical:"Срез гипотез: 23.08.2026 · чтение документов: 27.12.2026",boundary:"Не реализация Palantir и не подключение к её системам. Ни одна кнопка не производит внешнего действия.",
bootError:"Интерактив недоступен. Полностью читаемая текстовая версия приведена ниже.",legendTitle:"Уровни знания",fact:"Узкое утверждение из допущенного артефакта. Публичный контракт ≠ закрытая реализация.",indirect:"Наблюдаемый след с неопределённой связью с механизмом.",reconstruction:"Объяснение при явных допущениях и альтернативах.",hypothesis:"Проверяемый кандидат, не подтверждение.",unknown:"Недостаток различающих данных, не отсутствие механизма.",designResult:"Отдельное происхождение: собственное проектное решение или результат ограниченной модели, не доказательство о поставщике.",statusBoundary:"Статус доступа к источнику, статус проверки наблюдения и статус утверждения независимы.",
traceTitle:"Цепочка из 18 шагов",traceNote:"Вымышленная мастерская. Шаги только показывают логическую последовательность; это не наблюдаемые вызовы сервиса.",prev:"Назад",next:"Следующий шаг",stop:"Остановить",reset:"Сбросить",stopped:"Просмотр остановлен. Никаких внешних действий. Сброс вернёт T01.",running:"Ручной режим чтения. Автозапуска нет.",step:"Шаг",scenario:"Сценарий",failure:"Условие остановки (оригинал)",unknownField:"Неизвестное (оригинал)",docContext:"Документальный контекст (не подтверждение)",claimContext:"Гипотезы (только контекст)",ownContext:"Локаторы собственного дизайна",interfaceContext:"Иллюстративные/контекстные интерфейсы",noRows:"Нет записей в данном поле.",
simTitle:"Локальная модель запасов",simNote:"720 листов на старте, постоянный спрос 10 листов/час. Условные поставки происходят после спроса предыдущего часа. Дефицит не погашается задним числом.",schedule:"Гипотетический сценарий",waiting:"WAIT — 960 в h96",splitting:"SPLIT — 480 в h48 и h96",simulationHour:"Час после начала",stock:"Остаток",unmet:"Неудовлетворённый спрос",received:"Получено накопленно",chartSolid:"сплошная линия",chartDash:"пунктир",chartDesc:"Сплошная линия показывает запас, пунктир — неудовлетворённый спрос. Точные значения в числовых полях и таблице.",compare:"Сравнение фиксированных точек h72 и h96",scheduleName:"Ветка",hour:"Час",simBoundary:"Стоимость, доступность поставщика и реальные действия не моделируются; обе ветки — иллюстрации.",
graphTitle:"Карта происхождения",graphNote:"Фильтры изменяют только видимое представление. Рёбра не доказывают скрытый механизм. Выберите запись для просмотра статуса, источника и ограничений.",recordTitle:"Карточка записи",recordId:"Канонический ID",lookup:"Найти запись",notFound:"Запись не найдена в локальном корпусе.",original:"Поля ниже отображаются в исходной формулировке реестра. Не являются новым переводом или новым доказательством.",opened:"Открыта запись",status:"Статус проверки / доступа",kind:"Тип знания",origin:"Происхождение",scope:"Область",locator:"Локатор",root:"Корень происхождения",description:"Описание (оригинал)",limit:"Границы / ограничения",source:"Источник",relations:"Связанные записи (контекст, не доказательство)",alternatives:"Альтернативы",date:"Дата чтения / проверки",publication:"Дата публикации",eventDate:"Дата сообщения о событии",validFrom:"Начало применимости",validTo:"Конец применимости",unestablished:"Не установлено",noExternal:"Локальный текстовый локатор; внешние переходы отключены.",
timelineTitle:"Хронология публичных сообщений",timelineNote:"Дата сообщаемого события, публикации и чтения — разные вещи. Ни одна из них не является установленной датой внутреннего внедрения.",timelineOriginal:"Оригинальные описания событий; см. ограничения.",alternativesTitle:"Гипотезы и альтернативы",selectClaim:"Выбор канонического утверждения",altBoundary:"H0 означает недостаточное свидетельство; совместимость альтернативы с фактами не означает её истинность. Статусы не изменяются.",prediction:"Предсказание (оригинал)",falsifier:"Опровергатель (оригинал)",nextEvidence:"Следующее свидетельство (оригинал)",canonicalStatus:"Канонический статус",footer:"Локальный прототип PALPATINE — независимый исследовательский проект. Никаких внешних действий, доступа к закрытым системам, подтверждения развёртывания или научного превосходства."};
const EN = {
skip:"Skip to content",brandNote:"Independent exhibit · local edition",themeLight:"Light theme",themeDark:"Dark theme",staticOpen:"Text version",staticClose:"Hide text version",heroEyebrow:"15 / Interactive exhibit",heroTitle:"From evidence to decision.",heroBody:"Public documentation, admissible hypotheses and independent mathematical models are different kinds of knowledge. Trace a synthetic case, inspect provenance and compare alternatives.",localBadge:"LOCAL ONLY",historical:"Hypothesis cutoff: 2026-08-23 · document review: 2026-12-27",boundary:"Not a Palantir implementation or connection to its systems. No control performs an external action.",bootError:"Interactive view unavailable. A fully readable text version follows.",legendTitle:"Kinds of knowledge",fact:"Narrow assertion grounded in an admitted artifact. Public contract ≠ private implementation.",indirect:"Observed trace with uncertain relation to the mechanism.",reconstruction:"Explanation under stated assumptions and alternatives.",hypothesis:"Testable candidate, not confirmation.",unknown:"Missing discriminating evidence, not absence of a mechanism.",designResult:"Separate provenance: independent design or bounded model result, not vendor evidence.",statusBoundary:"Source access, observation review and claim verification status are independent.",
traceTitle:"The 18-step chain",traceNote:"Fictional workshop. The steps illustrate a logical sequence; they are not observed service calls.",prev:"Previous",next:"Next step",stop:"Stop",reset:"Reset",stopped:"Viewing stopped. No external actions. Reset returns to T01.",running:"Manual reading mode. No autoplay.",step:"Step",scenario:"Scenario",failure:"Stop condition (original)",unknownField:"Unknown (original)",docContext:"Documentary context (not confirmation)",claimContext:"Hypotheses (context only)",ownContext:"Independent design locators",interfaceContext:"Illustrative/contextual interfaces",noRows:"No records in this field.",
simTitle:"Local stock model",simNote:"720 sheets initially, constant demand of 10 sheets/hour. Conditional receipts occur after the preceding hour's demand. Unmet demand is not fulfilled retroactively.",schedule:"Hypothetical schedule",waiting:"WAIT — 960 at h96",splitting:"SPLIT — 480 at h48 and h96",simulationHour:"Hour since start",stock:"Stock",unmet:"Unmet demand",received:"Cumulative receipts",chartSolid:"solid line",chartDash:"dashed line",chartDesc:"Solid line shows stock, dashed line unmet demand. Exact values are in the numeric fields and table.",compare:"Comparison at fixed h72 and h96",scheduleName:"Branch",hour:"Hour",simBoundary:"Supplier feasibility, cost and real actions are not modeled; both branches are illustrations.",
graphTitle:"Provenance map",graphNote:"Filters change only the visible representation. Edges do not prove a hidden mechanism. Select a record to inspect status, source and limitations.",recordTitle:"Record detail",recordId:"Canonical ID",lookup:"Find record",notFound:"Record not found in the local corpus.",original:"Fields below preserve original registry wording; they are not new translations or new evidence.",opened:"Opened record",status:"Review / access status",kind:"Knowledge type",origin:"Origin",scope:"Scope",locator:"Locator",root:"Provenance root",description:"Description (original)",limit:"Boundaries / limitations",source:"Source",relations:"Related records (context, not proof)",alternatives:"Alternatives",date:"Retrieval / review date",publication:"Publication date",eventDate:"Reported event date",validFrom:"Valid from",validTo:"Valid to",unestablished:"Not established",noExternal:"Local textual locator; external navigation disabled.",
timelineTitle:"Chronology of public reports",timelineNote:"Reported-event, publication and retrieval dates are distinct. None is an established date of internal deployment.",timelineOriginal:"Original event descriptions; see limitations.",alternativesTitle:"Hypotheses and alternatives",selectClaim:"Select canonical claim",altBoundary:"H0 means insufficient evidence; compatibility does not establish truth. Statuses do not change.",prediction:"Prediction (original)",falsifier:"Falsifier (original)",nextEvidence:"Next evidence (original)",canonicalStatus:"Canonical status",footer:"Local PALPATINE prototype — independent research. No external actions, proprietary system access, deployment confirmation or claim of scientific superiority."};

function initial(){ return {lang:"ru",theme:"dark",step:0,stopped:false,hour:72,schedule:"WAIT",recordId:null,claim:"C-009",static:false}; }
function reduce(s, action, stepCount=18) {
 const next={...s}, a=action.type, value=action.value;
 switch(a){
  case "lang": if(value==="ru"||value==="en")next.lang=value; break;
  case "theme": next.theme=s.theme==="dark"?"light":"dark"; break;
  case "step": if(!s.stopped && Number.isInteger(value) && value>=0 && value<stepCount)next.step=value; break;
  case "prev": if(!s.stopped)next.step=Math.max(0,s.step-1); break;
  case "next": if(!s.stopped)next.step=Math.min(stepCount-1,s.step+1); break;
  case "stop": next.stopped=true; break;
  case "reset": next.stopped=false;next.step=0; break;
  case "hour": if(Number.isInteger(value)&&value>=0&&value<=96)next.hour=value;break;
  case "schedule": if(value==="WAIT"||value==="SIMULATED_SPLIT")next.schedule=value;break;
  case "record": next.recordId=typeof value==="string"?value:null;break;
  case "claim": if(typeof value==="string")next.claim=value;break;
  case "static": next.static=!s.static;break;
 }
 return next;
}
const api={initial,reduce,translations:{ru:RU,en:EN}};
if(typeof module!=="undefined"&&module.exports)module.exports=api;
global.PalpExhibit=api;
if(typeof document==="undefined")return;
const doc=document, $=id=>doc.getElementById(id);
let d, state=initial(), ctrl, records, steps, graph, claims, cases, timeline, fixture, valid=false, activeRecordButton=null;
const tx=k=>(state.lang==="ru"?RU:EN)[k]||k;
function el(tag, text, cls){
 const e=doc.createElement(tag);if(text!==undefined&&text!==null)e.textContent=String(text);if(cls)e.className=cls;return e;
}
function clear(node){while(node.firstChild)node.removeChild(node.firstChild);}
function append(parent,...children){children.forEach(child=>parent.appendChild(child));return parent;}
function arr(data,key){if(Array.isArray(data))return data;return data&&Array.isArray(data[key])?data[key]:[];}
function display(value){if(value===null||value===undefined||value==="")return tx("unestablished");return typeof value==="object"?JSON.stringify(value,null,2):String(value);}
function describe(parent,label,value){
 if(value===undefined)return;const wrap=el("div",null,"record-spec");const labelNode=el("dt",label), valueNode=el("dd");
 if(Array.isArray(value)){if(value.length){const list=el("ul");value.forEach(i=>list.appendChild(el("li",display(i))));valueNode.appendChild(list);}else valueNode.appendChild(el("p",tx("noRows")));}
 else if(value!==null&&typeof value==="object"){valueNode.appendChild(el("pre",display(value)));}
 else valueNode.appendChild(el("p",display(value)));
 append(wrap,labelNode,valueNode);parent.appendChild(wrap);
}
function recordButton(id, label) {const raw=records&&records.get(id)?.raw;const status=raw?.status||raw?.review_state||raw?.verification_status||raw?.access_status;const b=el("button",label||(status?id+" · "+status:id),"badge");b.type="button";b.dataset.recordId=id;b.addEventListener("click",()=>openRecord(id,true,b));return b;}
function idList(parent,label,ids){if(!ids.length)return;const heading=el("h4",label),box=el("div",null,"record-list"); [...new Set(ids)].forEach(id=>box.appendChild(recordButton(id)));append(parent,heading,box);}
function updateTranslations(){
 doc.documentElement.lang=state.lang;doc.documentElement.dataset.theme=state.theme;
 doc.querySelectorAll("[data-i18n]").forEach(node=>{node.textContent=tx(node.dataset.i18n);});
 $("theme-toggle").textContent=tx("themeDark");$("theme-toggle").setAttribute("aria-pressed",String(state.theme==="dark"));
 $("lang-ru").setAttribute("aria-pressed",String(state.lang==="ru"));$("lang-en").setAttribute("aria-pressed",String(state.lang==="en"));
 $("static-toggle").textContent=tx(state.static?"staticClose":"staticOpen");
 $("static-toggle").setAttribute("aria-expanded",String(state.static)); $("static-fallback").hidden=!state.static;
}
function apply(action){state=reduce(state,action,steps.length);}
function traceRender(keepFocus){
 const list=$("step-list"), detail=$("step-detail"), prev=$("step-prev"), next=$("step-next");
 const focused=keepFocus&&doc.activeElement&&doc.activeElement.dataset.stepIndex;
 clear(list);clear(detail);
 const current=steps[state.step];const title=step=>state.lang==="ru"?(step.title_ru||step.title):step.title;
 steps.forEach((s,i)=>{
  const b=el("button",s.id+" · "+title(s),"step-button"+(i===state.step?" active":""));b.type="button";b.dataset.stepIndex=String(i);
  if(i===state.step)b.setAttribute("aria-current","step");
  b.disabled=state.stopped;
  b.addEventListener("click",()=>{apply({type:"step",value:i});traceRender(true);});list.appendChild(b);
 });
 append(detail,el("p",tx("step")+" "+current.id+" / 18","eyebrow"),el("h3",title(current)),el("p",state.lang==="ru"?(current.example_ru||current.example):current.example),el("p",current.scope,"badge"));
 const dd=el("dl");describe(dd,tx("failure"),current.failure_or_stop);describe(dd,tx("unknownField"),current.scenario_unknown);detail.appendChild(dd);
 idList(detail,tx("docContext"),(current.documented_context||[]).flatMap(x=>[x.observation_id,x.source_id]));
 idList(detail,tx("claimContext"),(current.hypothesis_context||[]).map(x=>x.claim_id));
 idList(detail,tx("interfaceContext"),current.interface_context||[]);idList(detail,tx("unknownField"),current.unknowns||[]);
 if(current.own_design_context&&current.own_design_context.length){const dl=el("dl");describe(dl,tx("ownContext"),current.own_design_context);detail.appendChild(dl);}
 prev.disabled=state.stopped||state.step===0;next.disabled=state.stopped||state.step===steps.length-1;$("trace-stop").disabled=state.stopped;
 $("trace-status").textContent=tx(state.stopped?"stopped":"running");
 if(focused!==false&&focused!==undefined&&focused!==null){const b=list.querySelector('[data-step-index="'+focused+'"]');if(b&&!b.disabled)b.focus();}
}
function svg(tag, attrs, text){const n=doc.createElementNS("http://www.w3.org/2000/svg",tag);Object.entries(attrs||{}).forEach(([k,v])=>n.setAttribute(k,String(v)));if(text!==undefined)n.textContent=text;return n;}
function simulationRender(){
 const metrics=$("sim-metrics"), chart=$("sim-chart"), compare=$("compare-table"), out=$("hour-out");
 const calculate=global.PalpSim.calculate;const current=calculate(fixture,state.schedule,state.hour);
 $("sim-hour").value=String(state.hour);out.textContent="h"+state.hour;
 $("sim-hour").setAttribute("aria-valuetext",tx("hour")+" "+state.hour+"; "+tx("stock")+" "+current.stock+"; "+tx("unmet")+" "+current.unmet);
 doc.querySelectorAll('input[name="schedule"]').forEach(r=>r.checked=r.value===state.schedule);
 clear(metrics);
 [["stock",current.stock],["unmet",current.unmet],["received",current.received]].forEach(([key,value])=>append(metrics,append(el("div",null,"metric"),el("span",tx(key)),el("strong",display(value)))));
 const rows=global.PalpSim.timeline(fixture,state.schedule);
 const max=Math.max(1,...rows.map(v=>Math.max(v.stock,v.unmet))), L=48,R=622,T=15,B=192;
 const X=i=>L+i*(R-L)/96,Y=v=>B-v*(B-T)/max;
 clear(chart);
 append(chart,svg("title",{id:"sim-chart-title"},tx("simTitle")),svg("desc",{id:"sim-chart-desc"},tx("chartDesc")));
 append(chart,svg("line",{x1:L,x2:R,y1:B,y2:B,class:"axis"}),svg("line",{x1:L,x2:L,y1:T,y2:B,class:"axis"}));
 [0,24,48,72,96].forEach(i=>chart.appendChild(svg("text",{x:X(i),y:B+20,"text-anchor":"middle",class:"chart-text"},"h"+i)));
 [0,Math.floor(max/2),max].forEach(i=>chart.appendChild(svg("text",{x:L-6,y:Y(i)+4,"text-anchor":"end",class:"chart-text"},String(i))));
 ["stock","unmet"].forEach((key,i)=>chart.appendChild(svg("polyline",{points:rows.map((v,h)=>X(h)+","+Y(v[key])).join(" "),class:i===0?"stock-line":"unmet-line"})));
 chart.appendChild(svg("line",{x1:X(state.hour),x2:X(state.hour),y1:T,y2:B,class:"current-hour"}));
 clear(compare);
 const table=el("table"), caption=el("caption",tx("compare")),thead=el("thead"),tr=el("tr");
 [tx("scheduleName"),tx("hour"),tx("stock"),tx("unmet")].forEach(t=>{const th=el("th",t);th.scope="col";tr.appendChild(th);});thead.appendChild(tr);
 const tbody=el("tbody");["WAIT","SIMULATED_SPLIT"].forEach(s=>[72,96].forEach(h=>{const val=calculate(fixture,s,h);const row=el("tr");[s==="WAIT"?"WAIT":"SPLIT","h"+h,val.stock,val.unmet].forEach(v=>row.appendChild(el("td",v)));tbody.appendChild(row);}));
 append(table,caption,thead,tbody);compare.appendChild(table);
}
function recordView(id, focus=false) {
 const key=String(id||"").trim().toUpperCase(), body=$("record-body"), status=$("record-status"), item=records.get(key);
 clear(body); $("record-id").value=key;
 if(!item){status.textContent=tx("notFound");return false;}
 const {raw,kind,path}=item;
 status.textContent=tx("opened")+" "+key;
 append(body,el("p",tx("original"),"note"),el("h4",key+" · "+kind));
 const details=el("dl");
 describe(details,tx("status"),raw.status||raw.review_state||raw.verification_status||raw.access_status||raw.canonical_status);
 describe(details,tx("kind"),raw.epistemic_kind||raw.kind||raw.type);
 describe(details,tx("origin"),raw.origin);
 describe(details,tx("scope"),raw.scope||raw.time_scope);
 describe(details,tx("root"),raw.independence_root_id||raw.root_id);
 describe(details,tx("locator"),path);
 // Canonical locators can carry original URL data removed in the root-provided projection; render text only.
 describe(details,tx("locator"),raw.locator??raw.section);
 describe(details,tx("description"),raw.claim||raw.observation||raw.summary||raw.statement||raw.what||raw.name||raw.description);
 describe(details,tx("limit"),raw.limit||raw.limitations||raw.unknown);
 describe(details,tx("source"),raw.source_id||raw.source_ids);
 describe(details,tx("date"),raw.retrieved_date||raw.date_retrieved||raw.checked_date||raw.retrieved_at||raw.time?.date_retrieved);
 describe(details,tx("publication"),raw.publication_date??raw.date_publication??raw.time?.date_publication);
 if("valid_from" in raw || "valid_to" in raw || "time" in raw){describe(details,tx("validFrom"),raw.valid_from??raw.time?.valid_from??null);describe(details,tx("validTo"),raw.valid_to??raw.time?.valid_to??null);}
 describe(details,tx("alternatives"),raw.alternatives);describe(details,tx("prediction"),raw.prediction);describe(details,tx("falsifier"),raw.falsification||raw.falsifier);
 append(body,details,el("p",tx("noExternal"),"note"));
 const refs=[];
 const add=x=>{if(typeof x==="string"&&x!==key&&records.has(x))refs.push(x);};
 add(raw.source_id);(raw.source_ids||[]).forEach(add);(raw.public_source_ids||[]).forEach(add);(raw.related_observation_ids||[]).forEach(add);(raw.observation_ids||[]).forEach(add);(raw.linked_claim_ids||[]).forEach(add);(raw.linked_unknown_ids||[]).forEach(add);(raw.evidence||[]).forEach(x=>{add(x.observation_id);add(x.source_id);});(raw.claim_refs||[]).forEach(x=>add(x.id));
 if(graph&&Array.isArray(graph.edges))graph.edges.forEach(x=>{if(x.source===key)add(x.target);if(x.target===key)add(x.source);});
 idList(body,tx("relations"),refs);
 if(focus){$("record-title").focus();}return true;
}
function openRecord(id,focus=false,trigger=null){
 apply({type:"record",value:String(id).trim().toUpperCase()});activeRecordButton=trigger;
 if(recordView(state.recordId,focus))return true;return false;
}
api.openRecord=openRecord;
function timelineRender(){
 const host=$("timeline-list");clear(host);
 const p=el("p",tx("timelineOriginal"),"note");host.appendChild(p);
 (timeline.events||[]).forEach(event=>{
  const card=el("article",null,"timeline-event card");
  append(card,el("p",event.event_date+" · "+event.event_date_precision+" · "+event.id,"eyebrow"),el("h3",event.product),el("p",event.summary));
  const dl=el("dl");describe(dl,tx("eventDate"),event.event_date);describe(dl,tx("publication"),event.publication_date??null);describe(dl,tx("date"),event.date_retrieved??null);describe(dl,tx("validFrom"),event.valid_from??null);describe(dl,tx("validTo"),event.valid_to??null);describe(dl,tx("status"),event.verification_status);describe(dl,tx("limit"),event.limitations);card.appendChild(dl);
  idList(card,tx("relations"),[event.id,...(event.source_ids||[])]);host.appendChild(card);
 });
}
function altRender(){
 const select=$("claim-select"), host=$("alternatives-body");
 if(!select.options.length)claims.forEach(c=>{const o=el("option",c.id+" · "+c.status);o.value=c.id;select.appendChild(o);});
 if(!claims.some(c=>c.id===state.claim))state.claim=claims[0].id;
 select.value=state.claim;clear(host);
 const c=claims.find(x=>x.id===state.claim), card=cases.find(x=>x.id===state.claim);
 append(host,el("h3",c.id+" · "+c.status),el("p",c.claim),recordButton(c.id,tx("lookup")+" "+c.id));
 const dl=el("dl");describe(dl,tx("canonicalStatus"),c.status);describe(dl,tx("alternatives"),c.alternatives);describe(dl,tx("prediction"),c.prediction);describe(dl,tx("falsifier"),c.falsification);describe(dl,tx("nextEvidence"),c.next_evidence);host.appendChild(dl);
 if(card){
  const block=el("div",null,"card");append(block,el("h4","H0 · "+card.H0.outcome),el("p",card.H0.statement));host.appendChild(block);
  (card.alternatives||[]).forEach(a=>{const b=el("div",null,"card");append(b,el("h4",a.id+" · "+a.status),el("p",a.statement));const d2=el("dl");describe(d2,tx("prediction"),a.prediction);describe(d2,tx("falsifier"),a.disconfirmation);describe(d2,tx("limit"),a.qualification);b.appendChild(d2);host.appendChild(b);});
 }
}
function init(){
 d=global.PALP_DATA;if(!d||!global.PalpSim||!global.PalpGraph)throw Error("Local data/module unavailable");
 steps=arr(d.trace,"steps");fixture=d.fixture;claims=arr(d.claims,"claims");cases=arr(d.workbook,"claim_cases");timeline=d.timeline||{events:[]};graph=d.graph;
 if(steps.length!==18||claims.length!==24||!fixture.simulation_only)throw Error("Invalid local excerpt");
 records=new Map();
 function index(list,kind,path){list.forEach((raw,i)=>{if(raw.id)records.set(raw.id,{raw,kind,path:path+"/"+i});});}
 index(arr(graph,"nodes"),"GRAPH","reconstruction/provenance/evidence_graph.json#/nodes");
 index(arr(d.sources,"sources"),"SOURCE","evidence/source-index.json#/sources");
 index(arr(d.observations,"observations"),"OBSERVATION","evidence/observations.json#/observations");
 index(claims,"CLAIM","reconstruction/CLAIMS.json#/claims");
 ["actors","groups","components","opaque_boundaries"].forEach(k=>index(arr(d.system,k),"SYSTEM · "+k,"reconstruction/system/system_map.json#/"+k));
 index(arr(d.interfaces,"interfaces"),"INTERFACE","reconstruction/system/interface_matrix.json#/interfaces");
 index(arr(timeline,"events"),"TIMELINE","reconstruction/provenance/historical_timeline.json#/events");
 index(arr(timeline,"new_sources"),"TIMELINE_SOURCE","reconstruction/provenance/historical_timeline.json#/new_sources");
 index(steps,"SYNTHETIC_STEP","docs/reader-paths/scenario_trace.json#/steps");
 index(arr(fixture,"fixture_records"),"SYNTHETIC_FIXTURE","docs/reader-paths/scenario_fixtures.json#/fixture_records");
 traceRender(false);simulationRender();timelineRender();altRender();
 ctrl=global.PalpGraph.mount($("graph-root"),d,{lang:state.lang,onSelect:(node,intent)=>{if(node&&node.id&&valid)openRecord(node.id,!!(intent&&intent.focus),doc.activeElement);}});
 $("lang-ru").addEventListener("click",()=>switchLang("ru"));$("lang-en").addEventListener("click",()=>switchLang("en"));
 $("theme-toggle").addEventListener("click",()=>{apply({type:"theme"});updateTranslations();});
 $("static-toggle").addEventListener("click",()=>{apply({type:"static"});updateTranslations();});
 ["prev","next"].forEach(k=>$("step-"+k).addEventListener("click",()=>{apply({type:k});traceRender(false);if($("step-"+k).disabled)$("trace-reset").focus();}));
 $("trace-stop").addEventListener("click",()=>{apply({type:"stop"});traceRender(false);$("trace-reset").focus();});
 $("trace-reset").addEventListener("click",()=>{apply({type:"reset"});traceRender(false);});
 $("sim-hour").addEventListener("input",e=>{apply({type:"hour",value:Number(e.target.value)});simulationRender();});
 doc.querySelectorAll('input[name="schedule"]').forEach(r=>r.addEventListener("change",e=>{if(e.target.checked){apply({type:"schedule",value:e.target.value});simulationRender();}}));
 $("record-form").addEventListener("submit",e=>{e.preventDefault();openRecord($("record-id").value,true,$("record-id"));});
 $("record-panel").addEventListener("keydown",e=>{if(e.key==="Escape"&&activeRecordButton&&activeRecordButton.isConnected){e.preventDefault();activeRecordButton.focus();}});
 $("claim-select").addEventListener("change",e=>{apply({type:"claim",value:e.target.value});altRender();});
 $("header-controls").hidden=false;$("interactive").hidden=false;
 valid=true;updateTranslations();if(ctrl&&ctrl.select)ctrl.select("C-009");openRecord("C-009");
}
function switchLang(lang){
 apply({type:"lang",value:lang});updateTranslations();traceRender(false);simulationRender();timelineRender();altRender();if(state.recordId)recordView(state.recordId);if(ctrl&&ctrl.setLang)ctrl.setLang(lang);
}
try{init();}catch(e){$("interactive").hidden=true;$("header-controls").hidden=true;$("static-fallback").hidden=false;$("boot-error").hidden=false;if(global.console)console.error("PALPATINE local initialization:",e.message);}
})(typeof window!=="undefined"?window:globalThis);
