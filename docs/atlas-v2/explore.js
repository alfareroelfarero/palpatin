'use strict';
const $ = id => document.getElementById(id);
const repo='https://github.com/alfareroelfarero/palpatin/blob/main/';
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
function controls(id,items,active,choose){
 const area=$(id);
 area.replaceChildren();
 for(const [key,label] of items){
  const b=document.createElement('button');
  b.textContent=label;
  b.setAttribute('aria-pressed',key===active);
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
 $('stop').innerHTML='<h3>'+s[lang]+'</h3><p>'+s[4+lang]+'</p><a href="'+repo+s[6]+'">'+tr('Read contract','Документация')+'</a>';
}
function showModel(n){
 current=n;
 const m=ATLAS.models[n], path='research/unified-core-'+m.id+'-model.mjs';
 $('result').innerHTML='<small>'+m.title[lang]+'</small><h3>'+m.question[lang]+'</h3><p>'+m.detail[lang]+'</p>'+
 '<strong>'+fmt(m.value)+' <span>/ '+fmt(m.total)+'</span></strong><label for="sample">'+m.metric[lang]+'</label>'+
 '<progress id="sample" value="'+m.value+'" max="'+m.total+'"></progress><code>node '+path+'</code>'+
 '<a href="'+repo+path+'">'+tr('Source','Код')+'</a><a href="'+repo+'research/formal-audit/runs/'+m.id+'.stdout.json">'+tr('Recorded output','Вывод модели')+'</a>';
}
function showEdge(n){
 relation=n;
 const e=ATLAS.links[n];
 $('edge').innerHTML='<small>'+e.id+' / '+labels[e.status][lang]+'</small><h3>'+e.start[lang]+' → '+e.end[lang]+'</h3>'+
 '<b>'+tr('Payload','Данные')+'</b><p>'+e.payload+'</p><b>'+tr('Scope','Границы')+'</b><p>'+e.scope+'</p>'+
 e.refs.map(r=>'<a href="'+repo+'docs/EVIDENCE_MAP.md#'+r.toLowerCase()+'">'+r+'</a>').join('')+
 '<a href="'+repo+'reconstruction/system/interface_matrix.md">'+tr('Full matrix','Матрица связей')+'</a>';
}
function chooseFilter(f){
 filter=f;
 const list=ATLAS.links.map((r,i)=>[i,r]).filter(([i,r])=>f==='all'||r.status===f);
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
 Array.from($('stops').children).forEach((b,i)=>{
  b.style.left=(4.5+18.75*(i<5?i:9-i))+'%';
  b.style.top=i<5?'22%':'55%';
 });
 showStep(step);
 controls('menu',ATLAS.models.map((m,i)=>[i,m.title[lang]]),current,showModel);
 showModel(current);
 controls('filters',Object.entries(labels).map(([k,v])=>[k,v[lang]+' '+ATLAS.links.filter(r=>k==='all'||r.status===k).length]),filter,chooseFilter);
 chooseFilter(filter);
}
$('lang').onclick=()=>{lang=1-lang;draw()};
$('mode').onclick=()=>{dark=!dark;theme()};
draw();
