// VELVET research-only compact-profile finite transition model.
// Governed internal ingestion, exact query with canonical fallback, independent audit watermark.
// Selected conservative release gate requires online audit and acknowledged version.
// This does NOT model per-read audit records, real database/process/OS identities, network,
// actual recovery, multi-tenancy, concurrency or any external Action. Negative controls are synthetic.
function verify(){
 // Read-only product slice: governed ingestion writes, no external Actions.
 // Two owner versions, independent audit and derived projection, one observed result per state.
 // Chosen profile requires audit acknowledgement for successful disclosure.
 const modes=["strict","splitCommit","earlyProjection","skipAudit","staleRead","workerWrite"];
 function explore(mode){
  const init={version:0,outbox:0,audit:0,projection:0,online:1,policy:1};
  const q=[{s:init,parent:-1,label:"initial"}],seen=new Set([JSON.stringify(init)]);
  let edges=0,bad=0,reads=0;const violations={},witnesses={};
  for(let h=0;h<q.length;h++){
   const s=q[h].s;
   function add(label,t,output=null,extra=[]){
    edges++;
    const errors=[...extra];
    if(t.version!==t.outbox)errors.push("COMMIT_OUTBOX_GAP");
    if(t.projection>t.version||t.projection>t.outbox)errors.push("UNCOMMITTED_PROJECTION");
    if(t.audit>t.outbox)errors.push("UNSUPPORTED_AUDIT");
    if(output!==null){reads++;if(!s.policy)errors.push("UNAUTHORIZED_DISCLOSURE");if(output!==s.version)errors.push("UNLABELLED_STALE_OR_FUTURE");if(!s.online||s.audit<output)errors.push("AUDIT_GATE_BYPASS");}
    if(errors.length){bad++;for(const e of new Set(errors)){violations[e]=(violations[e]||0)+1;if(!witnesses[e]){const trace=[label];for(let p=h;p>0;p=q[p].parent)trace.unshift(q[p].label);witnesses[e]={trace,state:t,output};}}}
    const k=JSON.stringify(t);if(!seen.has(k)){seen.add(k);q.push({s:t,parent:h,label});}
   }
   if(s.version<2&&s.version===s.outbox&&s.policy&&s.online)add("governed ingest commit",{...s,version:s.version+1,outbox:s.outbox+(mode==="splitCommit"?0:1)});
   if(s.outbox<s.version)add("recover missing outbox",{...s,outbox:s.version});
   if(s.online&&s.audit<s.outbox)add("independent audit acknowledge",{...s,audit:s.audit+1});
   if(s.projection<s.outbox)add("validated projection publish",{...s,projection:s.projection+1});
   if(mode==="earlyProjection"&&s.projection<2)add("publish unvalidated candidate",{...s,projection:s.projection+1});
   if(mode==="workerWrite"&&s.version<2&&s.version===s.outbox)add("worker direct canonical write",{...s,version:s.version+1,outbox:s.outbox+1},null,["OWNER_BOUNDARY_BYPASS"]);
   add(s.online?"audit outage":"audit recovery",{...s,online:1-s.online});
   if(s.policy)add("revoke read policy",{...s,policy:0});
   // Exact read profile may use current projection or canonical fallback; stale output not allowed.
   if(s.policy&&(mode==="skipAudit"||s.online&&s.audit>=s.version)){
    const output=mode==="staleRead"?s.projection:s.version;
    add("release exact query",s,output);
   } else add("typed refusal",s);
  }
  return {mode,states:q.length,edges,bad,reads,violations,witnesses};
 }
 const results=modes.map(explore);
 if(results[0].bad||results.slice(1).some(x=>!x.bad))throw Error("negative control");
 return {results};
}
console.log(JSON.stringify(verify(),null,2));
