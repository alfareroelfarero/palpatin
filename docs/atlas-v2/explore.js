'use strict';
const $ = id => document.getElementById(id);
const query=new URLSearchParams(location.search);
let lang=Number(query.get('lang')==='ru'||(!query.has('lang') && navigator.language.startsWith('ru')));
let dark=matchMedia('(prefers-color-scheme: dark)').matches;
let step=0, current=0, relation=7, filter='all';
const tr=(en,ru)=>lang?ru:en;
const labels={
 all:['All','Все'], DOCUMENT_DESCRIPTION_ONLY:['Documented','Описано'],
 HYPOTHESIS:['Hypothesis','Гипотеза'], ILLUSTRATIVE_ONLY:['Illustration','Пример'],
 UNKNOWN:['Unknown','Неизвестно']
};
const fmt=n=>n.toLocaleString(tr('en-US','ru-RU'));
// The atlas is a rendering of this checkout. Treat registry strings as text,
// never as HTML, and allow only bounded repository-relative document paths.
function localArtifact(path){
 if(typeof path!=='string' || !/^(?:architecture|docs|research|reconstruction)\/[A-Za-z0-9_.\/-]+\.(?:md|mjs|json)(?:#[A-Za-z0-9_-]+)?$/.test(path)) return null;
 const parts=path.split('#')[0].split('/');
 if(parts.some(part=>!part||part==='.'||part==='..')) return null;
 return '../../'+path;
}
function element(tag,value){
 const node=document.createElement(tag);
 if(value!==undefined) node.textContent=String(value);
 return node;
}
function artifactLink(path,label){
 const href=localArtifact(path);
 if(!href) return element('span',tr('Artifact unavailable','Материал недоступен'));
 const a=element('a',label);
 a.setAttribute('href',href);
 return a;
}
function controls(id,items,active,choose){
 const area=$(id);
 area.replaceChildren();
 for(const [key,label] of items){
  const b=document.createElement('button');
  b.textContent=label;
  b.setAttribute('aria-pressed',key===active);
  b.type='button';
  b.onclick=()=>{
   for(const el of area.children) el.setAttribute('aria-pressed',el===b);
   choose(key);
  };
  area.append(b);
 }
}
function showStep(n){
 step=n;
 const s=ATLAS.stops[n];
 $('stop').replaceChildren(element('h3',s[lang]),element('p',s[4+lang]),
  artifactLink(s[6],tr('Read local contract','Открыть локальный контракт')));
}
function showModel(n){
 current=n;
 const m=ATLAS.models[n];
 const validId=typeof m.id==='string' && /^[a-z][a-z0-9-]*$/.test(m.id);
 const path=validId?'research/unified-core-'+m.id+'-model.mjs':null;
 const resultPath=validId?'research/formal-audit/runs/'+m.id+'.stdout.json':null;
 const denominator=element('span',' / '+fmt(m.total));
 const value=element('strong',fmt(m.value));
 value.append(denominator);
 const label=element('label',m.metric[lang]);
 label.setAttribute('for','sample');
 const progress=element('progress');
 progress.id='sample';
 progress.max=m.total;
 progress.value=m.value;
 $('result').replaceChildren(element('small',m.title[lang]),element('h3',m.question[lang]),
  element('p',m.detail[lang]),value,label,progress,element('code',path?'node '+path:''),
  artifactLink(path,tr('Local source','Локальный код')),
  artifactLink(resultPath,tr('Recorded output','Вывод модели')));
}
function showEdge(n){
 relation=n;
 const e=ATLAS.links[n];
 const status=labels[e.status]?.[lang]??tr('Unknown','Неизвестно');
 const refs=e.refs.map(r=>artifactLink(typeof r==='string'&&/^O-[0-9]+$/.test(r)
  ?'docs/EVIDENCE_MAP.md#'+r.toLowerCase():null,r));
 $('edge').replaceChildren(element('small',e.id+' / '+status),
  element('h3',e.start[lang]+' → '+e.end[lang]),element('b',tr('Payload','Данные')),
  element('p',e.payload),element('b',tr('Scope','Границы')),element('p',e.scope),
  ...refs,artifactLink('reconstruction/system/interface_matrix.md',tr('Full local matrix','Локальная матрица связей')));
}
function chooseFilter(f){
 filter=f;
 const list=ATLAS.links.map((r,i)=>[i,r]).filter(([i,r])=>f==='all'||r.status===f);
 if(!list.length){
  controls('relations',[],null,showEdge);
  $('edge').replaceChildren(element('p',tr('No relations in this group','В этой группе нет связей')));
  return;
 }
 if(!list.some(([i])=>i===relation)) relation=list[0][0];
 controls('relations',list.map(([i,r])=>[i,r.id+'   '+r.start[lang]+' → '+r.end[lang]]),relation,showEdge);
 const area=$('relations'), active=area.querySelector('[aria-pressed=true]');
 area.scrollTop=active.offsetTop-area.firstChild.offsetTop;
 showEdge(relation);
}
function theme(){
 document.documentElement.classList.toggle('light',!dark);
 $('mode').textContent=dark?tr('Light','Светлая'):tr('Dark','Тёмная');
 $('diagram').src='decision-map'+tr('','-ru')+(dark?'-dark':'')+'.svg';
}
function draw(){
 document.documentElement.lang=tr('en','ru');
 document.querySelectorAll('[data-ru]').forEach(el=>{
  if(!el.dataset.en)el.dataset.en=el.textContent;
  el.textContent=lang?el.dataset.ru:el.dataset.en;
 });
 $('lang').textContent=tr('RU','EN');
 theme();
 controls('stops',ATLAS.stops.map((s,i)=>[i,s[lang]]),step,showStep);
 showStep(step);
 controls('menu',ATLAS.models.map((m,i)=>[i,m.title[lang]]),current,showModel);
 showModel(current);
 controls('filters',Object.entries(labels).map(([k,v])=>[k,v[lang]+' '+ATLAS.links.filter(r=>k==='all'||r.status===k).length]),filter,chooseFilter);
 chooseFilter(filter);
}
$('lang').onclick=()=>{lang=1-lang;draw()};
$('mode').onclick=()=>{dark=!dark;theme()};
draw();
