// Generate GitHub-native figures from the saved model replay. Node standard library only.
import {readFileSync,writeFileSync,mkdirSync} from "node:fs";
const root=new URL("../",import.meta.url);
const data=JSON.parse(readFileSync(new URL("research/unified-core-replay-016.json",root),"utf8"));
function generate(data){
 const e=data.results.find(x=>x.name==="epistemic").output;
 const fmt=n=>n.toLocaleString("en-US");
 const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 const palettes={dark:{bg:"#0d1117",surface:"#151b23",border:"#3d444d",grid:"#212830",text:"#f0f6fc",muted:"#9198a1",blue:"#58a6ff",blue2:"#388bfd",blue3:"#0d419d",blue4:"#051d4d",blue5:"#a5d6ff",gray:"#b7bdc8"},light:{bg:"#ffffff",surface:"#f6f8fa",border:"#d1d9e0",grid:"#e6eaef",text:"#1f2328",muted:"#59636e",blue:"#0969da",blue2:"#218bff",blue3:"#80ccff",blue4:"#ddf4ff",blue5:"#0550ae",gray:"#454c54"}};
 const files={};
 for(const [mode,c] of Object.entries(palettes)){
 const t=(x,y,s,size=16,color=c.text,weight=400,anchor="start",spacing=0)=>`<text x="${x}" y="${y}" fill="${color}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Arial, sans-serif" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" letter-spacing="${spacing}">${esc(s)}</text>`;
 const rect=(x,y,w,h,fill=c.surface,stroke=c.border,rx=8)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}"/>`;
 const ln=(x,y,x2,y2,stroke=c.border,w=1,dash="")=>`<line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}" stroke="${stroke}" stroke-width="${w}"${dash?` stroke-dasharray="${dash}"`:""}/>`;
 const circ=(x,y,r,fill,stroke="none",w=1)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${w}"/>`;
 const path=(d,stroke=c.blue,w=1.5,fill="none",more="")=>`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${more}/>`;
 const arrow=(x,y,x2,y2)=>ln(x,y,x2,y2,c.blue,1.8)+path(`M${x2-7} ${y2-4}L${x2} ${y2}L${x2-7} ${y2+4}`,c.blue,1.8);
 const wrap=(h,title,desc,body)=>`<svg xmlns="http://www.w3.org/2000/svg" width="880" height="${h}" viewBox="0 0 880 ${h}" role="img" aria-labelledby="title desc"><title id="title">${esc(title)}</title><desc id="desc">${esc(desc)}</desc>${rect(.5,.5,879,h-1,c.bg,c.border,12)}${body}</svg>\n`;
 const head=(no,title,sub)=>t(28,32,`PALPATINE  /  ${no}`,13,c.muted,600,"start",1.5)+t(28,69,title,29,c.text,600)+t(28,95,sub,15,c.muted)+ln(28,115,852,115);
 const save=(name,h,title,desc,body)=>files[`docs/assets/${name}-${mode}.svg`]=wrap(h,title,desc,body);
 // Original conceptual emblem: seven outer invariant nodes, seven inner nodes, central aperture.
 let hero="";
 for(let x=552;x<=836;x+=28)hero+=ln(x,26,x,274,c.grid,1);
 for(let y=26;y<=274;y+=28)hero+=ln(552,y,836,y,c.grid,1);
 const cx=694,cy=150;
 const points=Array.from({length:7},(_,i)=>{const a=-Math.PI/2+i*2*Math.PI/7;return [+(cx+109*Math.cos(a)).toFixed(2),+(cy+109*Math.sin(a)).toFixed(2)]});
 const inside=Array.from({length:7},(_,i)=>{const a=-Math.PI/2+(i+.5)*2*Math.PI/7;return [+(cx+57*Math.cos(a)).toFixed(2),+(cy+57*Math.sin(a)).toFixed(2)]});
 hero+=circ(cx,cy,122,"none",c.border)+circ(cx,cy,83,"none",c.grid)+circ(cx,cy,29,c.blue4,c.blue,1.6);
 hero+=path("M"+points.map(p=>p.join(" ")).join("L")+"Z",c.blue,1.7);
 hero+=path("M"+inside.map(p=>p.join(" ")).join("L")+"Z",c.gray,1.1);
 points.forEach((p,i)=>{const a=inside[i],b=inside[(i+6)%7];hero+=path(`M${p.join(" ")}L${a.join(" ")}L${cx} ${cy}L${b.join(" ")}Z`,c.blue3,1,"none");});
 points.forEach(p=>hero+=circ(p[0],p[1],5,c.bg,c.blue,2));inside.forEach(p=>hero+=circ(p[0],p[1],3.2,c.blue,c.bg,1));hero+=circ(cx,cy,6,c.blue)+t(cx,291,"7 invariant families · conceptual mark",12,c.muted,400,"middle");
 hero+=t(32,45,"SYSTEM ARCHITECTURE   /   2026",13,c.muted,600,"start",1.7)+t(28,111,"PALPATINE",58,c.text,700,"start",1.1)+ln(32,128,510,128,c.border)+t(32,162,"Know what is known.",25,c.text,600)+t(32,195,"Govern what changes.",25,c.blue,600)+t(32,236,"Evidence  ·  Time  ·  Authority  ·  Action",16,c.muted)+t(32,270,"ARCHITECTURE PREVIEW",12,c.blue,600,"start",1.3);
 save("palpatine-banner",310,"Palpatine architecture preview","Original geometric mark with seven invariant families. Conceptual artwork, not empirical data.",hero);
 // 02: 4-valued knowledge with concrete timeline.
 let k=head("02","Knowledge has four support states","Logical support is separate from probability, authority and truth.");
 const states=[["UNKNOWN","0","0","No eligible support"],["POSITIVE ONLY","1","0","Support"],["NEGATIVE ONLY","0","1","Refutation"],["BOTH","1","1","Contradiction"]];
 states.forEach(([label,p,n,sub],i)=>{const x=28+i*211;k+=rect(x,134,191,123)+t(x+14,157,label,13,c.muted,600)+t(x+14,200,`(${p}, ${n})`,34,i===3?c.blue:c.text,600)+t(x+14,231,sub,14,c.muted);});
 k+=t(28,296,"Example: availability of asset A",20,c.text,600);
 const changes=[["01","Support admitted","POSITIVE_ONLY"],["02","Refutation admitted","BOTH"],["03","Support withdrawn","NEGATIVE_ONLY"]];
 changes.forEach(([num,label,state],i)=>{const x=28+i*281;k+=rect(x,316,262,94,c.surface,c.border)+t(x+14,339,num,13,c.blue,600)+t(x+14,363,label,15,c.text,500)+t(x+14,389,state,15,c.blue,600);if(i<2)k+=arrow(x+265,363,x+278,363);});
 k+=t(28,440,"Illustrative sequence · an earlier historical cut excludes later committed corrections.",15,c.muted);
 save("knowledge-states",460,"Four support states and historical cuts","Positive and negative support are independent information bits; example sequence shows support, contradiction, then refutation only.",k);
 // 01: chart with one matched denominator and clearly marked axis.
 const pct=e.cyclicFalseSupport/e.retractions*100, scale=20, x0=294, width=510, yy=[254,324];
 let q=head("01","Grounded retraction","Finite unary positive rules · 4,096 non-self directed graphs · four signed literals");
 q+=t(28,148,"Oracle comparisons",15,c.muted)+t(28,191,fmt(e.baseCases+e.retractions),40,c.text,600)+t(325,148,"Grounded mismatches",15,c.muted)+t(325,191,fmt(e.oracleMismatches),40,c.blue,600)+t(640,148,"Retraction trials",15,c.muted)+t(640,191,fmt(e.retractions),34,c.text,600);
 for(let i=0;i<=4;i++){const x=x0+i*width/4;q+=ln(x,224,x,352,c.grid)+t(x,218,`${i*5}%`,13,c.muted,400,"middle");}
 q+=t(28,249,"Grounded recomputation",17,c.text,600)+t(28,270,"Least fixed point",14,c.muted)+circ(x0,yy[0],5,c.bg,c.blue,2)+t(x0+13,yy[0]+5,"0 / "+fmt(e.retractions),15,c.blue,600);
 q+=t(28,319,"Warm-start variant",17,c.text,600)+t(28,340,"Deliberately weakened",14,c.muted)+rect(x0,yy[1]-10,width*pct/scale,20,c.blue,c.blue,3)+t(x0+width*pct/scale+10,yy[1]+5,pct.toFixed(2)+"%",16,c.text,600);
 q+=ln(28,372,852,372)+t(28,401,`${fmt(e.cyclicFalseSupport)} warm-start failures / ${fmt(e.retractions)} retraction trials`,17,c.text,600)+t(28,424,"Axis: fraction of retraction trials retaining unsupported cyclic conclusions (0–20%).",14,c.muted)+t(28,446,"Same finite rule profile and denominator. Not a production benchmark.",14,c.muted);
 save("grounded-retraction",466,"Grounded retraction model","Grounded recomputation had zero mismatches; the deliberately weakened warm-start variant retained unsupported cyclic conclusions in "+fmt(e.cyclicFalseSupport)+" of "+fmt(e.retractions)+" trials ("+pct.toFixed(2)+"%). Axis spans zero to twenty percent.",q);
 // 03: protocol and seven laws with simple visual hierarchy, no implied production functionality.
 let m=head("03","A governed transition architecture","One semantic protocol · independent ownership, policy and resource boundaries");
 const stages=[["01","Observe","Fenced knowledge"],["02","Propose","Immutable intent"],["03","Commit / dispatch","Fresh guards"],["04","Reconcile","Receipt or unknown"]];
 stages.forEach(([n,a,b],i)=>{const x=28+i*211;m+=rect(x,136,191,112)+t(x+14,158,n,13,c.blue,600)+t(x+14,190,a,18,c.text,600)+t(x+14,218,b,14,c.muted);if(i<3)m+=arrow(x+194,192,x+208,192);});
 m+=t(28,285,"Seven invariant families",19,c.text,600);
 ["Identity","Time","Knowledge","Authority","Resources","Transitions","Evolution"].forEach((a,i)=>{const x=28+i*118;m+=rect(x,304,114,67,c.blue4,c.border,6)+t(x+57,325,"L"+(i+1),12,c.blue,600,"middle")+t(x+57,350,a,13,c.text,600,"middle");});
 m+=rect(28,392,824,81,c.surface,c.border,8)+t(44,415,"PHYSICAL PROFILE",12,c.muted,600,"start",1)+t(44,441,"Modular core  ·  transactional state  ·  isolated workers  ·  independent audit",17,c.text,600)+t(44,460,"Logical owners remain distinct. Scale-out requires evidence.",13,c.muted);
 m+=t(28,499,"Target architecture · V0 is limited to the deterministic evidence-to-query path.",14,c.muted);
 save("architecture-overview",520,"Governed transition architecture","Observe, propose, commit or dispatch and reconcile; seven invariant families constrain transitions. Compact profile is proposed, not implemented.",m);
 }
 return files;
}
const assets=generate(data);
mkdirSync(new URL("docs/assets/",root),{recursive:true});
for(const [p,s] of Object.entries(assets))writeFileSync(new URL(p,root),s);
console.log("Generated "+Object.keys(assets).length+" figures.");
