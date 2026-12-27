// VELVET research-only optimization models. Run node research/unified-core-optimization-model.mjs
// Finite deterministic requests, synthetic cost units, no real latency or side-channel tests.
// Cache key is sufficient only in this toy domain; no real policy engine or eviction.
// Allocation: three pure artifacts and three optional tasks, all artifacts unit cost,
// positive additive task utilities, fixed task eligibility, shared artifacts prequalified.
// Exact enumeration; no scheduler timing, shared overhead, fairness or dynamic budgets.
function study(){
 // Request universe: scope, source version, policy epoch, authorization.
 // Deterministic output encodes all three; denied requests cannot consult cache.
 const requests=[];for(let scope=0;scope<2;scope++)for(let version=0;version<2;version++)for(let policy=0;policy<2;policy++)for(let allowed=0;allowed<2;allowed++)requests.push({scope,version,policy,allowed});
 const output=r=>`${r.scope}/${r.version}/${r.policy}`;
 const modes=["full","exact","omitScope","omitVersion","omitPolicy","skipAuthorization"];
 function execute(trace,mode){
  let cost=0,errors=0,deniedLookups=0;const cache=new Map();
  for(const r of trace){
   const expected=r.allowed?output(r):"DENIED";
   let actual;
   if(!r.allowed&&mode!=="skipAuthorization")actual="DENIED";
   else{
    if(!r.allowed)deniedLookups++;
    const key=[mode==="omitScope"?"*":r.scope,mode==="omitVersion"?"*":r.version,mode==="omitPolicy"?"*":r.policy].join("/");
    if(mode!=="full"&&cache.has(key))actual=cache.get(key);
    else{actual=output(r);cost++;if(mode!=="full")cache.set(key,actual);}
   }
   if(actual!==expected)errors++;
  }
  return {cost,errors,deniedLookups};
 }
 const cacheStats=Object.fromEntries(modes.map(m=>[m,{computations:0,wrongTraces:0,wrongResults:0,deniedLookups:0}]));
 let traces=0;
 for(const a of requests)for(const b of requests)for(const c of requests)for(const d of requests){
  traces++;for(const m of modes){const x=execute([a,b,c,d],m),s=cacheStats[m];s.computations+=x.cost;s.wrongTraces+=Number(x.errors>0);s.wrongResults+=x.errors;s.deniedLookups+=x.deniedLookups;}
 }
 // Three independent optional tasks; each needs one or more of three pure artifacts.
 // Costs of distinct artifacts are additive; tasks have positive utilities.
 const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 function opt(deps,values,allowed,budget){
  let best=0;
  for(let subset=0;subset<8;subset++){
   if(subset&~allowed)continue;
   let union=0,v=0;for(let i=0;i<3;i++)if(subset&(1<<i)){union|=deps[i];v+=values[i];}
   if(pop(union)<=budget)best=Math.max(best,v);
  }return best;
 }
 // independent oracle: enumerate which artifacts are funded, then all eligible tasks
 // whose prerequisites fit; positive utility makes selecting all such tasks optimal.
 function oracle(deps,values,allowed,budget){
  let best=0;
  for(let artifacts=0;artifacts<8;artifacts++){
   if(pop(artifacts)>budget)continue;
   let v=0;for(let i=0;i<3;i++)if((allowed&(1<<i))&&!(deps[i]&~artifacts))v+=values[i];
   best=Math.max(best,v);
  }return best;
 }
 function local(deps,values,allowed,budget){
  let v=0;
  for(const i of [0,1,2].sort((a,b)=>values[b]*pop(deps[a])-values[a]*pop(deps[b])||a-b)){
   if(!(allowed&(1<<i)))continue;const c=pop(deps[i]);
   if(c<=budget){budget-=c;v+=values[i];}
  }return v;
 }
 let cases=0,mismatches=0,better=0,eq=0,maxGap=0,witness=null;
 for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let c=1;c<8;c++)for(let u=1;u<=3;u++)for(let v=1;v<=3;v++)for(let w=1;w<=3;w++)for(let allowed=0;allowed<8;allowed++)for(let budget=0;budget<=3;budget++){
  const deps=[a,b,c],values=[u,v,w],x=opt(deps,values,allowed,budget),o=oracle(deps,values,allowed,budget),g=local(deps,values,allowed,budget);
  cases++;if(x!==o)mismatches++;if(x<g)throw Error("local exceeds optimum");
  if(x>g){better++;if(x-g>maxGap){maxGap=x-g;witness={deps,values,allowed,budget,global:x,local:g}}}else eq++;
 }
 if(cacheStats.exact.wrongResults||cacheStats.exact.deniedLookups||mismatches||!better||modes.slice(2).some(m=>!cacheStats[m].wrongResults))throw Error("unexpected");
 return {cache:{traces,stats:cacheStats,saved:cacheStats.full.computations-cacheStats.exact.computations},allocation:{cases,mismatches,better,equal:eq,maxGap,witness}};
}
console.log(JSON.stringify(study(),null,2));
