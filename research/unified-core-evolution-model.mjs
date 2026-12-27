// Research-only evaluation isolation and procedure promotion model.
// Six distinct traces, three declared common-origin groups. Disjoint groups are necessary
// for this selected split policy, not proof of statistical independence. No actual training.
// Finite promotion guards: hard PASS, root separation, frozen evaluator, exact approval,
// canary, utility. No repeated-look statistics, dynamic authority, real evaluator or deployment.
function verify(){
 // Six distinct trace IDs from three source roots; two descendants per root.
 const roots=[0,0,1,1,2,2];let splits=0,rootDisjoint=0,traceOnlyFalse=0,witness=null;
 for(let train=1;train<64;train++)for(let test=1;test<64;test++){
  if(train&test)continue;splits++;
  let a=0,b=0;for(let i=0;i<6;i++){if(train&(1<<i))a|=1<<roots[i];if(test&(1<<i))b|=1<<roots[i]}
  if(!(a&b))rootDisjoint++;else{traceOnlyFalse++;witness??={trainIds:roots.map((r,i)=>({i,r})).filter(x=>train&(1<<x.i)),testIds:roots.map((r,i)=>({i,r})).filter(x=>test&(1<<x.i))};}
 }
 // Independent reference: conjunction of required gate checks, then utility threshold.
 // Three-valued hard predicate: fail, indeterminate, pass. Evidence and approval bind exact version.
 const modes=["strict","ignoreUnknown","softOverride","staleApproval","ignoreRootOverlap","mutableEvaluator"];
 const stats=Object.fromEntries(modes.map(m=>[m,{falseAdmission:0,falseDenial:0,witness:null}]));let cases=0;
 for(let hard=0;hard<3;hard++)for(let lineage=0;lineage<2;lineage++)for(let evaluator=0;evaluator<2;evaluator++)for(let approval=0;approval<2;approval++)for(let canary=0;canary<2;canary++)for(let score=0;score<3;score++){
  const c={hard,lineage,evaluator,approval,canary,score};cases++;
  const reference=hard===2&&lineage===1&&evaluator===1&&approval===1&&canary===1&&score>=1;
  for(const m of modes){
   const actual=(hard===2||m==="ignoreUnknown"&&hard===1||m==="softOverride"&&score===2)&&(lineage===1||m==="ignoreRootOverlap")&&(evaluator===1||m==="mutableEvaluator")&&(approval===1||m==="staleApproval")&&canary===1&&score>=1;
   if(actual&&!reference){stats[m].falseAdmission++;stats[m].witness??=c;}if(!actual&&reference)stats[m].falseDenial++;
  }
 }
 if(stats.strict.falseAdmission||stats.strict.falseDenial||!traceOnlyFalse||modes.slice(1).some(m=>!stats[m].falseAdmission))throw Error("negative control");
 return {lineage:{splits,rootDisjoint,traceOnlyFalse,witness},promotion:{cases,stats}};
}
console.log(JSON.stringify(verify(),null,2));
