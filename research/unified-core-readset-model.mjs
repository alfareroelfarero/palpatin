// Cross-owner write-skew witness. Run node research/unified-core-readset-model.mjs
// Atomic validation+commit is an abstract assumption. Readset must include predicate/range versions and policy/dependencies where relevant. Not a real distributed transaction or proof of general serializability.
function concurrencyStudy(){
 // Two independent canonical owners, each controls one active unit.
 // Global invariant: at least one active unit. Each proposal reads both units.
 const proposal=(s,i)=>s.active[i]&&s.active[1-i]?{i,versions:[...s.versions]}:null;
 const commit=(s,p,mode)=>{
  if(!p)return {state:s,status:"DENIED"};
  if(mode==="owner-CAS"&&p.versions[p.i]!==s.versions[p.i])return {state:s,status:"STALE"};
  if(mode==="readset-CAS"&&p.versions.some((v,i)=>v!==s.versions[i]))return {state:s,status:"STALE"};
  const t={active:[...s.active],versions:[...s.versions]};t.active[p.i]=false;t.versions[p.i]++;return {state:t,status:"COMMITTED"};
 };
 const rows=[];
 for(const mode of ["owner-CAS","readset-CAS"]){
  let schedules=0,violations=0,stale=0,witness=null;
  for(const a of [false,true])for(const b of [false,true]){
   if(!a&&!b)continue;
   const s={active:[a,b],versions:[0,0]};
   for(const order of [[0,1],[1,0]]){
    const p=order.map(i=>proposal(s,i));let t=s;const log=[];
    for(const x of p){const result=commit(t,x,mode);t=result.state;log.push(result.status);if(result.status==="STALE")stale++;}
    schedules++;
    if(!t.active.some(Boolean)){violations++;witness??={initial:s,order,log,final:t};}
   }
  }
  rows.push({mode,schedules,violations,stale,witness});
 }
 if(rows[0].violations!==2||rows[1].violations!==0||rows[1].stale!==2)throw Error(JSON.stringify(rows));
 return rows;
}
console.log(JSON.stringify(concurrencyStudy(),null,2));
