// Bounded deadline/uncertain effect model. Run node research/unified-core-liveness-model.mjs
// Starts after one controlled dispatch. Each abstract tick has an available durable supervisor;
// receipt and definitive no-effect closure are trusted and latter prevents future application.
// Local report is immutable; external ledger may later resolve. No guarantee that remote
// endpoint responds, no real clocks, scheduler, fairness, failures or distributed deployment.
function verifyLiveness(){
 const alphabet=["stall","effect","receipt","restart","certifyNoEffect"];
 const modes=["strict","noDeadline","resetDeadline","falseFailure","blindRetry"];
 const deadline=3,horizon=5;
 function run(trace,mode){
  let s={ticks:0,age:0,attempts:1,effects:0,closed:false,ledger:"UNKNOWN",report:null,reportAt:null};
  let failures=[];
  for(const event of trace){
   s.ticks++;s.age++;
   if(event==="effect"&&!s.closed&&s.effects<s.attempts)s.effects++;
   if(event==="receipt"&&s.effects===1)s.ledger="CONFIRMED";
   if(event==="certifyNoEffect"&&s.effects===0){s.closed=true;s.ledger="NO_EFFECT"}
   if(event==="restart"&&mode==="resetDeadline")s.age=0;
   if(s.report===null){
    if(s.ledger!=="UNKNOWN"){s.report=s.ledger;s.reportAt=s.ticks;}
    else if(s.age>=deadline&&mode!=="noDeadline"){
     if(mode==="blindRetry"){s.attempts++;s.age=0;}
     else{s.report=mode==="falseFailure"?"NO_EFFECT":"UNRESOLVED";s.reportAt=s.ticks;}
    }
   }
   if(s.ticks>=deadline&&s.report===null&&!failures.includes("MISSED_REPORT_DEADLINE"))failures.push("MISSED_REPORT_DEADLINE");
   if(s.report==="NO_EFFECT"&&!s.closed&&!failures.includes("FALSE_NO_EFFECT"))failures.push("FALSE_NO_EFFECT");
   if(s.attempts>1&&!failures.includes("BLIND_RETRY"))failures.push("BLIND_RETRY");
   if(s.effects>1&&!failures.includes("DUPLICATE_EFFECT"))failures.push("DUPLICATE_EFFECT");
  }
  return {state:s,failures};
 }
 const stats=Object.fromEntries(modes.map(m=>[m,{traces:0,badTraces:0,failures:{},witnesses:{}}]));
 function visit(trace){
  if(trace.length===horizon){
   for(const mode of modes){
    const s=stats[mode],res=run(trace,mode);s.traces++;if(res.failures.length)s.badTraces++;
    for(const f of res.failures){s.failures[f]=(s.failures[f]||0)+1;s.witnesses[f]??={trace,state:res.state}}
   }return;
  }
  for(const e of alphabet)visit([...trace,e])
 }
 visit([]);
 const unresolved=run(Array(horizon).fill("stall"),"strict").state;
 const lateReceipt=run(["stall","stall","stall","effect","receipt"],"strict").state;
 const lateNoEffect=run(["stall","stall","stall","restart","certifyNoEffect"],"strict").state;
 if(stats.strict.badTraces||modes.slice(1).some(m=>!stats[m].badTraces)||unresolved.report!=="UNRESOLVED"||unresolved.ledger!=="UNKNOWN"||lateReceipt.report!=="UNRESOLVED"||lateReceipt.ledger!=="CONFIRMED"||lateNoEffect.ledger!=="NO_EFFECT")throw Error("unexpected");
 return {deadline,horizon,stats,unresolved,lateReceipt,lateNoEffect};
}
console.log(JSON.stringify(verifyLiveness(),null,2));
