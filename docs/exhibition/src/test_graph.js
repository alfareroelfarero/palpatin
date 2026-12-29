'use strict';
// Run with original canonical graph file; no DOM, network, or vendor runtime.
const fs=require('node:fs'),assert=require('node:assert/strict');
const api=require('./graph.js');
const p=process.argv[2];if(!p)throw new Error('Provide evidence_graph.json');
const graph=JSON.parse(fs.readFileSync(p,'utf8'));
const records=graph.nodes,edges=graph.edges,checks=[];
const test=(name,fn)=>{fn();checks.push(name)};
const ids=a=>a.map(x=>x.id).sort();
test('canonical total 519 nodes / 526 edges, unique IDs and resolved endpoints',()=>{
  assert.equal(records.length,519);assert.equal(edges.length,526);
  const known=new Set(ids(records));assert.equal(known.size,519);
  assert.equal(new Set(ids(edges)).size,526);for(const e of edges){assert(known.has(e.source));assert(known.has(e.target));}
});
test('empty filter preserves all canonical IDs; wrapper shape identical',()=>{
  assert.deepEqual(ids(api.filters(graph)),ids(records));
  assert.deepEqual(ids(api.filters({graph})),ids(records));
});
const layerCounts={SOURCE:129,OBSERVATION:112,CLAIM:24,UNKNOWN:12,ALTERNATIVE:90,ASSUMPTION:36,DESIGN:99,MODEL:17};
for(const [k,count] of Object.entries(layerCounts))test('layer '+k+' exact membership',()=>{
  const f=api.filters(graph,{layer:k});assert.equal(f.length,count);assert.deepEqual(ids(f),ids(records.filter(n=>n.type===k)));
});
for(const [k,count] of Object.entries({pinned:70,later:171,unscoped:278}))test('time category '+k+' exact count',()=>{
  const f=api.filters(graph,{time:k});assert.equal(f.length,count);
  for(const n of f){
    if(k==='pinned')assert.equal(n.time.historical_relation,'PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION');
    if(k==='later'){assert.equal(n.time.historical_relation,'NOT_PINNED_TO_HISTORICAL_CUTOFF');assert(n.time.date_retrieved||n.time.retrieved_at);}
    if(k==='unscoped')assert(!n.time||n.time.historical_relation!=='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION'&&!(n.time.historical_relation==='NOT_PINNED_TO_HISTORICAL_CUTOFF'&&(n.time.date_retrieved||n.time.retrieved_at)));
  }
});
for(const [k,v,count] of [['access_status','READ_RELEVANT',121],['access_status','READ_NOT_RELEVANT',4],['access_status','ACCESS_RESTRICTED',4],['review_state','PUBLISHED_CONTRACT_OBSERVED',5],['review_state','PROPOSED_SOURCE_OBSERVATION',107],['verification_status','HYPOTHESIS',112],['verification_status','UNKNOWN',14],['status','UNSPECIFIED_IN_BASELINE',36],['status','REVIEW_REQUIRED',98]])test('status axis '+k+':'+v,()=>{
  const f=api.filters(graph,{status:k+':'+v});assert.equal(f.length,count);assert.deepEqual(ids(f),ids(records.filter(n=>n[k]===v)));
});
test('epistemic FACT does not imply reviewed; 5 reviewed and 107 proposed remain separate',()=>{
  const facts=api.filters(graph,{kind:'FACT'});assert.equal(facts.length,95);
  assert(facts.some(n=>n.review_state==='PROPOSED_SOURCE_OBSERVATION'));
  assert.equal(api.filters(graph,{layer:'CLAIM',kind:'FACT'}).length,0);
  assert.equal(api.filters(graph,{layer:'SOURCE',status:'review_state:PROPOSED_SOURCE_OBSERVATION'}).length,0);
});
test('exact canonical direct neighbors available per claim and all edges reachable',()=>{
  for(const c of records.filter(n=>n.type==='CLAIM')){
    const wanted=new Set([c.id]);for(const e of edges){if(e.source===c.id)wanted.add(e.target);if(e.target===c.id)wanted.add(e.source);}
    assert.deepEqual(ids(api.filters(graph,{claim:c.id})),[...wanted].sort());
  }
  let ins=[],outs=[];
  for(const n of records){
    const a=api.adjacency(graph,n.id);
    assert(a.incoming.every(e=>e.target===n.id));assert(a.outgoing.every(e=>e.source===n.id));
    ins.push(...ids(a.incoming));outs.push(...ids(a.outgoing));
  }
  assert.deepEqual(ins.sort(),ids(edges));assert.deepEqual(outs.sort(),ids(edges));
});
test('all IDs searchable and no matching record removed by empty filters',()=>{
  for(const n of records)assert(api.filters(graph,{q:n.id.toLowerCase()}).some(x=>x.id===n.id));
  assert.equal(api.filters(graph,{q:'not-a-record-§π<>---'}).length,0);
});
test('combined filter is intersection, not evidence admission',()=>{
  const f={claim:'C-009',layer:'OBSERVATION',status:'review_state:PROPOSED_SOURCE_OBSERVATION',time:'later'};
  const wanted=api.filters(graph,{claim:f.claim}).filter(n=>n.type===f.layer&&n.review_state==='PROPOSED_SOURCE_OBSERVATION'&&n.time&&n.time.historical_relation==='NOT_PINNED_TO_HISTORICAL_CUTOFF');
  assert.deepEqual(ids(api.filters(graph,f)),ids(wanted));
});
test('claim C-001 canonical relation directions intact',()=>{
  const a=api.adjacency(graph,'C-001');assert(a.incoming.some(e=>e.source==='O-001'&&e.relation==='context_only'));
  assert(a.outgoing.some(e=>e.target==='AS-C-001-01'&&e.relation==='requires'));
});
test('no supported mechanism proof edge in canonical graph',()=>{
  assert.equal(edges.filter(e=>['supports','contradicts','supersedes'].includes(e.relation)).length,0);
  assert(edges.every(e=>e.evidence_effect==='NONE_AUTOMATIC'));
});
test('D-001 high-degree design index retained without reinterpretation',()=>{
  const a=api.adjacency(graph,'D-001');assert.equal(a.incoming.length,115);assert.equal(a.outgoing.length,0);assert.equal(a.incoming.filter(e=>e.relation==='scope_member_of').length,98);assert.equal(a.incoming.filter(e=>e.relation==='context_only').length,17);
});
test('locator renders local fields; external URL never displayed by locator helper',()=>{
  const n=records.find(x=>x.id==='S-001');const shown=api.locatorText(n.locator);assert(shown.includes('evidence/source-index.json'));assert(!shown.includes('http'));
});
test('invalid graph rejected',()=>assert.throws(()=>api.filters({}),/Canonical graph required/));
const report={status:'PASS',checks:checks.length,details:checks,scope:'Node pure-query/adjacency checks against immutable canonical graph. No browser, rendering, deployment, or new evidence.'};console.log(JSON.stringify(report,null,2));
