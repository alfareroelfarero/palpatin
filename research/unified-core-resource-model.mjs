// VELVET research: finite resource liability model. Run node research/unified-core-resource-model.mjs
// Two jobs, one unit hard budget, one attempt per job, externally enforced one-unit maximum cost.
// Authoritative final settlement closes all future liability; an unverified timeout/expiry does not.
// Exhaustive reachable states/edges with negative controls. No real provider billing, database,
// clocks, multi-dimensional budgets, pricing drift, or concurrency implementation tested.
function verify(){
 const cap=1, modes=["strict","releaseOnTimeout","releaseOnExpiry","duplicateSettlement","unfundedDispatch"];
 function explore(mode){
  // p: 0 new, 1 reserved, 2 dispatched, 3 unknown, 4 final, 5 cancelled before dispatch.
  // hold is an outstanding worst-case reservation; billed is actual irrevocable charge;
  // posted counts ledger settlements. Each external attempt is capped at one unit.
  const init={jobs:[{p:0,hold:0,billed:0,posted:0},{p:0,hold:0,billed:0,posted:0}]};
  const key=s=>JSON.stringify(s);
  const q=[{s:init,parent:-1,label:"initial"}],seen=new Set([key(init)]);
  let edges=0,badEdges=0;const violations={},witnesses={};
  const total=s=>s.jobs.reduce((n,j)=>n+j.hold+j.posted,0);
  function checks(s){
   const bad=[];
   if(total(s)>cap)bad.push("LEDGER_OVER_CAP");
   if(s.jobs.reduce((n,j)=>n+j.billed,0)>cap)bad.push("ACTUAL_OVER_CAP");
   if(s.jobs.some(j=>(j.p===2||j.p===3)&&j.hold!==1))bad.push("UNFUNDED_OUTSTANDING");
   if(s.jobs.some(j=>j.posted>j.billed))bad.push("DUPLICATE_SETTLEMENT");
   if(s.jobs.some(j=>j.p===4&&j.posted!==j.billed))bad.push("FINAL_MISMATCH");
   const exposure=s.jobs.reduce((n,j)=>n+(j.p===1||j.p===2||j.p===3?1:j.billed),0);
   if(exposure>cap)bad.push("EXPOSURE_OVER_CAP");
   return bad;
  }
  for(let h=0;h<q.length;h++){const s=q[h].s;
   function add(label,i,fn){const t={jobs:s.jobs.map(j=>({...j}))};fn(t.jobs[i]);edges++;
    const bad=checks(t);if(bad.length)badEdges++;
    for(const v of bad){violations[v]=(violations[v]||0)+1;if(!witnesses[v]){let tr=[label];for(let p=h;p>0;p=q[p].parent)tr.unshift(q[p].label);witnesses[v]={trace:tr,state:t};}}
    if(!seen.has(key(t))){seen.add(key(t));q.push({s:t,parent:h,label});}
   }
   for(let i=0;i<2;i++){const j=s.jobs[i];
    if(j.p===0&&total(s)<cap)add("reserve "+i,i,x=>{x.p=1;x.hold=1});
    if(j.p===1){add("cancel before dispatch "+i,i,x=>{x.p=5;x.hold=0});add("dispatch "+i,i,x=>{x.p=2});}
    if(j.p===0&&mode==="unfundedDispatch")add("dispatch without reservation "+i,i,x=>{x.p=2});
    if(j.p===2||j.p===3){
     if(!j.billed)add("provider incurs charge "+i,i,x=>{x.billed=1});
     if(j.p===2)add("timeout "+i,i,x=>{x.p=3;if(mode==="releaseOnTimeout")x.hold=0});
     add("lease expiry "+i,i,x=>{x.p=3;if(mode==="releaseOnExpiry")x.hold=0});
     // Definitive final receipt closes liability; no later charge is possible by model assumption.
     add("authoritative final settlement "+i,i,x=>{x.p=4;x.posted=x.billed;x.hold=0});
    }
    if(j.p===4)add("duplicate final receipt "+i,i,x=>{if(mode==="duplicateSettlement"&&x.posted<2)x.posted+=x.billed});
   }
  }
  return {mode,states:q.length,edges,badEdges,violations,witnesses};
 }
 const results=modes.map(explore);
 if(results[0].badEdges||results.slice(1).some(x=>!x.badEdges)||!results[1].violations.ACTUAL_OVER_CAP||!results[2].violations.ACTUAL_OVER_CAP)throw Error("negative control");
 return {cap,results};
}
console.log(JSON.stringify(verify(),null,2));
