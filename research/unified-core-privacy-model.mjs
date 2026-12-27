// Bounded deterministic release-aware paired-trace experiment, synthetic observables.
// Public output includes modeled metadata and abstract timing; actual microarchitecture,
// adaptive attacker, stochastic channels, multi-tenant load and production are untested.
// First authorized differing release ends comparison: this is prefix noninterference,
// not a proof of post-release secrecy or complete declassification security.
function verifyPrivacy(){
 // Two worlds differ only in high-secret presence and bit. Public requests identical.
 // Public output includes result, exposed metadata and abstract timing class.
 const alphabet=["publicRead","restrictedRead","publicCount","publicTrace","publicCache","publicQuery","grantRelease","revokeRelease"];
 const modes=["strict","metadata","cacheTiming","revocation","aggregate"];
 function run(secret,trace,mode){
  let grant=false,highCache=false;const out=[];
  for(const a of trace){
   if(a==="grantRelease"){grant=true;out.push("GRANT");continue}
   if(a==="revokeRelease"){grant=false;out.push("REVOKE");continue}
   if(a==="restrictedRead"){highCache=secret!==0;out.push("HIGH_EVENT");continue}
   if(a==="publicRead"){out.push("PUBLIC:1");continue}
   if(a==="publicCount"){out.push("COUNT:"+(mode==="aggregate"?1+Number(secret!==0):1));continue}
   if(a==="publicTrace"){out.push(mode==="metadata"?"TRACE:"+Number(secret!==0):"TRACE:PUBLIC");continue}
   if(a==="publicCache"){out.push(mode==="cacheTiming"&&highCache?"PUBLIC:FAST":"PUBLIC:PADDED");continue}
   if(a==="publicQuery"){out.push(grant||mode==="revocation"&&highCache?"RELEASE:"+secret:"DENIED");continue}
  }return out;
 }
 // Release-aware prefix equivalence: compare outputs until an authorized release
 // reveals different secret values. If equal released values, continue comparison.
 function mismatch(s,t,tr,mode){
  const a=run(s,tr,mode),b=run(t,tr,mode);let grant=false;
  for(let i=0;i<tr.length;i++){
   if(tr[i]==="grantRelease")grant=true;
   if(tr[i]==="revokeRelease")grant=false;
   if(tr[i]==="publicQuery"&&grant&&a[i]!==b[i])return null; // explicitly permitted release ends this comparison
   if(a[i]!==b[i])return {index:i,observables:[a[i],b[i]]};
  }return null;
 }
 const result=Object.fromEntries(modes.map(m=>[m,{pairs:0,violations:0,witness:null}]));
 let traces=0;
 function visit(tr,depth){
  traces++;
  for(let s=0;s<3;s++)for(let t=s+1;t<3;t++)for(const mode of modes){
   const x=result[mode];x.pairs++;const bad=mismatch(s,t,tr,mode);
   if(bad){x.violations++;x.witness??={worlds:[s,t],trace:tr,...bad};}
  }
  if(depth)for(const a of alphabet)visit([...tr,a],depth-1);
 }
 visit([],4);
 if(result.strict.violations||modes.slice(1).some(m=>!result[m].violations))throw Error("negative control failure");
 return {traces,result};
}
console.log(JSON.stringify(verifyPrivacy(),null,2));
