// Small logical counterexamples, not a production policy or temporal engine.
// Finite poset, monotonic received/commit ticks, fixed XOR decision problem.
// Run node research/unified-core-normalization-model.mjs
function verify(){
 // Scope preorder example: incomparable common lower bounds a,b of p,q.
 const nodes=["zero","a","b","p","q"], edges=[["zero","a"],["zero","b"],["a","p"],["a","q"],["b","p"],["b","q"]];
 const le=(x,y)=>x===y||edges.some(([a,b])=>a===x&&le(b,y));
 const common=nodes.filter(x=>le(x,"p")&&le(x,"q"));
 const greatest=common.filter(x=>common.every(y=>le(y,x)));
 if(greatest.length||common.join(",")!=="zero,a,b")throw Error("poset");
 // All acquisition/commit/cut times on a 4-tick grid, with receive<=commit.
 // Retrieval-only test accepts data not yet canonical.
 let cases=0,unsafeRetrievedOnly=0,correctMismatches=0,witness=null;
 for(let received=0;received<4;received++)for(let committed=received;committed<4;committed++)for(let cutoff=0;cutoff<4;cutoff++){
  cases++;const oracle=committed<=cutoff;const safe=received<=cutoff&&committed<=cutoff;
  if(safe!==oracle)correctMismatches++;
  if(received<=cutoff&&!oracle){unsafeRetrievedOnly++;witness??={received,committed,cutoff}}
 }
 // Restricted one-step stop vs bounded two-step joint acquisition from fixed XOR model.
 const worlds=[[0,0],[0,1],[1,0],[1,1]];
 const risk=ws=>10*Math.min(ws.filter(([a,b])=>a!==b).length,ws.filter(([a,b])=>a===b).length)/ws.length;
 const terminal=risk(worlds);
 const one=1+([0,1].reduce((s,v)=>s+risk(worlds.filter(w=>w[0]===v)),0)/2);
 const two=2;
 if(correctMismatches||!unsafeRetrievedOnly||terminal!==5||one!==6||two>=terminal)throw Error("unexpected");
 return {authority:{commonLowerBounds:common,greatestLowerBounds:greatest,explicitRequestChecks:common.map(request=>({request,allowedByBoth:le(request,"p")&&le(request,"q")}))},time:{cases,unsafeRetrievedOnly,correctMismatches,witness},stopping:{terminal,oneAcquisition:one,twoAcquisitions:two}};
}
console.log(JSON.stringify(verify(),null,2));
