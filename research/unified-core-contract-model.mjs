// Research-only contract boundary models. Run node research/unified-core-contract-model.mjs
// State-name differences are textual, not proof of semantic mismatch without mapping review.
// Fixed identity/scope/payload/permission bits, three requests, atomic simulated commits.
// Inbox experiment assumes recoverable local transaction and eventual redelivery; no real DB,
// concurrent requests, retention, cryptographic collisions or external effect guarantees.
function verify(){
 const source={workflow:["CREATED","RUNNING","WAITING_EVENT","WAITING_HUMAN","WAITING_CHILD","WAITING_RECONCILIATION","COMPLETED","FAILED","CANCELLED","SUSPENDED"],projection:["ABSENT","BUILDING","VALIDATING","READY","SERVING","BUILDING_REPLACEMENT","VALIDATING_REPLACEMENT","READY_REPLACEMENT","CUTOVER","RETIRED_OLD"]};
 const contract={workflow:["CREATED","RUNNING","WAITING_EVENT","WAITING_HUMAN","WAITING_CHILD","SUSPENDED","COMPLETED","FAILED","CANCELLED"],projection:["ABSENT","BUILDING","READY","SERVING","BUILDING_REPLACEMENT","CUTOVER_PENDING","RETIRED","FAILED"]};
 const gaps=Object.fromEntries(Object.keys(source).map(k=>[k,source[k].filter(s=>!contract[k].includes(s))]));
 // Same key within declared scope, exact semantic payload binding, independent current authorization for result release.
 const reqs=[];for(let scope=0;scope<2;scope++)for(let key=0;key<2;key++)for(let payload=0;payload<2;payload++)for(let allowed=0;allowed<2;allowed++)reqs.push({scope,key,payload,allowed});
 function oracle(trace){const committed=[];const out=[];for(const r of trace){const prev=committed.find(x=>x.scope===r.scope&&x.key===r.key);if(!r.allowed)out.push("DENIED");else if(!prev){committed.push(r);out.push("COMMIT:"+r.payload)}else if(prev.payload!==r.payload)out.push("CONFLICT");else out.push("REPLAY:"+prev.payload)}return {out,count:committed.length};}
 function exec(trace,mode){const store=new Map(),out=[];let count=0;for(const r of trace){const k=(mode==="omitScope"?"":r.scope+":")+r.key,prev=store.get(k);if(!r.allowed&&!(mode==="cachedBypass"&&prev!==undefined)){out.push("DENIED");continue}if(prev===undefined||mode==="duplicateCommit"&&prev===r.payload){store.set(k,r.payload);count++;out.push("COMMIT:"+r.payload)}else if(prev!==r.payload&&mode!=="omitPayload")out.push("CONFLICT");else out.push("REPLAY:"+prev)}return {out,count};}
 const modes=["strict","omitScope","omitPayload","cachedBypass","duplicateCommit"];const stats=Object.fromEntries(modes.map(m=>[m,{mismatch:0,witness:null}]));let traces=0;
 for(const a of reqs)for(const b of reqs)for(const c of reqs){const tr=[a,b,c],expected=oracle(tr);traces++;for(const m of modes){const actual=exec(tr,m);if(JSON.stringify(actual)!==JSON.stringify(expected)){stats[m].mismatch++;stats[m].witness??={trace:tr,expected,actual}}}}
 // Atomic inbox marker + local state change: crash after first phase, then recovery redelivery.
 const faultResults={};
 for(const mode of ["atomic","markerFirst","mutationFirst"]){let bad=0;const witnesses=[];for(const crash of ["before","between","after"]){let seen=false,value=0;
 if(crash!=="before"){
 if(mode==="atomic"){if(crash==="after"){seen=true;value++}}
 else if(mode==="markerFirst"){seen=true;if(crash==="after")value++}
 else{value++;if(crash==="after")seen=true}
 }
 if(!seen){seen=true;value++}
 if(value!==1){bad++;witnesses.push({crash,value})}}
 faultResults[mode]={cases:3,bad,witnesses};}
 if(stats.strict.mismatch||modes.slice(1).some(m=>!stats[m].mismatch)||faultResults.atomic.bad||!faultResults.markerFirst.bad||!faultResults.mutationFirst.bad)throw Error("unexpected");
 return {literalStateDifferences:gaps,idempotency:{traces,stats},inbox:faultResults};
}
console.log(JSON.stringify(verify(),null,2));
