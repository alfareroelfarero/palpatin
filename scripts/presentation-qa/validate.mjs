// Independent presentation QA. Dependencies are installed outside the sealed tree.
import fs from 'node:fs';
import path from 'node:path';
import { JSDOM } from 'jsdom';
import {mathjax} from 'mathjax-full/js/mathjax.js';
import {TeX} from 'mathjax-full/js/input/tex.js';
import {SVG} from 'mathjax-full/js/output/svg.js';
import {liteAdaptor} from 'mathjax-full/js/adaptors/liteAdaptor.js';
import {RegisterHTMLHandler} from 'mathjax-full/js/handlers/html.js';
import 'mathjax-full/js/input/tex/ams/AmsConfiguration.js';

const root=path.resolve(process.argv[2]||'.');
const dom=new JSDOM('<!doctype html><html><body></body></html>');
globalThis.window=dom.window;
globalThis.document=dom.window.document;
globalThis.DOMPurify=(await import('dompurify')).default(dom.window);
const mermaid=(await import('mermaid')).default;
mermaid.initialize({startOnLoad:false,securityLevel:'strict'});
const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);
const tex=new TeX({packages:['base','ams']});
const svg=new SVG({fontCache:'none'});
const doc=mathjax.document('',{InputJax:tex,OutputJax:svg});
const forbidden=/\\(?:require|autoload|input|include|def|gdef|edef|xdef|let|newcommand|renewcommand|providecommand|DeclareMathOperator|newenvironment|renewenvironment|href|url|class|style|cssId|htmlClass|htmlId|htmlStyle|htmlData|tag)\b/i;

function insist(ok,message){if(!ok)throw new Error(message);}
function renderMath(value,display,label){
  insist(!forbidden.test(value),'Nonportable dynamic/HTML macro: '+label);
  const out=adaptor.outerHTML(doc.convert(value,{display}));
  insist(!out.includes('data-mml-node="merror"')&&!out.includes('data-mjx-error'),'Math parse error: '+label);
  insist(out.includes('<svg'),'Missing local mathematical rendering: '+label);
}
async function renderDiagram(value,label){
  // GitHub owns renderer config; do not allow per-block initialization,
  // external click handlers or YAML frontmatter to bypass strict defaults.
  insist(!/%%\{|^\s*click\s|^---\s*$/m.test(value),'Nonportable diagram directive: '+label);
  const parsed=await mermaid.parse(value,{suppressErrors:true});
  insist(parsed!==false&&typeof parsed?.diagramType==='string','Invalid Mermaid syntax: '+label);
}
async function reject(fn,label){
  let failed=false;
  try { await fn(); } catch { failed=true; }
  insist(failed,'Negative fixture escaped: '+label);
}

let diagrams=0,displayMath=0,inlineMath=0;
for(const file of ['README.md','README.ru.md']){
  const raw=fs.readFileSync(path.join(root,file),'utf8');
  let dm=0,mm=0;
  // Match complete triple-backtick fences, remove all of them before scanning
  // inline formulas so shell snippets/code examples cannot be interpreted as math.
  const text=raw.replace(/^```([^\n]*)\n([\s\S]*?)^```\s*$/gm,(whole,lang,body)=>{
    if(lang==='mermaid')dm++;
    if(lang==='math')mm++;
    return '';
  });
  const diagramBlocks=[...raw.matchAll(/^```mermaid\n([\s\S]*?)^```\s*$/gm)];
  const mathBlocks=[...raw.matchAll(/^```math\n([\s\S]*?)^```\s*$/gm)];
  // Eleven architecture projections plus one EWTAR workflow per language.
  insist(dm===12&&diagramBlocks.length===dm,'Expected twelve Mermaid blocks in '+file);
  insist(mm===5&&mathBlocks.length===mm,'Expected five display formula blocks in '+file);
  for(const [i,m] of diagramBlocks.entries()){await renderDiagram(m[1],file+': diagram '+(i+1));diagrams++;}
  for(const [i,m] of mathBlocks.entries()){renderMath(m[1],true,file+': formula '+(i+1));displayMath++;}
  const noSpans=text.replace(/`[^`\n]*`/g,'');
  for(const m of noSpans.matchAll(/(?<!\\)\$([^$\n]+?)(?<!\\)\$/g)){
    renderMath(m[1],false,file+': inline '+(inlineMath+1));inlineMath++;
  }
}
insist(inlineMath>0,'Expected inline mathematical notation');
await reject(()=>renderDiagram('SYNTHETIC_INVALID_DIAGRAM_HEADER\n A-->B','fixture'),'invalid Mermaid header');
await reject(()=>renderDiagram('flowchart TD\n A["unclosed','fixture'),'invalid Mermaid syntax');
await reject(()=>renderDiagram('%%{init: {}}%%\nflowchart TD\n A-->B','fixture'),'local config override');
await reject(()=>renderMath('\\notarealmacro{x}',true,'fixture'),'unknown macro');
await reject(()=>renderMath('\\require{foo}',true,'fixture'),'dynamic package macro');
await reject(()=>renderMath('\\newcommand{\\foo}{x}',true,'fixture'),'dynamic definition');
await reject(()=>renderMath('\\frac{x',true,'fixture'),'malformed formula');
console.log(JSON.stringify({status:'PASS',mermaid_parsed:diagrams,math_display_rendered:displayMath,math_inline_rendered:inlineMath,negative_fixtures:7,scope:'local pinned Mermaid parser and MathJax base/ams SVG conversion only; not live GitHub rendering, CSS, accessibility or scientific validation'}));
