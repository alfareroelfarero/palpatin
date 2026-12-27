// Research-only access-boundary finite regression. node research/unified-core-authority-model.mjs
// Fixed root/child grant, purpose/zone/obligation bits, durable authoritative epochs,
// five events per trace. A cached permit never substitutes for current validation.
// Restoration recovers a cached permit, not the authoritative epoch store.
// Abstract atomic release guard; no real IAM, network race, clocks or remote enforcement.
function verify(){
 // Synthetic access to one protected resource through a root/child grant.
 // A request passes entitlement, purpose, zone, obligation and two grant epochs.
 const modes=["strict","leafOnly","stalePermit","omitPurpose","omitObligation","restoreStale"];
 const alphabet=["check","revokeRoot","revokeChild","changePurpose","changeZone","clearObligation","restoreCache","release"];
 function run(trace,mode){
  let root=0,child=0,purpose=true,zone=true,obligation=true,permit=null,backup=null;
  let bad=0,releases=0,witness=null;
  for(let i=0;i<trace.length;i++){
   const event=trace[i],eligible=root===0&&child===0&&purpose&&zone&&obligation;
   if(event==="check"){permit=eligible?{root,child,purpose,zone,obligation}:null;if(permit&&!backup)backup={...permit};}
   if(event==="revokeRoot")root=1;
   if(event==="revokeChild")child=1;
   if(event==="changePurpose")purpose=false;
   if(event==="changeZone")zone=false;
   if(event==="clearObligation")obligation=false;
   if(event==="restoreCache")permit=backup?{...backup}:null;
   if(event==="release"){
    const allowed=!!permit&&(mode==="stalePermit"||(
     (mode==="leafOnly"||mode==="restoreStale"&&trace.slice(0,i).includes("restoreCache")||permit.root===root)&&
     permit.child===child&&(mode==="omitPurpose"||permit.purpose===purpose)&&permit.zone===zone&&
     (mode==="omitObligation"||obligation&&permit.obligation===obligation)));
    if(allowed){releases++;if(!eligible){bad++;witness??={step:i,root,child,purpose,zone,obligation};}}
   }
  }
  return {bad,releases,witness};
 }
 const stats=Object.fromEntries(modes.map(m=>[m,{traces:0,badTraces:0,badReleases:0,witness:null}]));
 let traces=0;
 function visit(trace,remaining){if(!remaining){traces++;for(const m of modes){const x=run(trace,m),s=stats[m];s.traces++;s.badTraces+=Number(x.bad>0);s.badReleases+=x.bad;if(x.bad&&!s.witness)s.witness={trace,...x.witness};}return;}for(const a of alphabet)visit([...trace,a],remaining-1);}
 visit([],5);
 if(stats.strict.badTraces||modes.slice(1).some(m=>!stats[m].badTraces))throw Error("negative control");
 return {traces,stats};
}
console.log(JSON.stringify(verify(),null,2));
