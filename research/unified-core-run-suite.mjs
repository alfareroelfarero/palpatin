// Research-only regression runner; Node.js standard library, no external packages.
// Usage: node research/unified-core-run-suite.mjs
// Each script checks its own declared finite properties and negative controls.
// A successful exit is not architectural certification or production verification.
import {spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
const names=["bounded","composition","joint","independence","readset","geometry","intelligence","optimization","privacy","liveness","normalization","contract","epistemic","authority","resource","evolution","physical"];
const results=[];
for(const name of names){
 const path=fileURLToPath(new URL("./unified-core-"+name+"-model.mjs",import.meta.url));
 const p=spawnSync(process.execPath,[path],{encoding:"utf8",timeout:120000,maxBuffer:16*1024*1024});
 let output=null,error=p.error?.message??p.stderr??"";
 try{output=JSON.parse(p.stdout)}catch(e){error+=" "+e.message}
 results.push({name,pass:p.status===0&&output!==null,error,output});
}
console.log(JSON.stringify({scope:"bounded research regression only",passed:results.filter(x=>x.pass).length,total:results.length,results},null,2));
if(results.some(x=>!x.pass))process.exitCode=1;
