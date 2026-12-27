// VELVET research: finite typed-DAG algorithms, not production graph engine.
// Run: node research/unified-core-geometry-model.mjs
// All 4-node forward DAGs for causal cuts; all 4^6 typed forward graphs for dependency updates.
// Topological order fixed. Cut assumes complete predecessor metadata. Availability is an explicit
// strict internal eligibility mask, not a general access-control or disclosure algorithm.
// Dependency model is positive Boolean: mandatory AND, one alternative OR group per node.
// All-present -> mask -> all-present; no arbitrary rule edits, cycles, negative inference, deletion,
// temporal intervals, probabilities, physical storage, concurrency or noninterference verified.
// Negative controls: raw available cut, blanket invalidation, semantic relation treated as dependency.
function runGeometry(){
 const n=4,all=(1<<n)-1,pairs=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const bits=m=>Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));
 const closed=(m,edges)=>edges.every(([a,b])=>!(m&(1<<b))||!!(m&(1<<a)));
 function greatest(available,edges){
  let cut=0;
  for(let i=0;i<n;i++)if((available&(1<<i))&&edges.every(([a,b])=>b!==i||!!(cut&(1<<a))))cut|=1<<i;
  return cut;
 }
 let cutCases=0,naiveCutFails=0,cutWitness=null;
 for(let g=0;g<(1<<pairs.length);g++){
  const edges=pairs.filter((_,i)=>g&(1<<i));
  for(let available=0;available<=all;available++){
   const actual=greatest(available,edges);let oracle=0;
   for(let sub=0;sub<=all;sub++)if((sub&available)===sub&&closed(sub,edges))oracle|=sub;
   if(actual!==oracle||!closed(actual,edges))throw Error("cut mismatch");
   cutCases++;
   if(!closed(available,edges)){naiveCutFails++;cutWitness??={edges,available:bits(available),correct:bits(actual)};}
  }
 }
 // 0 absent, 1 mandatory dependency, 2 alternative support, 3 semantic relation.
 // Every node has its own available flag. For this intentionally small positive
 // rule fragment: all mandatory parents valid AND >=1 alternative if declared.
 function evalNode(i,availability,valid,edges){
  if(!(availability&(1<<i)))return false;
  const incoming=edges.filter(e=>e[1]===i);
  const required=incoming.filter(e=>e[2]===1),alt=incoming.filter(e=>e[2]===2);
  return required.every(e=>valid&(1<<e[0]))&&(!alt.length||alt.some(e=>valid&(1<<e[0])));
 }
 function full(availability,edges){
  let valid=0;
  for(let i=0;i<n;i++)if(evalNode(i,availability,valid,edges))valid|=1<<i;
  return valid;
 }
 function impact(changed,edges,includeSemantic=false){
  let affected=changed;
  for(let i=0;i<n;i++)if(affected&(1<<i))for(const [a,b,k] of edges)if(a===i&&(includeSemantic||k!==3))affected|=1<<b;
  return affected;
 }
 function incremental(oldValid,oldAvailability,newAvailability,edges){
  const affected=impact(oldAvailability^newAvailability,edges);let valid=oldValid;
  for(let i=0;i<n;i++)if(affected&(1<<i)){
   if(evalNode(i,newAvailability,valid,edges))valid|=1<<i;else valid&=~(1<<i);
  }
  return {valid,affected};
 }
 let graphCount=0,updates=0,naiveInvalidFails=0,semanticOverreach=0,alternativeWitness=null,semanticWitness=null;
 for(let g=0;g<4**pairs.length;g++){
  let digits=g;const edges=[];
  for(const [a,b] of pairs){const k=digits%4;digits=Math.floor(digits/4);if(k)edges.push([a,b,k]);}
  graphCount++;
  const start=full(all,edges);
  for(let mask=0;mask<=all;mask++){
   const rev=incremental(start,all,mask,edges),oracle=full(mask,edges);
   if(rev.valid!==oracle)throw Error("retraction mismatch");
   const restored=incremental(rev.valid,mask,all,edges);
   if(restored.valid!==start)throw Error("restoration mismatch");
   updates+=2;
   const blanket=start&~rev.affected;
   if(blanket!==oracle){naiveInvalidFails++;alternativeWitness??={edges,revoked:bits(all^mask),affected:bits(rev.affected),correctValid:bits(oracle),blanketValid:bits(blanket)};}
   const mixed=start&~impact(all^mask,edges,true);
   if(mixed!==oracle&&blanket===oracle){semanticOverreach++;semanticWitness??={edges,revoked:bits(all^mask),correctValid:bits(oracle),mixedValid:bits(mixed)};}
  }
 }
 const result={causalCuts:{graphs:1<<pairs.length,cases:cutCases,mismatches:0,naiveCutFails,cutWitness},incremental:{graphs:graphCount,updates,mismatches:0,blanketInvalidationFails:naiveInvalidFails,semanticOnlyAdditionalFailures:semanticOverreach,alternativeWitness,semanticWitness}};
 if(!naiveCutFails||!naiveInvalidFails||!semanticOverreach)throw Error("missing negative controls");
 return result;
}
console.log(JSON.stringify(runGeometry(),null,2));
