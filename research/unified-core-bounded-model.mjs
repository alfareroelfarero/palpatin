// VELVET research-only bounded model. Run: node research/unified-core-bounded-model.mjs
// Not a runtime, proof of general architecture, or vendor benchmark.
// One budget unit, two tasks, monotonic one-time revocation, abstract atomic dispatch.
// No refund, cancellation, concurrent distributed store, liveness or endpoint timing model.
// Mutants deliberately remove one guard; shortest BFS counterexamples are expected.
function explore(mutant="none"){
  // Abstract transition system: two tasks, one shared budget unit, one possible revocation.
  // Sending at the last controlled boundary is atomic in this model; real remote endpoints are not.
  const start={rev:0,remaining:1,jobs:[{phase:"proposed",auth:-1,effects:0},{phase:"proposed",auth:-1,effects:0}],badAuth:false};
  const queue=[{s:start,trace:[]}],seen=new Set([JSON.stringify(start)]);let n=0,edges=0;
  const fail=s=>s.remaining<0||s.remaining+s.jobs.filter(j=>j.phase!=="proposed").length!==1?"budget conservation":s.badAuth?"stale authority at dispatch":s.jobs.some(j=>j.effects>1)?"duplicate external effect":null;
  for(let head=0;head<queue.length;head++){
    const {s,trace}=queue[head];n++;
    const bad=fail(s);if(bad)return {mutant,states:n,edges,violation:bad,trace};
    const add=(label,fn)=>{const t=JSON.parse(JSON.stringify(s));fn(t);edges++;const k=JSON.stringify(t);if(!seen.has(k)){seen.add(k);queue.push({s:t,trace:[...trace,label]});}};
    if(s.rev===0)add("revoke authority",t=>{t.rev=1;});
    for(let i=0;i<2;i++){
      const j=s.jobs[i];
      if(j.phase==="proposed"&&s.rev===0&&(s.remaining>0||mutant==="budget"))add(`reserve job ${i}`,t=>{t.remaining--;t.jobs[i].phase="reserved";t.jobs[i].auth=t.rev;});
      if(j.phase==="reserved"&&((s.rev===0&&j.auth===s.rev)||mutant==="auth"))add(`dispatch job ${i}`,t=>{if(t.rev!==0||t.jobs[i].auth!==t.rev)t.badAuth=true;t.jobs[i].phase="sent";t.jobs[i].effects++;});
      if(j.phase==="sent"){add(`receipt job ${i}`,t=>{t.jobs[i].phase="confirmed";});add(`lose receipt job ${i}`,t=>{t.jobs[i].phase="unknown";});}
      if(j.phase==="unknown"&&mutant==="retry"&&s.rev===0)add(`blind retry job ${i}`,t=>{t.jobs[i].phase="sent";t.jobs[i].effects++;});
      // Safe replay is stuttering; unknown is deliberately not auto-retried.
    }
  }
  return {mutant,states:n,edges,violation:null};
}
const results = ["none","budget","auth","retry"].map(explore);
console.log(JSON.stringify(results,null,2));
if(results[0].violation || results.slice(1).some(r=>!r.violation)) throw new Error("Unexpected bounded-model result");
