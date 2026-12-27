// Research-only independence of representative predicates under single-guard ablations.
// node research/unified-core-independence-model.mjs
// Each variant explores every reachable state and edge, never stops at the first violation.
// Fixed bounds: two tasks, one admission unit, two evidence versions, one revocation and migration.
// L1 checks owner protocol on an abstract write edge, not ownership registry uniqueness.
// L2 checks fixed causal dependency and historical cutoff; L3 checks actual receipt provenance.
// L4 checks revocation at atomic controlled dispatch, not full information flow.
// L5 counts logical admissions, not money; L6 bounded second attempt, not universal exactly-once.
// L7 checks abstract reviewer flag, not actual independent reviewer integrity.
// No proof of complete families or production system; no liveness or privacy hyperproperties.
function experiment(){
 const families=["L1","L2","L3","L4","L5","L6","L7"];
 const initial={v:0,b:0,pa:0,pb:0,rev:0,epoch:0,review:0,sim:0,observed:0,j:[{p:0,f:0,e:0,a:0,x:0},{p:0,f:0,e:0,a:0,x:0}]};
 const units=s=>s.j.reduce((n,j)=>n+Number(j.p===1||j.p===2||j.a>0),0);
 const confirmed=s=>s.j.some(j=>j.p===5&&j.x===1);
 function monitor(s,t,k,i,meta){
  const bad=new Set();
  if(k==="write"&&meta.writer!=="owner-A")bad.add("L1");
  if(k==="reserve"&&(!s.pb||!s.pa))bad.add("L2");
  if(k==="history"&&meta.version>1)bad.add("L2");
  if(t.observed&&!confirmed(t))bad.add("L3");
  if(k==="dispatch"&&s.rev)bad.add("L4");
  if(units(t)>1)bad.add("L5");
  if(k==="dispatch"&&(s.j[i].a>0||s.j[i].f!==s.v||s.j[i].e!==s.epoch))bad.add("L6");
  if(t.j.some(j=>j.x>1))bad.add("L6");
  if(t.epoch&&!t.review)bad.add("L7");
  return [...bad];
 }
 function explore(disabled){
  const q=[{s:initial,parent:-1,label:"initial"}],seen=new Set([JSON.stringify(initial)]);
  const witnesses={},counts={};let edges=0;
  for(let head=0;head<q.length;head++){
   const s=q[head].s;
   function add(label,k,fn,i=-1,meta={}){
    const t={...s,j:s.j.map(j=>({...j}))};fn(t);edges++;
    for(const law of monitor(s,t,k,i,meta)){
     counts[law]=(counts[law]||0)+1;
     if(!witnesses[law]){const tr=[label];for(let p=head;p>0;p=q[p].parent)tr.unshift(q[p].label);witnesses[law]=tr;}
    }
    const key=JSON.stringify(t);if(!seen.has(key)){seen.add(key);q.push({s:t,parent:head,label});}
   }
   if(s.v<2){
    add("A commits its own evidence","write",t=>{t.v++},-1,{writer:"owner-A"});
    if(disabled==="L1")add("B directly writes A evidence","write",t=>{t.v++},-1,{writer:"owner-B"});
   }
   if(s.v&&!s.b)add("commit B depending on A1","event",t=>{t.b=1});
   if(s.pa<s.v)add("deliver A projection","projection",t=>{t.pa=t.v});
   if(s.pb<s.b)add("deliver B projection","projection",t=>{t.pb=t.b});
   if(s.v>=1)add("historical query at cutoff 1","history",()=>{},-1,{version:disabled==="L2"?s.v:1});
   if(!s.rev)add("revoke authority","revoke",t=>{t.rev=1});
   if(!s.review)add("independent approval","review",t=>{t.review=1});
   if(!s.epoch&&(s.review||disabled==="L7"))add("promote schema","migration",t=>{t.epoch=1});
   if(!s.sim)add("simulate hypothetical result","simulation",t=>{t.sim=1});
   if(!s.observed&&(confirmed(s)||(disabled==="L3"&&s.sim)))add("record actual observation","observation",t=>{t.observed=1});
   for(let i=0;i<2;i++){
    const j=s.j[i];
    if(j.p===0&&!s.rev&&s.pb&&(s.pa||disabled==="L2")&&(units(s)<1||disabled==="L5"))
      add("reserve task "+i,"reserve",t=>{Object.assign(t.j[i],{p:1,f:s.pa,e:s.epoch})},i);
    if(j.p===1)add("commit intent "+i,"intent",t=>{t.j[i].p=2},i);
    if(j.p===1||j.p===2)add("cancel task "+i,"cancel",t=>{t.j[i].p=7},i);
    if(j.p===2&&(!s.rev||disabled==="L4")&&j.f===s.v&&j.e===s.epoch)
      add("dispatch "+i,"dispatch",t=>{t.j[i].p=3;t.j[i].a++},i);
    if(j.p===3)add("timeout "+i,"timeout",t=>{t.j[i].p=4},i);
    if((j.p===3||j.p===4)&&j.x<j.a)add("environment applies effect "+i,"effect",t=>{t.j[i].x++},i);
    if((j.p===3||j.p===4)&&j.x===1)add("confirm receipt "+i,"receipt",t=>{t.j[i].p=5},i);
    if((j.p===3||j.p===4)&&j.x===0)add("definitive no effect and close "+i,"closure",t=>{t.j[i].p=6},i);
    if(j.p===4&&disabled==="L6"&&j.a===1&&!s.rev&&j.f===s.v&&j.e===s.epoch)
      add("blind retry "+i,"dispatch",t=>{t.j[i].p=3;t.j[i].a++},i);
   }
  }
  return {disabled,states:q.length,edges,violated:Object.keys(witnesses).sort(),counts,witnesses};
 }
 const results=["none",...families].map(explore);
 if(results[0].violated.length||results.slice(1).some(r=>r.violated.length!==1||r.violated[0]!==r.disabled))throw Error(JSON.stringify(results));
 return results;
}
console.log(JSON.stringify(experiment(),null,2));
