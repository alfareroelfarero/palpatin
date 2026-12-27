// Research-only exact finite adaptive acquisition model. Run node research/unified-core-intelligence-model.mjs
// Four equiprobable latent states, two deterministic binary tests, depth <=2,
// fixed permissions, test cost 1, terminal classification error loss 10.
// DP memo scoped to one target/test configuration. Independent policy-tree enumeration
// includes redundant tests (never useful at positive cost). No LLM, learned posterior,
// statistical inference, real latency, human review, evolving policy or production tested.
function study(){
 // Four equiprobable latent states, binary target defined by a mask.
 // Tests reveal membership in a mask deterministically. Each costs 1 loss unit.
 // Wrong terminal action costs 10. Values are unnormalised integer total loss
 // across the currently possible states, so exact arithmetic suffices.
 const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 const terminal=(s,y)=>10*Math.min(pop(s&y),pop(s&(~y&15)));
 function dp(s,y,tests,eligible,budget,memo=new Map()){
  const key=s+":"+eligible+":"+budget;if(memo.has(key))return memo.get(key);
  let best={loss:terminal(s,y),q:-1};
  if(budget&&s)for(let q=0;q<tests.length;q++)if(eligible&(1<<q)){
   const a=s&tests[q],b=s&(~tests[q]&15);
   if(!a||!b)continue;
   const next=eligible&~(1<<q);
   const v=pop(s)+dp(a,y,tests,next,budget-1,memo).loss+dp(b,y,tests,next,budget-1,memo).loss;
   if(v<best.loss)best={loss:v,q};
  }
  memo.set(key,best);return best;
 }
 // Independent enumeration of all allowed binary policy-tree shapes (depth <= 2).
 function brute(s,y,tests,eligible,budget){
  const values=[10*pop(s&y),10*pop(s&(~y&15))];
  if(budget&&s)for(let q=0;q<tests.length;q++)if(eligible&(1<<q)){
   const a=s&tests[q],b=s&(~tests[q]&15),next=eligible&~(1<<q);
   for(const va of brute(a,y,tests,next,budget-1))for(const vb of brute(b,y,tests,next,budget-1))values.push(pop(s)+va+vb);
  }
  return values;
 }
 function greedy(s,y,tests,eligible,budget){
  if(!budget||!s)return terminal(s,y);
  let best=terminal(s,y),q=-1;
  for(let i=0;i<tests.length;i++)if(eligible&(1<<i)){
   let a=s&tests[i],b=s&(~tests[i]&15);
   const v=pop(s)+terminal(a,y)+terminal(b,y);
   if(v<best){best=v;q=i}
  }
  if(q<0)return best;
  return pop(s)+greedy(s&tests[q],y,tests,eligible&~(1<<q),budget-1)+greedy(s&(~tests[q]&15),y,tests,eligible&~(1<<q),budget-1);
 }
 let cases=0,oracleMismatches=0,greedyWorse=0,greedyEqual=0,forbiddenBenefit=0,policyViolations=0,largestGap=0;
 let witness=null;
 for(let y=1;y<15;y++)for(let a=1;a<15;a++)for(let b=1;b<15;b++)for(let allowed=0;allowed<4;allowed++)for(let budget=0;budget<=2;budget++){
  const tests=[a,b],exact=dp(15,y,tests,allowed,budget),oracle=Math.min(...brute(15,y,tests,allowed,budget)),g=greedy(15,y,tests,allowed,budget);
  cases++;if(exact.loss!==oracle)oracleMismatches++;
  if(exact.q>=0&&(!(allowed&(1<<exact.q))||budget===0))policyViolations++;
  if(g<exact.loss)throw Error("greedy beats exact");
  if(g>exact.loss){greedyWorse++;if(g-exact.loss>largestGap){largestGap=g-exact.loss;witness={target:y,tests,allowed,budget,exact:exact.loss/4,greedy:g/4}}}else greedyEqual++;
  if(dp(15,y,tests,3,budget).loss<exact.loss)forbiddenBenefit++;
 }
 const xor={target:6,tests:[3,5],allowed:3,budget:2,exact:dp(15,6,[3,5],3,2).loss/4,greedy:greedy(15,6,[3,5],3,2)/4,oneStep:dp(15,6,[3,5],3,1).loss/4,oneAllowed:dp(15,6,[3,5],1,2).loss/4};
 if(oracleMismatches||policyViolations||!greedyWorse||xor.exact!==2||xor.greedy!==5)throw Error("unexpected");
 return {cases,oracleMismatches,policyViolations,greedyWorse,greedyEqual,forbiddenBenefit,largestGap:largestGap/4,witness,xor};
}
console.log(JSON.stringify(study(),null,2));
