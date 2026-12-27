// Research-only finite safety models. Node: node research/unified-core-composition-model.mjs
// Each model is separate; no joint composition, real backend or liveness verified.
function runModels() {
 const models=[
  {name:"causal-cut",init:{a:0,b:0,pa:0,pb:0,read:false},step(s,mut,emit){
   if(!s.a)emit("commit A",{...s,a:1});
   if(s.a&&!s.b)emit("commit B depends on A",{...s,b:1});
   if(s.a&&!s.pa)emit("project A",{...s,pa:1});
   if(s.b&&!s.pb)emit("project B",{...s,pb:1});
   if(!s.read&&(mut||!s.pb||s.pa))emit("accept read",{...s,read:true});
  },bad:s=>s.read&&s.pb&&!s.pa},
  {name:"historical-cutoff",init:{commits:0,snapshot:-1},step(s,mut,emit){
   if(s.commits<2)emit("commit next evidence",{...s,commits:s.commits+1});
   if(s.snapshot===-1&&s.commits>=1)emit("query as-known-at commit 1",{...s,snapshot:mut?s.commits:1});
  },bad:s=>s.snapshot>1},
  {name:"scenario-isolation",init:{sim:false,actual:false,observed:false},step(s,mut,emit){
   if(!s.sim)emit("simulate effect",{...s,sim:true});
   if(!s.actual)emit("confirm real effect",{...s,actual:true});
   if(!s.observed&&(s.actual||(mut&&s.sim)))emit("promote as actual observation",{...s,observed:true});
  },bad:s=>s.observed&&!s.actual}
 ];
 // Read captures a fixed cut. After acceptance there are no projection advances
 // in the read model; other activities may continue in real implementations.
 function explore(m,mut){const q=[{s:m.init,trace:[]}],seen=new Set([JSON.stringify(m.init)]);let edges=0;
 for(let i=0;i<q.length;i++){const {s,trace}=q[i];if(m.bad(s))return {model:m.name,mutant:mut,states:i+1,edges,violation:true,trace};
 if(m.name==="causal-cut"&&s.read)continue;
 m.step(s,mut,(label,t)=>{edges++;const k=JSON.stringify(t);if(!seen.has(k)){seen.add(k);q.push({s:t,trace:[...trace,label]})}});
 }return {model:m.name,mutant:mut,states:q.length,edges,violation:false};}
 const results=models.flatMap(m=>[explore(m,false),explore(m,true)]);
 if(results.some(r=>r.violation!==r.mutant))throw Error("unexpected model result");
 return results;
}
console.log(JSON.stringify(runModels(),null,2));
