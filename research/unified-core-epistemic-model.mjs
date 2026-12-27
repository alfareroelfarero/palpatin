// Bounded research model: four signed literals, all directed non-self edges, unary positive rules.
// Seed mask represents currently eligible grounded support; rule graph fixed within each case.
// Least fixed point versus independent graph traversal; remove one seed, compare warm iteration.
// Root counts are provenance cardinality, not effective sample size or independent evidence.
// No conjunction, negation-as-failure, probabilistic inference, policy, actual retraction storage or runtime.
function verify(){
 const n=4,all=15,edges=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)edges.push([i,j]);
 function step(x,seed,g){let y=seed;for(let k=0;k<edges.length;k++)if((g&(1<<k))&&(x&(1<<edges[k][0])))y|=1<<edges[k][1];return y;}
 function fixed(seed,g,start=0){let x=start;for(let t=0;t<=n+1;t++){let y=step(x,seed,g);if(y===x)return x;x=y;}throw Error("nonconvergence");}
 function oracle(seed,g){let reached=seed;const q=[];for(let i=0;i<n;i++)if(seed&(1<<i))q.push(i);for(let h=0;h<q.length;h++)for(let k=0;k<edges.length;k++)if((g&(1<<k))&&edges[k][0]===q[h]){let j=edges[k][1];if(!(reached&(1<<j))){reached|=1<<j;q.push(j)}}return reached;}
 let graphs=0,baseCases=0,retractions=0,oracleMismatches=0,cyclicFalseSupport=0,witness=null;
 for(let g=0;g<(1<<edges.length);g++){graphs++;for(let seed=0;seed<=all;seed++){const old=fixed(seed,g);baseCases++;if(old!==oracle(seed,g))oracleMismatches++;
 for(let i=0;i<n;i++)if(seed&(1<<i)){const next=seed&~(1<<i),correct=fixed(next,g),warm=fixed(next,g,old);retractions++;if(correct!==oracle(next,g))oracleMismatches++;
 if(warm!==correct){cyclicFalseSupport++;if(!witness)witness={edges:edges.filter((_,k)=>g&(1<<k)),seed,removed:i,correct,warm};}}}}
 // Two signed literals per claim, no implicit rule from contradiction to another claim.
 const status=(m,i)=>["UNKNOWN","POSITIVE_ONLY","NEGATIVE_ONLY","BOTH"][(m>>(2*i))&3];
 const contradiction={claimA:status(fixed(3,0),0),claimB:status(fixed(3,0),1)};
 // Root identity counts are provenance cardinalities, not statistical independence.
 const roots=[{id:"r1",sign:1},{id:"r1",sign:1},{id:"r2",sign:2}];
 const count=(rs)=>({positive:new Set(rs.filter(r=>r.sign===1).map(r=>r.id)).size,negative:new Set(rs.filter(r=>r.sign===2).map(r=>r.id)).size});
 const duplicate={records:roots.length,rootCounts:count(roots),afterRootRetraction:count(roots.filter(r=>r.id!=="r1"))};
 if(oracleMismatches||!cyclicFalseSupport||contradiction.claimA!=="BOTH"||contradiction.claimB!=="UNKNOWN")throw Error("unexpected");
 return {graphs,baseCases,retractions,oracleMismatches,cyclicFalseSupport,witness,contradiction,duplicate};
}
console.log(JSON.stringify(verify(),null,2));
