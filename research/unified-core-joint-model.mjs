// VELVET joint bounded state explorer — research only.
// Run node research/unified-core-joint-model.mjs
// Assumptions: 2 tasks, 1 unit, 2 evidence versions, one revocation and schema migration,
// atomic controlled dispatch, trusted independent review/receipt, definitive closure oracle,
// retained historical versions. No distributed timing, physical DB, real endpoint or liveness.
// Cancelled task slots are not reused. Budget counts dispatch admission, not monetary settlement.
// Historical reads check an abstract returned version; no actual query engine.
// Edge checks are separate from step guards. All reachable baseline states explored by BFS.
function runJointModel(){
 const initial={v:0,out:0,b:0,pa:0,pb:0,rev:0,epoch:0,review:0,sim:0,observed:0,j:[{p:0,f:0,e:0,r:0,a:0,x:0},{p:0,f:0,e:0,r:0,a:0,x:0}]};
 // p=0 unreserved; 1 reserved; 2 intent committed; 3 dispatched;
 // 4 uncertain; 5 confirmed; 6 definitive no-effect closure; 7 cancelled predispatch.
 // f=target version read; e=schema epoch; r=authorization revision;
 // a=attempts at controlled boundary; x=external effects (environment).
 // Budget counts a reserved/intent job or one spent unit for each dispatched job.
 const units=s=>s.j.reduce((n,j)=>n+Number(j.p===1||j.p===2||j.a>0),0);
 const confirmed=s=>s.j.some(j=>j.p===5&&j.x===1);
 const checkState=s=>{
  if(s.v!==s.out)return "owner commit/outbox atomicity";
  if(s.pa>s.out||s.pb>s.b)return "projection ahead of committed history";
  if(s.b&&s.v<1)return "canonical causal dependency";
  if(units(s)>1)return "shared budget conservation";
  if(s.j.some(j=>j.x>1))return "duplicate non-idempotent external effect";
  if(s.j.some(j=>j.p===5&&j.x!==1))return "receipt without unique effect";
  if(s.j.some(j=>j.p===6&&j.x!==0))return "no-effect closure contradicts observed effect";
  if(s.observed&&!confirmed(s))return "simulated or unconfirmed effect promoted to actual observation";
  if(s.epoch&&!s.review)return "migration without independent review";
  return null;
 };
 function checkEdge(s,t,op,i,read){
  if(op==="reserve"&&(!s.pb||read===0))return "causal cut omitted required predecessor";
  if(op==="history"&&read>1)return "future evidence leaked into historical cut";
  if(op==="dispatch"){
   const j=s.j[i];
   if(s.rev!==0||j.r!==s.rev)return "revoked authority at last controlled boundary";
   if(j.f!==s.v)return "target correction invalidated intent";
   if(j.e!==s.epoch)return "schema migration invalidated intent";
   if(j.a!==0)return "blind retry of unresolved non-idempotent effect";
  }
  return null;
 }
 function explore(mut="none"){
  const q=[{s:initial,parent:-1,label:"initial"}],seen=new Map([[JSON.stringify(initial),0]]);
  let edges=0,violation=null,trace=null;
  for(let head=0;head<q.length&&!violation;head++){
   const s=q[head].s;
   function add(label,change,op="",i=-1,read=0){
    if(violation)return;
    const t={...s,j:s.j.map(j=>({...j}))};change(t);edges++;
    const bad=checkEdge(s,t,op,i,read)||checkState(t);
    if(bad){violation=bad;trace=[label];for(let k=head;k>0;k=q[k].parent)trace.unshift(q[k].label);return;}
    const key=JSON.stringify(t);if(!seen.has(key)){seen.set(key,q.length);q.push({s:t,parent:head,label});}
   }
   if(s.v<2)add("owner commits evidence version "+(s.v+1),t=>{t.v++;if(mut!=="outbox")t.out++;});
   if(s.v&&!s.b)add("commit B depending on A1",t=>{t.b=1;});
   if(s.pa<s.out)add("deliver A projection",t=>{t.pa=t.out;});
   if(s.pb<s.b)add("deliver B projection",t=>{t.pb=t.b;});
   if(s.v>=1)add("historical query at version 1",()=>{},"history",-1,mut==="history"?s.v:1);
   if(!s.rev)add("revoke authority",t=>{t.rev=1;});
   if(!s.review)add("independent reviewer approves migration",t=>{t.review=1;});
   if(!s.epoch&&(s.review||mut==="migration"))add("promote schema epoch",t=>{t.epoch=1;});
   if(!s.sim)add("simulate hypothetical effect",t=>{t.sim=1;});
   if(!s.observed&&(confirmed(s)||(mut==="simulation"&&s.sim)))add("promote actual observation",t=>{t.observed=1;});
   for(let i=0;i<2;i++){
    const j=s.j[i];
    if(j.p===0&&!s.rev&&s.pb&&(s.pa||mut==="causal")&&(units(s)<1||mut==="budget"))
      add("reserve "+i+" from projected cut",t=>{Object.assign(t.j[i],{p:1,f:s.pa,e:s.epoch,r:s.rev});},"reserve",i,s.pa);
    if(j.p===1)add("commit intent "+i,t=>{t.j[i].p=2;});
    if(j.p===1||j.p===2)add("cancel before dispatch "+i,t=>{t.j[i].p=7;});
    if(j.p===2&&(!s.rev||mut==="auth")&&(j.f===s.v||mut==="target")&&(j.e===s.epoch||mut==="epoch"))
      add("dispatch "+i,t=>{t.j[i].p=3;t.j[i].a++;},"dispatch",i);
    if(j.p===3)add("timeout "+i,t=>{t.j[i].p=4;});
    if((j.p===3||j.p===4)&&j.x<j.a)add("environment applies effect "+i,t=>{t.j[i].x++;});
    if((j.p===3||j.p===4)&&j.x===1)add("receive authoritative receipt "+i,t=>{t.j[i].p=5;});
    if((j.p===3||j.p===4)&&j.x===0)add("reconcile definitive no effect and close endpoint "+i,t=>{t.j[i].p=6;});
    if(j.p===4&&mut==="retry"&&!s.rev&&j.f===s.v&&j.e===s.epoch)
      add("blind retry "+i,t=>{t.j[i].p=3;t.j[i].a++;},"dispatch",i);
   }
  }
  return {mutant:mut,discovered:q.length,edges,violation,trace};
 }
 const results=["none","outbox","causal","history","budget","auth","target","epoch","retry","simulation","migration"].map(explore);
 if(results[0].violation||results.slice(1).some(r=>!r.violation))throw new Error(JSON.stringify(results));
 return results;
}
console.log(JSON.stringify(runJointModel(),null,2));
