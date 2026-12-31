/** Deterministic, dependency-free DOM contract check (not a browser/CSP executor).
 * This exercises the actual atlas renderer in an isolated VM; a real browser
 * check of local file CSP and layout is separate. All fixture text is synthetic.
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
const root=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const base=path.join(root,'docs/atlas-v2');
const ids=['lang','mode','diagram','stops','stop','menu','result','filters','relations','edge'];
class Element {
 constructor(tag){this.tagName=tag;this.children=[];this.attributes={};this.dataset={};this.valueText='';this.offsetTop=0;this.classList={toggle(){}}}
 set innerHTML(_){throw Error('renderer must not use HTML sinks')}
 set textContent(s){this.valueText=String(s);this.children=[]}
 get textContent(){return this.valueText+this.children.map(x=>x.textContent).join('')}
 setAttribute(k,v){this.attributes[k]=String(v)}
 append(...nodes){this.children.push(...nodes)}
 replaceChildren(...nodes){this.children=[...nodes];this.valueText=''}
 get firstChild(){return this.children[0]}
 querySelector(q){
  assert.equal(q,'[aria-pressed=true]');
  return this.children.find(x=>x.attributes['aria-pressed']==='true')
 }
}
const nodes=Object.fromEntries(ids.map(id=>[id,new Element('div')]));
const document={getElementById(id){assert.ok(nodes[id],id);return nodes[id]},createElement(tag){return new Element(tag)},
 documentElement:new Element('html'),querySelectorAll(){return []}};
const c=vm.createContext({document,location:{search:'?lang=en'},navigator:{language:'en'},matchMedia:()=>({matches:false}),URLSearchParams});
const run=code=>vm.runInContext(code,c);
run(fs.readFileSync(path.join(base,'atlas.js'),'utf8'));
run(fs.readFileSync(path.join(base,'explore.js'),'utf8'));
const html=fs.readFileSync(path.join(base,'index.html'),'utf8');
assert.ok(html.includes('Content-Security-Policy'));
for(const k of ['default-src','connect-src','object-src','frame-src','worker-src','base-uri','form-action']) assert.ok(html.includes(k+" 'none'"),k);
for(const k of ['script-src','style-src','img-src']) assert.ok(html.includes(k+" 'self'"),k);
assert.ok(!html.includes("'unsafe-inline'"));
assert.ok(!html.includes('/blob/main/'));
assert.ok(html.includes('href="../../ARCHITECTURE.md"'));
assert.ok(html.includes('href="../../README.md"'));
assert.ok(!fs.readFileSync(path.join(base,'explore.js'),'utf8').includes('.innerHTML'));
let links=0, panels=0;
function auditLinks(n){
 if(n.tagName==='a'){
  const href=n.attributes.href;
  assert.ok(href.startsWith('../../'),href);
  const target=path.resolve(base,href.split('#')[0]);
  assert.ok(target.startsWith(root+path.sep),target);
  assert.ok(fs.existsSync(target),target);
  links++;
 }
 for(const x of n.children) auditLinks(x);
}
for(const lang of [0,1]){
 run('lang='+lang+';draw()');
 assert.equal(document.documentElement.lang,lang?'ru':'en');
 for(let i=0;i<run('ATLAS.stops.length');i++){run('showStep('+i+')');auditLinks(nodes.stop);panels++}
 for(let i=0;i<run('ATLAS.models.length');i++){run('showModel('+i+')');auditLinks(nodes.result);panels++}
 for(let i=0;i<run('ATLAS.links.length');i++){run('showEdge('+i+')');auditLinks(nodes.edge);panels++}
 for(const f of run('Object.keys(labels)')){
  run('chooseFilter('+JSON.stringify(f)+')');
  assert.equal(nodes.relations.children.length,run('ATLAS.links.filter(r=>'+JSON.stringify(f)+'==="all"||r.status==='+JSON.stringify(f)+').length'));
 }
 run('dark=true;theme()');assert.ok(nodes.diagram.src.endsWith('-dark.svg'));
 run('dark=false;theme()');assert.ok(!nodes.diagram.src.endsWith('-dark.svg'));
}
for(const invalid of ['../unrelated.md','docs/../other.md','docs//example.md','https://example.invalid/doc.md','docs/example.md?lang=en','docs/example.md#space here','docs/example.svg','docs/./example.md']){
 assert.equal(run('localArtifact('+JSON.stringify(invalid)+')'),null,invalid);
}
assert.equal(run("localArtifact('docs/EVIDENCE_MAP.md#o-001')"),'../../docs/EVIDENCE_MAP.md#o-001');
run("lang=0;ATLAS.links[0].payload='<b>literal example</b>';showEdge(0)");
assert.ok(nodes.edge.textContent.includes('<b>literal example</b>'));
assert.equal(nodes.edge.children.find(n=>n.textContent==='<b>literal example</b>').tagName,'p');
run("ATLAS.stops[0][6]='https://example.invalid/reference.md'");run('showStep(0)');
assert.ok(nodes.stop.children.every(n=>n.tagName!=='a'));
console.log(JSON.stringify({status:'PASS',language_variants:2,panels,local_links:links,scope:'executed renderer DOM harness; real browser and CSP enforcement tested separately'}));
