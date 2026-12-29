/* PALPATINE public provenance graph, read-only local projection. */
(function(root,factory){
  const api=factory();
  if(typeof module==='object'&&module.exports) module.exports=api;
  if(root&&root.document) root.PalpGraph=api;
})(typeof globalThis!=='undefined'?globalThis:this,function(){
  'use strict';
  const STATUS_FIELDS=['access_status','review_state','verification_status','status'];
  const TYPES=['SOURCE','OBSERVATION','CLAIM','UNKNOWN','ALTERNATIVE','ASSUMPTION','DESIGN','MODEL'];
  const TXT={
    en:{heading:'Evidence atlas',intro:'Explore the canonical provenance records. A directed relation is not proof of a proprietary implementation.',search:'Find ID, statement, source root or scope',layer:'Record layer',time:'Document time',kind:'Epistemic kind',status:'Record status (separate axes)',claim:'Claim neighborhood',all:'All',clear:'Clear filters',catalog:'Matching records',incoming:'Incoming → selected record',outgoing:'Selected record → outgoing',center:'Selected record',empty:'No records match these filters.',none:'No recorded links in this direction.',allLinks:'Filters apply to the catalog only; every incident edge stays visible, including other layers and filtered-out records.',original:'Canonical text (original language)',review:'Open record in provenance drawer',details:'Relation details',scope:'Scope',origin:'Origin',locator:'Locator',limit:'Limit',evidence:'Evidence effect',timeNote:'Time is the publication/revision or retrieval of an artifact, not proof of deployment or implementation. Claims use the 2026-08-23 historical snapshot; later observations are separate.',pin:'Pre-cutoff publication / Git revision',later:'Later retrieval, historical artifact not pinned',unscoped:'No artifact-time pin on this record',noKind:'No assigned epistemic kind',noStatus:'No assigned primary status',prev:'Previous links',next:'Next links',page:'Links',noStatement:'No substantive statement available; this is a pointer or a typed record.',filterExcluded:'Outside catalog filter',sourceStatus:'Source access',reviewStatus:'Observation review',claimStatus:'Claim verification',otherStatus:'Record status',publication:'Artifact publication',revision:'Published version or revision',retrieval:'Retrieval date',validity:'Deployment applicability',notEstablished:'Not established',relation:'Relation',graphTotal:'Canonical graph',records:'records',relations:'relations',visible:'matching',selection:'Choose a matching record',notice:'Source access, epistemic kind and claim verification are different fields. A proposed observation marked FACT is not an admitted fact.',typeLabels:{SOURCE:'Source pointers',OBSERVATION:'Observations',CLAIM:'Claims',UNKNOWN:'Open questions',ALTERNATIVE:'Competing alternatives',ASSUMPTION:'Required assumptions',DESIGN:'Own-design records',MODEL:'Finite model results'}},
    ru:{heading:'Атлас происхождения',intro:'Исследуйте канонические записи происхождения. Направленная связь не доказывает закрытую реализацию.',search:'Поиск ID, текста, корня источника или области',layer:'Слой записей',time:'Время документа',kind:'Вид знания',status:'Статус записи (разные оси)',claim:'Окрестность утверждения',all:'Все',clear:'Сбросить фильтры',catalog:'Подходящие записи',incoming:'Входящие → выбранная запись',outgoing:'Выбранная запись → исходящие',center:'Выбранная запись',empty:'Нет записей по заданным фильтрам.',none:'Связей в этом направлении не зарегистрировано.',allLinks:'Фильтры действуют на каталог; все связи выбранной записи остаются видимыми, включая другие слои и записи вне фильтра.',original:'Канонический текст (язык оригинала)',review:'Открыть запись происхождения',details:'Подробности связи',scope:'Область',origin:'Происхождение',locator:'Локатор',limit:'Ограничение',evidence:'Действие свидетельства',timeNote:'Время относится к публикации/ревизии или получению артефакта, а не доказывает развёртывание или реализацию. Срез гипотез — 23.08.2026; поздние наблюдения отделены.',pin:'Публикация / Git-ревизия до среза',later:'Позднее получение, исторический артефакт не закреплён',unscoped:'Время артефакта для записи не закреплено',noKind:'Вид знания не назначен',noStatus:'Основной статус не назначен',prev:'Предыдущие связи',next:'Следующие связи',page:'Связи',noStatement:'Содержательное утверждение отсутствует; это указатель или типизированная запись.',filterExcluded:'Вне фильтра каталога',sourceStatus:'Доступ к источнику',reviewStatus:'Проверка наблюдения',claimStatus:'Верификация утверждения',otherStatus:'Статус записи',publication:'Публикация артефакта',revision:'Версия или ревизия',retrieval:'Дата получения',validity:'Применимость развёртывания',notEstablished:'Не установлена',relation:'Связь',graphTotal:'Канонический граф',records:'записей',relations:'связей',visible:'подходят',selection:'Выбрать подходящую запись',notice:'Доступ к источнику, вид знания и статус утверждения — разные поля. Предложенное наблюдение с меткой FACT не является допущенным фактом.',typeLabels:{SOURCE:'Указатели источников',OBSERVATION:'Наблюдения',CLAIM:'Утверждения',UNKNOWN:'Открытые вопросы',ALTERNATIVE:'Конкурирующие альтернативы',ASSUMPTION:'Необходимые допущения',DESIGN:'Собственные проектные решения',MODEL:'Результаты конечных моделей'}}
  };
  function sourceGraph(data){
    const g=data&&data.graph?data.graph:data;
    if(!g||!Array.isArray(g.nodes)||!Array.isArray(g.edges)) throw new TypeError('Canonical graph required');
    return g;
  }
  function timeCategory(n){
    const rel=n.time&&n.time.historical_relation;
    if(rel==='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION') return 'pinned';
    if(rel==='NOT_PINNED_TO_HISTORICAL_CUTOFF'&&n.time&&(n.time.date_retrieved||n.time.retrieved_at)) return 'later';
    return 'unscoped';
  }
  function statusEntries(n){
    return STATUS_FIELDS.filter(k=>typeof n[k]==='string'&&n[k]).map(k=>[k,n[k]]);
  }
  function filters(data,f={}){
    const g=sourceGraph(data);const claimId=f.claim||'';
    const claimSet=claimId?new Set([claimId]):null;
    if(claimSet) for(const e of g.edges){
      if(e.source===claimId)claimSet.add(e.target);
      if(e.target===claimId)claimSet.add(e.source);
    }
    const q=String(f.q||'').trim().toLowerCase();
    return g.nodes.filter(n=>{
      if(f.layer&&n.type!==f.layer)return false;
      if(f.time&&timeCategory(n)!==f.time)return false;
      if(f.kind&&(f.kind==='none'?!!n.epistemic_kind:n.epistemic_kind!==f.kind))return false;
      if(f.status){
        const entries=statusEntries(n);
        if(f.status==='none'?entries.length:!entries.some(([k,v])=>k+':'+v===f.status))return false;
      }
      if(claimSet&&!claimSet.has(n.id))return false;
      if(q){
        const loc=n.locator||{};
        const text=[n.id,n.type,n.statement,n.summary,n.scope,n.name,n.root_id,loc.path,loc.heading,loc.section,n.origin,n.epistemic_kind,...statusEntries(n).map(e=>e[1])].filter(Boolean).join(' ').toLowerCase();
        if(!text.includes(q))return false;
      }
      return true;
    });
  }
  function adjacency(data,id){
    const g=sourceGraph(data);
    return {incoming:g.edges.filter(e=>e.target===id),outgoing:g.edges.filter(e=>e.source===id)};
  }
  function locatorText(loc){
    if(!loc)return '—';
    return [loc.path,loc.json_pointer,loc.heading,loc.line!=null?'L'+loc.line:null,loc.section].filter(Boolean).join(' · ')||'—';
  }
  function caption(n){
    return String(n.statement||n.summary||n.name||(n.locator&&(n.locator.section||n.locator.heading))||n.id);
  }
  function short(n){const s=caption(n);return s.length>95?s.slice(0,92)+'…':s;}
  function originalLang(s){const c=(String(s).match(/[А-Яа-яЁё]/g)||[]).length, l=(String(s).match(/[A-Za-z]/g)||[]).length;return c>l?'ru':'en';}
  function mount(host,data,opts={}){
    if(!host||typeof host.replaceChildren!=='function')throw new TypeError('Graph host is required');
    const g=sourceGraph(data),map=new Map(g.nodes.map(n=>[n.id,n]));
    if(map.size!==g.nodes.length||g.edges.some(e=>!map.has(e.source)||!map.has(e.target))) throw new Error('Unresolved canonical endpoints');
    const doc=host.ownerDocument;
    const t=()=>TXT[lang]||TXT.en;
    let lang=opts.lang==='ru'?'ru':'en',selected=map.has('C-001')?'C-001':(g.nodes[0]||{}).id||'',pages={incoming:0,outgoing:0};
    const f={q:'',layer:'',time:'',kind:'',status:'',claim:''};let currentMatches=[];
    const el=(tag,cls,text)=>{const a=doc.createElement(tag);if(cls)a.className=cls;if(text!=null)a.textContent=String(text);return a;};
    const wrapper=el('section','pg-exhibit');
    const heading=el('h3','pg-heading'),intro=el('p','pg-intro'),count=el('p','pg-count');count.setAttribute('role','status');count.setAttribute('aria-live','polite');count.setAttribute('aria-atomic','true');
    const guide=el('p','pg-notice'),timeNote=el('p','pg-notice');
    const panel=el('div','pg-filter-grid'),fields={};
    const enums={layer:TYPES.filter(k=>g.nodes.some(n=>n.type===k)),time:['pinned','later','unscoped'],kind:[...new Set(g.nodes.map(n=>n.epistemic_kind).filter(Boolean))].sort().concat('none'),status:[...new Set(g.nodes.flatMap(n=>statusEntries(n).map(([k,v])=>k+':'+v)))].sort().concat('none'),claim:g.nodes.filter(n=>n.type==='CLAIM').map(n=>n.id)};
    function field(k,name,kind){
      const label=el('label','pg-field');const span=el('span','pg-field-label');
      const control=el(kind==='q'?'input':'select','pg-control');
      if(kind==='q'){control.type='search';control.autocomplete='off';control.spellcheck=false;}
      label.append(span,control);panel.append(label);fields[k]={label,span,control};
      control.addEventListener(kind==='q'?'input':'change',()=>{f[k]=control.value;pages={incoming:0,outgoing:0};render();});
    }
    field('q','search','q');for(const k of ['layer','time','kind','status','claim'])field(k,k,'select');
    const reset=el('button','pg-reset');reset.type='button';
    reset.addEventListener('click',()=>{clearFilters();render();});panel.append(reset);
    const pickerLabel=el('label','pg-node-picker');const pickerCaption=el('span','pg-field-label');const picker=el('select','pg-control pg-picker');pickerLabel.append(pickerCaption,picker);
    picker.addEventListener('change',()=>choose(picker.value,true,false));
    const linksNote=el('p','pg-notice pg-links-note');
    const area=el('div','pg-neighborhood'),left=el('section','pg-lane pg-incoming'),center=el('section','pg-focus'),right=el('section','pg-lane pg-outgoing');
    area.append(center,left,right);wrapper.append(heading,intro,guide,timeNote,panel,count,pickerLabel,linksNote,area);host.replaceChildren(wrapper);
    function clearFilters(){
      for(const k of Object.keys(f)){f[k]='';fields[k].control.value='';}
      pages={incoming:0,outgoing:0};
    }
    function option(control,v,label){const a=el('option','',label);a.value=v;control.append(a);}
    function statusLabel(v){
      if(v==='none')return t().noStatus;
      const split=v.indexOf(':');const k=v.slice(0,split),value=v.slice(split+1);
      const axis={access_status:t().sourceStatus,review_state:t().reviewStatus,verification_status:t().claimStatus,status:t().otherStatus};
      return (axis[k]||k)+' · '+value;
    }
    function updateLabels(){
      const a=t();heading.textContent=a.heading;intro.textContent=a.intro;guide.textContent=a.notice;timeNote.textContent=a.timeNote;reset.textContent=a.clear;pickerCaption.textContent=a.selection;linksNote.textContent=a.allLinks;
      for(const k of Object.keys(fields)){
        const field=fields[k];field.span.textContent=k==='q'?a.search:a[k];
        if(k==='q'){field.control.placeholder='C-009 / O-002 / ROOT-PALANTIR';field.control.value=f.q;continue;}
        field.control.replaceChildren();option(field.control,'',a.all);
        for(const v of enums[k]){
          let label=v;
          if(k==='layer')label=a.typeLabels[v]||v;
          else if(k==='time')label=v==='pinned'?a.pin:v==='later'?a.later:a.unscoped;
          else if(k==='kind'&&v==='none')label=a.noKind;
          else if(k==='status')label=statusLabel(v);
          option(field.control,v,label);
        }
        field.control.value=f[k];
      }
    }
    function choose(id,notify,focus){
      const n=map.get(id);if(!n)return false;
      if(!currentMatches.some(x=>x.id===id)) clearFilters();
      selected=id;pages={incoming:0,outgoing:0};render();
      if(focus){const button=center.querySelector('button.pg-open-record');if(button)button.focus();}
      if(notify&&typeof opts.onSelect==='function')opts.onSelect(n,{focus:false,focusRecord:false});
      return true;
    }
    function detail(parent,key,value){
      if(value===undefined||value===null||value==='')return;
      const dt=el('dt','',key),dd=el('dd','',value);
      parent.append(dt,dd);
    }
    function renderCenter(n){
      center.replaceChildren(el('h4','pg-lane-title',t().center));
      if(!n){center.append(el('p','pg-empty',t().empty));return;}
      center.append(el('div','pg-focus-id',n.id),el('p','pg-focus-type',t().typeLabels[n.type]||n.type));
      const badges=el('div','pg-badges');
      if(n.epistemic_kind)badges.append(el('span','pg-badge',n.epistemic_kind));
      for(const [k,v] of statusEntries(n))badges.append(el('span','pg-badge',statusLabel(k+':'+v)));
      if(n.passed===true)badges.append(el('span','pg-badge','MODEL_RESULT · PASS'));
      const statement=el('p','pg-statement',caption(n)===n.id?t().noStatement:caption(n));if(caption(n)!==n.id)statement.lang=originalLang(caption(n));center.append(badges,el('p','pg-original-label',t().original),statement);
      const meta=el('dl','pg-meta');detail(meta,t().origin,n.origin);detail(meta,t().scope,n.scope);detail(meta,t().limit,n.limit);detail(meta,t().locator,locatorText(n.locator));
      if(n.time){
        detail(meta,t().publication,n.time.date_publication||t().notEstablished);
        detail(meta,t().revision,n.time.published_or_version||t().notEstablished);
        detail(meta,t().retrieval,n.time.date_retrieved||n.time.retrieved_at||t().notEstablished);
        detail(meta,t().validity,n.time.valid_from||n.time.valid_to?[n.time.valid_from||'?',n.time.valid_to||'?'].join(' – '):t().notEstablished);
      }
      center.append(meta);
      const open=el('button','pg-open-record',t().review);open.type='button';open.setAttribute('aria-label',t().review+' '+n.id);
      if(typeof opts.onSelect==='function')open.addEventListener('click',()=>opts.onSelect(n,{focus:true,focusRecord:true,trigger:open}));
      else open.hidden=true;
      center.append(open);
    }
    function renderLane(lane,dir,edges){
      const incoming=dir==='incoming';lane.replaceChildren(el('h4','pg-lane-title',(incoming?t().incoming:t().outgoing)+' ('+edges.length+')'));
      if(!edges.length){lane.append(el('p','pg-empty',selected?t().none:t().empty));return;}
      const pageSize=8,maxPage=Math.floor((edges.length-1)/pageSize),page=Math.max(0,Math.min(pages[dir],maxPage));pages[dir]=page;
      const matched=new Set(currentMatches.map(n=>n.id));
      for(const edge of edges.slice(page*pageSize,page*pageSize+pageSize)){
        const neighbor=map.get(incoming?edge.source:edge.target);
        const box=el('article','pg-edge');
        const b=el('button','pg-node');b.type='button';b.dataset.nodeId=neighbor.id;b.title=caption(neighbor);b.setAttribute('aria-label',neighbor.id+' · '+caption(neighbor));
        const excerpt=el('span','pg-node-text',short(neighbor));excerpt.lang=originalLang(caption(neighbor));b.append(el('span','pg-node-id',neighbor.id),el('span','pg-node-type',t().typeLabels[neighbor.type]||neighbor.type),excerpt);
        if(!matched.has(neighbor.id))b.append(el('span','pg-node-excluded',t().filterExcluded));
        b.addEventListener('click',()=>choose(neighbor.id,true,true));
        const relation=el('p','pg-relation',edge.source+' → '+edge.target+' · '+edge.relation);relation.title=edge.relation_semantics||edge.limit||edge.relation;
        const d=el('details','pg-edge-detail');const sm=el('summary','',t().details+' · '+edge.id);const dl=el('dl','pg-meta');
        detail(dl,t().relation,edge.relation_semantics||edge.relation);
        detail(dl,t().scope,edge.scope);detail(dl,t().limit,edge.limit);detail(dl,t().locator,locatorText(edge.locator));detail(dl,t().evidence,edge.evidence_effect);
        d.append(sm,dl);box.append(b,relation,d);lane.append(box);
      }
      if(maxPage>0){
        const pagination=el('div','pg-pagination'),prev=el('button','','‹ '+t().prev),next=el('button','',t().next+' ›');
        prev.type=next.type='button';prev.disabled=page===0;next.disabled=page===maxPage;
        const label=el('span','',t().page+' '+(page*pageSize+1)+'–'+Math.min((page+1)*pageSize,edges.length)+' / '+edges.length);
        function go(delta){pages[dir]=page+delta;renderLane(lane,dir,edges);const first=lane.querySelector('button.pg-node');if(first)first.focus();}
        prev.addEventListener('click',()=>go(-1));next.addEventListener('click',()=>go(1));pagination.append(prev,label,next);lane.append(pagination);
      }
    }
    function render(){
      currentMatches=filters(g,f);
      if(!currentMatches.some(n=>n.id===selected)){selected=currentMatches.length?currentMatches[0].id:'';pages={incoming:0,outgoing:0};}
      count.textContent=t().graphTotal+': '+g.nodes.length+' '+t().records+', '+g.edges.length+' '+t().relations+' · '+currentMatches.length+' '+t().visible;
      picker.replaceChildren();if(!currentMatches.length){option(picker,'',t().empty);picker.disabled=true;}
      else {picker.disabled=false;for(const n of currentMatches)option(picker,n.id,n.id+' · '+short(n));picker.value=selected;}
      const n=map.get(selected),a=n?adjacency(g,n.id):{incoming:[],outgoing:[]};renderCenter(n);renderLane(left,'incoming',a.incoming);renderLane(right,'outgoing',a.outgoing);
    }
    updateLabels();render();
    return Object.freeze({setLang(v){lang=v==='ru'?'ru':'en';updateLabels();render();},select(id){return choose(id,false,false);},destroy(){host.replaceChildren();},getSelected(){return selected;},getFilters(){return {...f};}});
  }
  return Object.freeze({mount,filters,adjacency,timeCategory,statusEntries,locatorText});
});
