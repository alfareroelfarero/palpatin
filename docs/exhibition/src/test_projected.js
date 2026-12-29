'use strict';
// Test the actual embedded data + pure client modules. No DOM/browser/deployment claims.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../../..');
const src=fs.readFileSync(path.resolve(__dirname,'../index.html'),'utf8');
const scripts=[...src.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(x=>x[1]);
assert.equal(scripts.length,4);const env={window:{}};vm.runInNewContext(scripts[0],env);const d=JSON.parse(JSON.stringify(env.window.PALP_DATA));
const graph=require('./graph.js'),sim=require('./simulator.js'),app=require('./app.js');
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const canonical=read('reconstruction/provenance/evidence_graph.json'),records=read('reconstruction/CLAIMS.json').claims;
assert.deepEqual(d.graph.nodes.map(x=>[x.id,x.type,x.verification_status,x.review_state,x.origin]),canonical.nodes.map(x=>[x.id,x.type,x.verification_status,x.review_state,x.origin]));
assert.deepEqual(d.graph.edges.map(x=>[x.id,x.source,x.target,x.relation,x.evidence_effect]),canonical.edges.map(x=>[x.id,x.source,x.target,x.relation,x.evidence_effect]));
assert.deepEqual(d.claims.claims.map(x=>[x.id,x.status]),records.map(x=>[x.id,x.status]));
assert.deepEqual(d.trace.steps.map(x=>x.id),Array.from({length:18},(_,i)=>'T'+String(i+1).padStart(2,'0')));
assert.equal(graph.filters(d,{}).length,519);
assert.equal(graph.adjacency(d,'D-001').incoming.length,115);
assert.equal(d.fixture.production_side_effect_authority,false);
for(const [id,stock,unmet] of [['WAIT',960,240],['SIMULATED_SPLIT',720,0]]){const r=sim.calculate(d.fixture,id,96);assert.equal(r.stock,stock);assert.equal(r.unmet,unmet)}
let s=app.initial();s=app.reduce(s,{type:'stop'});assert.equal(app.reduce(s,{type:'next'}).step,0);assert.equal(app.reduce(s,{type:'reset'}).stopped,false);
assert.ok(!/https?:\/\//i.test(scripts[0]));
assert.ok(d.graph.edges.every(e=>e.evidence_effect==='NONE_AUTOMATIC'));
console.log(JSON.stringify({status:'PASS',nodes:519,edges:526,claims:24,steps:18,scope:'actual embedded projection, graph query, deterministic local arithmetic and reducer; no DOM'}));
