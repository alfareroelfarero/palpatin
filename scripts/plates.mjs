// PALPATINE | dependency-free design source. Geometry is schematic.
import {readFileSync as read,writeFileSync as write,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {join} from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
const json=p=>JSON.parse(read(join(root,p),'utf8'));
const records=json('docs/atlas/index.json').figures;
const evidenceSourceCount=json('evidence/source-index.json').sources.length;
const evidenceObservations=json('evidence/observations.json').observations;
const reviewedCount=evidenceObservations.filter(o=>o.status==='PUBLISHED_CONTRACT_OBSERVED').length;
const proposedCount=evidenceObservations.filter(o=>o.status==='PROPOSED_SOURCE_OBSERVATION').length;
const replay=json('evidence/model-replay-local.json').results.find(x=>x.name==='epistemic').output;
const fmt=n=>n.toLocaleString('en-US');
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const rnd=n=>Math.round(n*100)/100;
for(const dark of [false,true]){
const [paper,ink,muted,rule,face,blue,amber,green]=dark?
 ['#0c121a','#f3f6fb','#acbccc','#344351','#131f2c','#77beff','#ffbf70','#71ddbf']:
 ['#f8fafc','#101e30','#465b71','#c8d4e0','#ffffff','#075eaf','#9d4b0d','#00735c'];
const tone={H:amber,O:blue,U:muted,M:green};
let a=[],h;
const add=s=>a.push(s);
const line=(x,y,X,Y,c=rule,w=1,o=1,dash='')=>add(`<path d="M${x} ${y}L${X} ${Y}" stroke="${c}" stroke-width="${w}" opacity="${o}" stroke-dasharray="${dash||'none'}"/>`);
const path=(d,c=ink,w=1,fill='none',op=1,dash='none')=>add(`<path d="${d}" fill="${fill}" stroke="${c}" stroke-width="${w}" opacity="${op}" stroke-dasharray="${dash}" stroke-linejoin="round" stroke-linecap="round"/>`);
const rect=(x,y,w,ht,fill=face,c='none',r=0,op=1)=>add(`<rect x="${x}" y="${y}" width="${w}" height="${ht}" rx="${r}" fill="${fill}" stroke="${c}" opacity="${op}"/>`);
const dot=(x,y,r,c=ink,stroke='none',w=1,op=1)=>add(`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${stroke}" stroke-width="${w}" opacity="${op}"/>`);
const text=(x,y,s,size=22,c=ink,bold=400,anchor='start',space=0,mono=false)=>add(`<text x="${x}" y="${y}" font-family="${mono?'ui-monospace,Consolas,DejaVu Sans Mono,monospace':'-apple-system,BlinkMacSystemFont,Arial,Liberation Sans,sans-serif'}" font-size="${size}" font-weight="${bold}" fill="${c}" text-anchor="${anchor}" letter-spacing="${space}">${esc(s)}</text>`);
const label=(x,y,s,c=muted,pos='start')=>text(x,y,s,17,c,600,pos,1.2,true);
const grad=(id,colors,x='100%',y='0%')=>add(`<linearGradient id="${id}" x2="${x}" y2="${y}">${colors.map((c,i)=>`<stop offset="${i/(colors.length-1)}" stop-color="${c}"/>`).join('')}</linearGradient>`);
function begin(t,alt,height){
 h=height;a=[];add(`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="${h}" viewBox="0 0 1200 ${h}" role="img" aria-labelledby="title description"><title id="title">${esc(t)}</title><desc id="description">${esc(alt)}</desc><defs><clipPath id="frame"><rect x="1" y="1" width="1198" height="${h-2}" rx="16"/></clipPath>`);
 grad('glass',dark?['#516883','#0a1525','#375c7d','#0c192c','#4f708e']:['#9cb9d1','#f5fbff','#c6d9ee','#fcffff','#86a6c1'],'90%','70%');
 grad('edge',dark?['#122334','#96c4e6','#1b2b3c','#67829c','#243a53']:['#6e899f','#f4faff','#b5cada','#5c7996','#dce9ef']);
 grad('flare',dark?['#0389ff','#66e4ff','#c9fbff','#207cff']:['#064695','#007bdd','#40bdff','#0258ac'],'80%','70%');
 grad('fade',[paper,paper,dark?'#11263d':'#e3effb']);
 add('<radialGradient id="halo"><stop stop-color="#20baff" stop-opacity=".85"/><stop offset="1" stop-color="#1388ff" stop-opacity="0"/></radialGradient></defs><g clip-path="url(#frame)">');
 rect(0,0,1200,h,paper);
}
function save(name){
 add('</g>');rect(1,1,1198,h-2,'none',rule,16);add('</svg>');
 let target=join(root,'docs',name.replace('.svg',dark?'-dark.svg':'.svg'));mkdirSync(join(target,'..'),{recursive:true});write(target,a.join('\n')+'\n');
}
function cube(x,y,s,z,focus=false){
 const v=s*.46;
 path(`M${x-s} ${y}l${s} ${v}v${z}l-${s} -${v}Z`,focus?'#9aeaff':rule,.65,focus?'#0c67bc':'url(#edge)');
 path(`M${x} ${y+v}l${s} -${v}v${z}l-${s} ${v}Z`,focus?'#8edbff':muted,.55,focus?'#153e8b':dark?'#16293d':'#87a0ba');
 path(`M${x-s} ${y}l${s} -${v}l${s} ${v}l-${s} ${v}Z`,focus?'#c3eeff':dark?'#a6c6df':'#f9ffff',.88,focus?'url(#flare)':'url(#glass)');
}
function hero(ru){
 begin('PALPATINE',ru?'Четыре слоя графа в разрезе. Концептуальная иллюстрация.':'Exploded illustration of four graph views over one shared object.',454);
 rect(0,0,1200,h,'url(#fade)');
 for(let x=45;x<1220;x+=62)for(let y=42;y<460;y+=62)dot(x,y,1.1,muted,'none',0,.19);
 const cx=898,cy=234;
 for(let r of [216,262,308])dot(cx,cy,r,'none',blue,.85,.16);
 for(let i=0;i<96;i++){
  const t=i*Math.PI/48;let R=i%4?266:273;
  line(rnd(cx+263*Math.cos(t)),rnd(cy+263*Math.sin(t)),rnd(cx+R*Math.cos(t)),rnd(cy+R*Math.sin(t)),muted,1,.4);
 }
 let seed=8;const rand=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 const points=[[0,0],[-3,1],[1,3],[2,-3],[-1,-3],[3,0],[-2,3],[-3,-2],[3,3],[1,-1],[-1,1],[0,2],[2,1],[-2,-1],[0,-2],[3,-2],[-2,0],[1,1]];
 for(let k=3;k>=0;k--){
  const Y=113+k*75;
  const xy=(u,v)=>[cx+(u-v)*34,Y+(u+v)*14.1];
  add(`<g transform="translate(${cx} ${Y})">`);
  for(let n=0;n<4;n++){
    const dy=(4-n)*3,dx=278;
    path(`M-${dx} ${dy}l${dx} -115l${dx} 115l-${dx} 115Z`,dark?'#698cab':'#5780a0',.7,'url(#edge)',.65);
  }
  path('M-278 0L0 -115L278 0L0 115Z',dark?'#bce3ff':'#8faeca',1.25,'url(#glass)',.91);
  for(let i=-7;i<=7;i++){
    let m=i*17,n=i*7.05;
    for(let d of [-1,1])line(m-136,d*(n+56.4),m+136,d*(n-56.4),dark?'#b8e3ff':'#4b7a9e',.7,i%2?.18:.4);
  }
  path('M-278 0L0 115L278 0',dark?'#b6dafe':'white',1.6);
  path('M-165 47L0 115L143 56',blue,1.9,'none',.74);add('</g>');
  const coords=points.map(([u,v])=>xy(u,v));
  for(let j=1;j<coords.length;j++){
    const [x,y]=coords[j], [X,Z]=coords[(j*3+k*2)%j];
    const c=j%4===0||j===3;
    line(x,y,X,Z,c?blue:dark?'#a2cde7':'#487394',c?2:1.2,c?.98:.72);
    if(k>0 && j%3===0) line(x,y,x,y-75,blue,1.3,.77,'3 4');
  }
  if(k===3)for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++){
    if(rand()>.36){const [x,y]=xy(u,v);let z=Math.round(4+22*rand());cube(x,y-z,14,z,(u===1&&v===0)||u+v===-3)}
  }
  for(const [j,[x,y]] of coords.entries()){
    if(j===0)continue;
    if(k===0 && j%3===1){cube(x,y-12,11,12,j===1||j===4);continue}
    const hot=j%4===0||j===3;
    if(hot)dot(x,y,17,'url(#halo)');
    dot(x,y,hot?5:3.3,hot?blue:dark?'#dce8f4':'#395875',paper,1);
  }
  dot(cx,Y,54,'url(#halo)');cube(cx,Y-21,28,21,true);
  if(k>0){line(cx,Y-15,cx,Y-75,'#20b4ff',6,.35);line(cx,Y-15,cx,Y-75,'#b3f4ff',1.8)}
 }
 line(54,85,110,85,blue,6);
 text(52,190,'PALPATINE',81,ink,700,'start',-3);
 text(56,247,ru?'От данных к проверяемым решениям':'From data to accountable decisions',ru?26:29,ink,500,'start',-.75);
 text(56,295,ru?'Foundry · AIP · Apollo  /  исследование':'Foundry · AIP · Apollo  /  research',23,muted);
 line(56,343,497,343,rule,1.5);
 label(56,389,ru?'EWTAR  /  АТЛАС АРХИТЕКТУРЫ':'EWTAR  /  ARCHITECTURE ATLAS',blue);
 save('plates/'+(ru?'cover-ru':'cover')+'.svg');
}
hero(false);hero(true);
const mid=(x,y,s,size=24,c=ink,b=600)=>text(x,y,s,size,c,b,'middle');
const arrow=(x,y,X,Y,c=muted,dash=false)=>{
 const t=Math.atan2(Y-y,X-x);
 line(x,y,X,Y,c,2,1,dash?'6 6':'');
 add(`<g transform="translate(${X} ${Y}) rotate(${t*180/Math.PI})">`);path('M-10 -6L0 0L-10 6',c,2);add('</g>');
};
const tag=(x,y,k,s)=>{dot(x+5,y-6,5,tone[k]);label(x+21,y,s,tone[k])};
const row=(x,y,title,sub,kind='H')=>{
 text(x,y,title,26,ink,700);text(x,y+33,sub,21,muted);
};
function icon(kind,x,y,c=blue){
 add(`<g transform="translate(${x} ${y})">`);
 const l=(x1,y1,x2,y2)=>line(x1,y1,x2,y2,c,2.1);
 const ring=(X,Y,r=5)=>dot(X,Y,r,face,c,2.5);
 if(kind==='pulse'){
  for(let i=-1;i<=1;i++)line(-52,i*24,52,i*24,rule,1);
  path('M-51 8H-30L-21 -10L-7 26L6 -34L17 7H51',c,3);ring(6,-34,4);
 }else if(kind==='data'||kind==='stack'){
  for(let i=1;i>=-1;i--)cube(0,i*16,43,6,i===-1 && kind==='data');
 }else if(kind==='graph'||kind==='resource'||kind==='trace'){
  let pts=kind==='resource'?[[0,-30],[-33,0],[33,0],[-45,30],[-18,30],[24,30],[48,30]]:kind==='trace'?[[-45,0],[-13,0],[15,-24],[15,24],[48,-24],[48,24]]:[[-40,-20],[0,-30],[35,-4],[-28,24],[15,30],[0,0]];
  const edges=kind==='resource'?[[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]:kind==='trace'?[[0,1],[1,2],[1,3],[2,4],[3,5]]:[[0,1],[0,3],[1,5],[2,4],[2,5],[3,5],[4,5]];
  edges.forEach(([i,j])=>l(...pts[i],...pts[j]));
  pts.forEach(([X,Y],i)=>{if(i===0||i===5)dot(X,Y,7,c);else ring(X,Y,6)});
 }else if(kind==='switch'){
  path('M-48 0H-20L6 -24H45M-20 0L6 24H45',c,2.5);ring(-20,0);ring(45,-24);ring(45,24);
 }else if(kind==='gate'){
  path('M-34 -21L0 -35L34 -21V0Q34 25 0 38Q-34 25 -34 0Z',c,2.7);path('M-15 0L-4 12L17 -13',c,3.8);
 }else if(kind==='action'){
  dot(0,0,33,'none',c,2);dot(0,0,20,'none',c,2);dot(0,0,7,c);arrow(0,0,42,-36,c);
 }else if(kind==='sample'){
  for(let i=0;i<5;i++)for(let j=0;j<4;j++)rect(-46+i*20,-35+j*20,13,13,(i+j)%3===0?c:rule,'none',2);
 }else if(kind==='search'){
  ring(-6,-5,25);path('M12 14L37 39',c,6);l(-18,-5,6,-5);l(-6,-17,-6,7);
 }else if(kind==='time'){
  ring(0,0,32);path('M0 -21V0L17 9',c,3);dot(0,0,4,c);
 }else if(kind==='agent'){
  ring(0,-18,15);path('M-31 31Q-28 4 0 4Q28 4 31 31Z',c,2.5);path('M28 -22h18m-9 -9v18',c,2.7);
 }else if(kind==='loop'){
  path('M-31 5A32 32 0 1 1-12 30M-31 5l-10 -11M-31 5l11 -10',c,3);dot(0,0,6,c);
 }
 add('</g>');
}
function plate(f,headline,sub,height){
 begin(headline,f.alt+' '+f.scope,height);
 label(42,46,'PALPATINE   /   '+String(f.number).padStart(2,'0'),blue);
 label(1156,46,f.references.length>6?f.references.slice(0,6).join('   '):f.references.join('   '),muted,'end');
 text(42,103,headline,39,ink,700,'start',-.9);
 text(43,143,sub,23,muted);
 line(42,174,1158,174,rule,1.5);
}
function band(y,k,heading,info){
 rect(42,y,1116,86,face,rule,8);
 rect(42,y,4,86,tone[k],'none',2);
 label(65,y+50,heading,tone[k]);
 text(400,y+51,info,23,ink,500);
}
function sequence(y,items,k='H',links=true){
 const w=1116/items.length;
 items.forEach(([name,caption,glyph],i)=>{
  let x=42+(i+.5)*w;
  icon(glyph,x,y,tone[k]);
  mid(x,y+83,name,25);mid(x,y+116,caption,20,muted,400);
  if(links && i!==items.length-1)arrow(x+72,y,x+w-72,y,tone[k],k==='H');
 });
}
function foot(k,l,r){
 line(42,h-76,1158,h-76,rule,1.5);tag(45,h-31,k,l);text(1156,h-30,r,20,muted,400,'end');
}
function strip(y,words,k='H',cycle=true){
 const w=1100/words.length;
 words.forEach((v,i)=>{
  const x=50+(i+.5)*w;
  mid(x,y,v,24,ink,600);
  if(i<words.length-1)arrow(x+w/2-19,y-8,x+w/2+19,y-8,tone[k]);
 });
 if(cycle){
  const A=50+w/2,B=1150-w/2;
  path(`M${B} ${y+13}v16H${A}v-16`,tone[k],1.7,'none',.95,'5 5');
  path(`M${A-5} ${y+19}l5 -7l5 7`,tone[k],2);
 }
}
for(const f of records){
 switch(f.number){
 case 1:
  plate(f,'From a sensor reading to a work order','A maintenance example illustrates the proposed operational loop.',636);
  tag(44,219,'H','PROPOSED OPERATIONAL LOOP');
  sequence(301,[['Observe','Sensor reading','pulse'],['Map','Equipment object','graph'],['Decide','Operator or agent','agent'],['Authorize','Policy check','gate'],['Act','Work order','action']]);
  path('M1046 446V474H154V446',amber,2,'none',1,'7 5');path('M147 456l7 -10l7 10',amber,2.2);
  rect(390,452,420,45,paper);mid(600,482,'Observe the maintenance outcome',22,amber,600);
  foot('O','PUBLIC CONTRACTS','O-001 to O-003 describe parts of this illustrative path.');
  break;
 case 2:
  plate(f,'One work order, four graph views','Each graph answers a different question about the same object.',739);
  [['resource','Resource','Who owns this work order?','Asset, project, owner'],['graph','Operational','Which equipment needs service?','Pump, fault, work order'],['trace','Dependency','Which reading triggered the request?','Sensor, dataset, mapping'],['loop','Execution','Who approved the action?','Proposal, approval, effect']].forEach(([g,t,q,s],i)=>{
    let y=235+118*i; icon(g,112,y,blue);text(207,y+6,t,27,ink,700);row(498,y-9,q,s);if(i<3)line(42,y+59,1158,y+59);
  });foot('H','CONCEPTUAL MODEL','Shared object identity connects the four views.');
  break;
 case 3:
  plate(f,'Five feedback loops','Dotted return paths show how an outcome can inform the next cycle.',854);
  [['Operations','Observe','Model','Decide','Act'],['Software delivery','Build','Release','Deploy','Report state'],['Organizational learning','Identify friction','Generalize','Release','Observe use'],['Edge reconciliation','Local state','Offline action','Reconnect','Reconcile'],['Data lifecycle','Create','Track use','Apply policy','Audit']].forEach(([name,...loop],i)=>{
    let y=211+i*116;label(46,y,name.toUpperCase(),amber);strip(y+41,loop);if(i!==4)line(42,y+86,1158,y+86);
  });foot('H','WORKING HYPOTHESIS','Specific implementations may differ across deployments.');
  break;
 case 4:
  plate(f,'What the Ontology represents','The public description brings four concepts together.',691);
  tag(44,221,'O','O-001   /   DOCUMENTED CONCEPTS');
  sequence(298,[['Data','Objects and links','graph'],['Logic','Rules and models','switch'],['Actions','Operational changes','action'],['Security','Access scopes','gate']],'O',false);
  band(464,'H','C-004   /   HYPOTHESIS','Logical definitions can outlive a physical representation.');
  foot('U','OPEN QUESTION','How do changes propagate across physical stores?');
  break;
 case 5:
  plate(f,'How data reaches Object Storage v2','The documentation describes two pipeline types and a direct option.',646);
  tag(44,220,'O','O-002   /   DOCUMENTED INDEXING');
  const box=(x,y,w,s)=>{rect(x,y,w,62,face,rule,8);mid(x+w/2,y+39,s,23)};
  box(44,308,216,'Funnel');box(405,258,345,'Batch pipeline');box(405,355,345,'Streaming pipeline');box(893,308,261,'Ontology updates');
  for(let i of [289,386]){
    path('M260 339H329V'+i,blue,2);arrow(329,i,405,i,blue);
    path('M750 '+i+'H820V339',blue,2);
  }
  arrow(820,339,893,339,blue);
  box(405,464,345,'Direct datasource');path('M750 495H1024',blue,2);arrow(1024,495,1024,370,blue);
  foot('U','OPEN QUESTION','The public description leaves crash recovery unresolved.');
  break;
 case 6:
  plate(f,'Where an agent gets its authority','A tool call can change operational state. Its permissions matter.',704);
  band(202,'O','O-003   /   DOCUMENTED','Pro-code agents have an Ontology binding and scoped access.');
  tag(44,338,'H','C-015   /   PROPOSED DECISION PATH');
  sequence(420,[['Read context','Available state','search'],['Propose','Candidate action','switch'],['Check scope','Allowed operations','gate'],['Record effect','Outcome and trace','trace']]);
  foot('U','STILL UNKNOWN','Context assembly, model routing and long-term memory');
  break;
 case 7:
  plate(f,'How Apollo coordinates change','The Hub issues Plans. The Spoke executes them and reports observed state.',657);
  tag(44,217,'O','O-004   /   PUBLISHED CONTROL PATH');
  icon('stack',242,321,blue);mid(242,402,'Hub',30);mid(242,442,'Catalog and constraints',23,muted,400);
  icon('resource',958,321,blue);mid(958,402,'Spoke',30);mid(958,442,'Local control plane',23,muted,400);
  arrow(385,314,815,314,blue);mid(600,293,'Plans',24,blue);
  arrow(815,398,385,398,blue);mid(600,438,'State and telemetry',23,blue);
  foot('U','U-10   /   UNKNOWN','Exact rollback and storage semantics remain unresolved.');
  break;
 case 8:
  plate(f,'Mapping objects across enrollments','A public synchronization contract leaves the offline merge algorithm open.',701);
  tag(44,218,'O','O-005   /   DOCUMENTED PEERING');
  sequence(300,[['Enrollment A','Objects and links','graph'],['Peer connection','Identifiers and mappings','switch'],['Enrollment B','Mapped objects','graph']],'O');
  line(42,458,1158,458);tag(44,502,'H','C-020   /   CANDIDATE OFFLINE LOOP');
  strip(561,['Local subset','Offline edits','Reconnect','Reconcile']);
  foot('U','U-09   /   UNKNOWN','Which conflict resolution rule applies locally?');
  break;
 case 9:
  plate(f,'A proposal needs authorization','PALPATINE separates proposing an action from permission to perform it.',682);
  tag(44,218,'M','INDEPENDENT REFERENCE DESIGN');
  sequence(298,[['Observe','Authorized state','search'],['Propose','Candidate intent','agent'],['Check policy','Scope and validity','gate'],['Dispatch','Permitted effect','action']],'M');
  arrow(739,438,739,483,green);rect(525,485,428,67,face,rule,9);mid(739,527,'Deny or hold if unresolved',24,green);
  foot('O','RELATED DOCUMENTATION','O-001 and O-003 describe public security concepts.');
  break;
 case 10:
  plate(f,'How an architectural hypothesis is tested','EWTAR weighs each observation against its source, date and scope.',741);
  tag(44,219,'M','EVIDENCE-WEIGHTED TEMPORAL ARCHITECTURAL RECONSTRUCTION');
  sequence(306,[['Collect','Public traces','sample'],['Qualify','Source and scope','search'],['Explain','Rival hypotheses','switch'],['Test','Distinct predictions','gate'],['Revise','Record uncertainty','loop']],'M');
  path('M1046 453V479H154V453',green,2,'none',1,'7 5');path('M147 462l7 -10l7 10',green,2);
  rect(366,455,468,46,paper);mid(600,486,'Seek evidence that separates the rivals',22,green);
  band(539,'U','STOPPING RULE','Keep the question open if the evidence fits several mechanisms.');
  foot('M','INVESTIGATION METHOD','Record contradictions and preserve earlier assessments.');
  break;
 case 11:
  plate(f,'What would distinguish three cutover strategies?','A documented indexing service leaves several possible migration paths.',739);
  band(201,'O','O-002   /   DOCUMENTED','Funnel orchestrates OSv2 batch and streaming pipelines.');
  label(60,347,'C-009   /   CANDIDATES',amber);label(598,347,'EVIDENCE TO SEEK',muted);
  [['Atomic pointer swap','Does every reader switch at once?'],['Dual routing','Can both versions serve reads?'],['Phased cutover','Does each scope switch separately?']].forEach(([t,q],i)=>{
   const y=411+93*i;dot(69,y-9,6,amber);text(100,y,t,28,ink,700);
   arrow(446,y-10,550,y-10,amber,true);text(598,y,q,26,muted);if(i<2)line(52,y+34,1148,y+34);
  });
  foot('U','U-02   /   OPEN','Recovery after interruption requires separate evidence.');
  break;
 case 12:
  plate(f,'What the bounded models checked','Each experiment has its own finite domain and comparison rule.',715);
  tag(44,218,'M','17 OF 17 MODEL RUNS PASSED');
  [['Epistemic support',fmt(replay.baseCases+replay.retractions),'comparisons','0 oracle mismatches'],['Joint transitions','14,168','transitions','0 monitored violations'],['Allocation','296,352','configurations','0 oracle mismatches']].forEach(([t,v,s,r],i)=>{
   let x=44+i*377; text(x,294,t,26,ink,600);text(x,365,v,54,green,700);text(x,405,s,23,muted);text(x,450,r,21,muted);
  });
  band(503,'M','WEAKENED VARIANT',fmt(replay.cyclicFalseSupport)+' cases retained false support after a source was removed.');
  foot('M','FINITE MODEL RESULTS','These experiments measure properties of the encoded models.');
  break;
 case 13:
  plate(f,'Three kinds of research results','An observation, a hypothesis and a model run answer different questions.',709);
  [['O','Public documentation','What behavior does Palantir describe?',reviewedCount+' reviewed + '+proposedCount+' proposed; '+evidenceSourceCount+' sources'],['H','Reconstruction','Which mechanisms could explain it?','22 hypotheses and 2 unknowns in the claim register'],['M','Formal experiments','What follows from our assumptions?','17 executable models over finite domains']].forEach(([k,t,q,s],i)=>{
   let y=239+i*145;tag(47,y+12,k,t.toUpperCase());row(420,y,q,s);
   if(i<2)line(42,y+78,1158,y+78);
  });foot('U','12 OPEN QUESTIONS','The unknown register tracks mechanisms still unresolved.');
  break;
 }
 save('atlas/'+f.file);
}
for(const ru of [false,true]){
 const t=(en,rus)=>ru?rus:en;
 begin('Palpatine / '+t('System overview','Общая схема'),t('Illustrative maintenance workflow. Data flows into an equipment model. An operator or agent proposes a work order. Apollo coordinates software deployment.','Пример обслуживания насоса. Данные попадают в модель оборудования. Оператор или агент предлагает заявку. Apollo управляет развёртыванием ПО.'),690);
 label(44,49,t('SYSTEM VIEW  /  MAINTENANCE EXAMPLE','ОБЩАЯ СХЕМА  /  ПРИМЕР ОБСЛУЖИВАНИЯ'),blue);
 label(1156,49,t('CONCEPTUAL MODEL','РЕКОНСТРУКЦИЯ'),amber,'end');
 text(43,111,t('How a reading becomes a work order','Как из показания датчика возникает заявка'),39,ink,700,'start',-.9);
 line(42,143,1158,143);
 const lane=(x,s,d)=>{text(x,198,s,28,ink,700);text(x,233,d,22,muted)};
 lane(48,'Foundry',t('Collect and map data','Сопоставить данные'));
 lane(436,'Ontology',t('Link the operational objects','Связать объекты'));
 lane(868,'AIP',t('Propose an action','Предложить действие'));
 for(let x of [386,806]){line(x,170,x,302,rule);line(x,383,x,489,rule)}
 // Sensor waveform in the example, with no numerical axes or thresholds implied.
 for(let i=0;i<5;i++)line(54,285+i*29,306,285+i*29,rule,1,.65);
 let d='';for(let i=0;i<=124;i++){let y=364-6*Math.sin(i/2)-5*Math.sin(i*1.13)-2*Math.cos(i*.79)-65/(1+Math.exp(-(i-82)*.32));d+=(i?'L':'M')+(54+i*2)+' '+rnd(y)}
 path(d,blue,3.8);dot(302,298,6,blue,paper,2);
 arrow(333,341,427,341,amber,true);arrow(757,341,851,341,amber,true);
 const pill=(x,y,w,s)=>{rect(x-w/2,y-25,w,50,face,blue,25);mid(x,y+7,s,20,ink,600)};
 line(602,281,510,392,blue,2);line(602,281,682,392,blue,2);
 pill(602,284,154,t('Pump 07','Насос 07'));pill(511,392,139,t('Sensor','Датчик'));pill(684,392,132,t('Order','Заявка'));
 icon('agent',926,340,blue);arrow(982,340,1031,340,blue);icon('gate',1090,340,blue);
 mid(183,468,t('Rising temperature','Рост температуры'),22,muted,500);
 mid(597,468,t('Equipment and its history','Оборудование и его история'),22,muted,500);
 mid(1002,468,t('Review and authorize','Проверка полномочий'),22,muted,500);
 path('M1003 494V526H180V494',amber,2,'none',1,'7 5');path('M173 503l7 -10l7 10',amber,2);
 rect(358,501,465,46,paper);mid(590,534,t('Observe the result after service','Проверить результат обслуживания'),22,amber,600);
 rect(42,569,1116,84,face,rule,9);
 text(70,620,'Apollo',27,ink,700);text(193,620,t('Software delivery','Развёртывание ПО'),22,muted);
 mid(576,620,'Hub',23);arrow(631,603,1004,603,blue);arrow(1004,626,631,626,blue);
 rect(692,581,250,57,face);mid(817,610,t('Plans','Планы'),19,blue);mid(817,634,t('Reported state','Состояние среды'),19,blue);
 mid(1080,620,'Spoke',23);
 save('plates/map'+(ru?'-ru':'')+'.svg');
 begin('Palpatine / '+t('Seed retraction','Удаление основания'),t('Removing the only eligible literal seed leaves a cycle with no grounded support. Starting from the previous result can retain that cycle.','При удалении единственного активного литерала пересчёт от старого состояния может оставить цикл без основания.'),581);
 label(44,49,t('FINITE EXPERIMENT  /  SEED RETRACTION','КОНЕЧНЫЙ ЭКСПЕРИМЕНТ  /  УДАЛЕНИЕ ОСНОВАНИЯ'),green);
 text(43,109,t('Can a cycle survive the loss of its seed?','Что останется без основания?'),38,ink,700,'start',-.7);
 line(42,141,1158,141);
 [t('Before removal','До отзыва'),t('Warm restart','Со старым состоянием'),t('Fresh calculation','Пересчёт с нуля')].forEach((title,i)=>{
   let x=220+380*i,c=[blue,amber,muted][i];
   mid(x,198,title,26,ink,700);
   if(i>0)line(x-190,169,x-190,415);
   const p=x-110;
   rect(p-14,280,28,28,i===0?c:paper,c,4);
   if(i>0)line(p-18,312,p+18,276,c,2.4);
   arrow(p+24,294,x-45,294,i===0?c:rule,i>0);
   for(let j=0;j<2;j++){let X=x-16+j*118;dot(X,294,24,i===2?face:c,c,2);mid(X,301,j?'B':'A',21,i===2?muted:paper,700)}
   arrow(x+18,283,x+69,283,c);arrow(x+69,305,x+18,305,c);
   mid(x,379,[t('Seed supports A','Есть основание для A'),t('A and B persist','A и B сохраняются'),t('Neither survives','Оба теряют опору')][i],22,c,600);
 });
 line(42,433,1158,433);
 const ratio=(100*replay.cyclicFalseSupport/replay.retractions).toFixed(2);
 text(44,525,(ru?ratio.replace('.',','):ratio)+'%',56,amber,700);
 text(295,493,t('False support in '+fmt(replay.cyclicFalseSupport)+' of '+fmt(replay.retractions)+' warm restarts.','Ложная поддержка в 17 668 из 131 072 пересчётов со старым состоянием.'),22,ink,600);
 text(295,533,t('Fresh calculation matched graph traversal in every case.','Пересчёт с нуля во всех случаях совпал с обходом графа.'),22,muted);
 save('plates/retraction'+(ru?'-ru':'')+'.svg');
}
}

// Cross-reference the public records. Preserve the wording of the published register.
const sources=new Map(json('evidence/source-index.json').sources.map(s=>[s.id,s]));
const observations=json('evidence/observations.json').observations;
const claims=json('reconstruction/CLAIMS.json').claims;
const local=id=>'['+id+'](#'+id.toLowerCase()+')';
const url=id=>'['+id+']('+sources.get(id).url+')';
const lines=['# Evidence and hypotheses','','[Overview](../README.md) · [Atlas](ATLAS.md) · [Claim data](../reconstruction/CLAIMS.json) · [Observation data](../evidence/observations.json) · [Source index](../evidence/source-index.json)','',
 'The hypotheses describe the investigation as of 23 August 2026. The documentation checks took place on 27 December 2026. A later observation can constrain an explanation without establishing when that behavior first appeared.','','## Public observations','',
 'The five reviewed observations below share one publisher. The expanded source audit classifies all 126 original pointers and adds three primary sources. The proposed observations are bounded source records, not additional confirmed vendor implementation facts. [Audit scope and access depth](../evidence/README.md).','','| Document | Observation | Related claims |','|---|---|---|'];
const names=['Ontology','Indexing','Pro-code agents','Apollo','Ontology peering'];
const reviewed=observations.filter(o=>o.status==='PUBLISHED_CONTRACT_OBSERVED');
const proposed=observations.filter(o=>o.status==='PROPOSED_SOURCE_OBSERVATION');
const md=x=>String(Array.isArray(x)?x.join(' · '):x??'').replaceAll('|','\\|').replaceAll('\n',' ');
reviewed.forEach((o,i)=>lines.push('| ['+names[i]+']('+sources.get(o.source_id).url+') | '+local(o.id)+' | '+claims.filter(c=>c.related_observation_ids.includes(o.id)).map(c=>local(c.id)).join(' ')+' |'));
for(const o of reviewed) lines.push('','### '+o.id,'',md(o.observation),'','**Scope**  '+md(o.limit),'','[Read the original section · '+md(o.section)+']('+sources.get(o.source_id).url+')');
lines.push('','## Proposed source observations','','These records document what a specific source says or exposes, with scope limits. They are candidates for the later EWTAR review, not confirmations of the linked architectural hypotheses. Patent disclosure, public code and community reports are different evidence types.','','| Source | Proposed record |','|---|---|');
for(const o of proposed) lines.push('| '+url(o.source_id)+' | '+local(o.id)+' |');
for(const o of proposed) lines.push('','### '+o.id,'','**PROPOSED · '+md(o.epistemic_kind||'SOURCE_RECORD')+'**','',md(o.observation),'','**Scope and limits**  '+md(o.scope)+' · '+md(o.limit),'','**Locator** '+url(o.source_id)+' · '+md(o.section),'','**Retrieved** '+md(o.retrieved_date)+' · **Historical relation** '+md(o.historical_relation||'not established'));

lines.push('','## Hypotheses','','The 24 entries below retain the original wording, assessment and alternatives. Each source ID links to a classified pointer; evidence context is separate from direct disclosure and never promotes the registered assessment. An empty observation field means that no specific observation has been linked.','','| ID | Topic | Status | Observations |','|---|---|---|---|');
for(const c of claims) lines.push('| '+local(c.id)+' | '+c.domain+' | '+c.status.toLowerCase()+' | '+(c.related_observation_ids.map(local).join(' ')||'—')+' |');
for(const c of claims){
 lines.push('','### '+c.id,'','**'+c.domain.toUpperCase()+' · '+c.status+'**','',c.claim,'','| Review question | Registered answer |','|---|---|','| What else could explain it? | '+c.alternatives.join(' · ')+' |','| What would we expect? | '+c.prediction+' |','| What would contradict it? | '+c.falsification+' |','| Where should we look next? | '+c.next_evidence+' |','| Related reviewed observations | '+(c.related_observation_ids.map(local).join(' ')||'None linked')+' |','| Related proposed observations (not confirmations) | '+((c.proposed_observation_ids||[]).map(local).join(' ')||'None linked')+' |','| Public pointers | '+(c.public_source_ids.map(url).join(' ')||'None recorded')+' |','| Contextual pointers (not direct corroboration) | '+((c.contextual_source_ids||[]).map(url).join(' ')||'None recorded')+' |','| Source relations | '+((c.source_relationships||[]).map(r=>url(r.source_id||r.id)+' '+md(r.relation||r.status||'')).join(' · ')||'None recorded')+' |','','[Back to the claim index](#hypotheses)');
}
write(join(root,'docs/EVIDENCE_MAP.md'),lines.join('\n')+'\n');
