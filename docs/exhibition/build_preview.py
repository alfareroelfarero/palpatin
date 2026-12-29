#!/usr/bin/env python3
"""Build a deterministic, self-contained offline exhibit from unchanged public registry records."""
import argparse,base64,hashlib,html,json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PATHS={
 "fixture":"docs/reader-paths/scenario_fixtures.json","trace":"docs/reader-paths/scenario_trace.json",
 "graph":"reconstruction/provenance/evidence_graph.json","sources":"evidence/source-index.json",
 "observations":"evidence/observations.json","claims":"reconstruction/CLAIMS.json",
 "system":"reconstruction/system/system_map.json","interfaces":"reconstruction/system/interface_matrix.json",
 "timeline":"reconstruction/provenance/historical_timeline.json","workbook":"reconstruction/falsification/unknowns_workbook.json"
}
URL_KEYS={"url","external_url","source_url","final_url"}
URL=re.compile(r"https?://[^\s<>'\"]+")
def sha(b):return hashlib.sha256(b).hexdigest()
def esc(x):return html.escape(str(x),quote=True)
def projection(obj):
 if isinstance(obj,dict):return {k:projection(v) for k,v in obj.items() if k not in URL_KEYS}
 if isinstance(obj,list):return [projection(v) for v in obj]
 if isinstance(obj,str):return URL.sub("[public URL omitted; see canonical record]",obj)
 return obj
def data(root=ROOT):
 original={k:json.loads((root/p).read_text()) for k,p in PATHS.items()}
 result=projection(original)
 result["projection_meta"]={"scope":"offline display projection; public URLs omitted; original identifiers, evidence and claim status retained; no vendor deployment inferred","source_sha256":{p:sha((root/p).read_bytes()) for p in PATHS.values()},"historical_cutoff":"2026-08-23","source_review":"2026-12-27","editorial_check":"2026-12-29"}
 return result
def fallback(d,root):
 f=d["fixture"]; steps=d["trace"]["steps"]; g=d["graph"]
 # A single scoped static view. The complete directed registry is available below in semantic text.
 parts=['<div class="section-heading"><span class="eyebrow">STATIC / NO JS</span><h2>Текстовая экспозиция <span lang="en">/ Text exhibition</span></h2></div>',
 '<p><strong>ILLUSTRATIVE SYNTHETIC ONLY.</strong> Вымышленный цех, 720 листов на старте, 10 листов/час, перенос заказа 960 листов с h48 на h96. Альтернатива условно распределяет тот же заказ 480 + 480; доступность, цена и реальные действия не установлены. <span lang="en">Fictional workshop; no live service, supplier, purchase, or model call. All operational figures are synthetic, not evidence about Palantir.</span></p>',
 '<p>Срез гипотез / Historical hypothesis cutoff: <time datetime="2026-08-23">2026-08-23</time>. Чтение публичных документов / Documentary review: <time datetime="2026-12-27">2026-12-27</time>. Никаких дат внутреннего развёртывания / No deployment dates established.</p>',
 '<h3>Контрольные точки / <span lang="en">Checkpoints</span></h3><div class="table-wrap"><table><caption>Расчёт после поставки / After receipts; sheets</caption><thead><tr><th scope="col">Hour</th><th scope="col">WAIT stock</th><th scope="col">SPLIT stock</th><th scope="col">WAIT unmet</th><th scope="col">SPLIT unmet</th></tr></thead><tbody>']
 for a,b in zip(f["checkpoint_results"]["WAIT"],f["checkpoint_results"]["SIMULATED_SPLIT"]):
  parts.append("<tr><th scope=\"row\">"+esc(a["hour"])+"</th>"+''.join("<td>"+esc(x)+"</td>" for x in [a["stock_after_receipt"],b["stock_after_receipt"],a["unmet_demand_cumulative"],b["unmet_demand_cumulative"]])+"</tr>")
 parts+=['</tbody></table></div><p>Запоздалое получение не исполняет прошлую потребность. <span lang="en">Late receipt does not retroactively meet earlier demand.</span></p>',
 '<h3>18 шагов / <span lang="en">18 steps</span></h3><ol class="static-trace">']
 for s in steps:
  joins=', '.join(f'{x["observation_id"]}/{x["source_id"]} ({x["relation"]})' for x in s['documented_context'])
  claims=', '.join(f'{x["claim_id"]} ({x["status"]}; {x["relation"]})' for x in s["hypothesis_context"])
  parts.append(f'<li><article><h4>{esc(s["id"])} — {esc(s["title_ru"])} <span lang="en">/ {esc(s["label"])}</span></h4><p>{esc(s["example_ru"])}</p><p lang="en">{esc(s["title"])} {esc(s["example"])}</p><p><strong>CONTEXT_ONLY:</strong> {esc(joins or "—")} · {esc(claims or "—")}</p><p><strong>OWN_DESIGN:</strong> {esc("; ".join(s["own_design_context"]) or "—")}</p><p lang="en"><strong>Stop / unknown:</strong> {esc(s["failure_or_stop"])} {esc(s["scenario_unknown"])}</p></article></li>')
 parts+=['</ol><h3>Общая карта / <span lang="en">General knowledge map</span></h3><p>Диаграмма G01 из научного атласа; отношения знаний, не физическая топология. <span lang="en">The full text of every directed relation follows in the expandable registry.</span></p>']
 svg=root/"docs/visual-atlas/atlas_light_dark/G01.svg";dark=root/"docs/visual-atlas/atlas_light_dark/G01-dark.svg"
 embed=lambda p: "data:image/svg+xml;base64,"+base64.b64encode(p.read_bytes()).decode()
 parts.append('<details><summary>G01 — полная схема / full static figure</summary><picture><source media="(prefers-color-scheme: dark)" srcset="'+embed(dark)+'"><img loading="lazy" decoding="async" width="1200" height="4327" style="max-width:100%;height:auto" alt="G01: public descriptions, hypotheses and own design; not deployment topology. Text registry follows." src="'+embed(svg)+'"></picture></details>')
 parts.append('<details><summary>519 записей / records — все уровни, включая неизвестное</summary><ol class="static-nodes">')
 for n in g["nodes"]:
  st=n.get("review_state") or n.get("verification_status") or n.get("access_status") or "—"
  label=n.get("statement") or n.get("summary") or n.get("name") or n.get("scope") or ""
  loc=n.get("locator") or {}
  parts.append(f'<li><strong>{esc(n["id"])} · {esc(n["type"])} · {esc(st)}</strong><p lang="en">{esc(label)}</p><p>{esc(loc.get("path",""))} {esc(loc.get("json_pointer",""))}</p></li>')
 parts.append('</ol></details><details><summary>526 направленных связей / directed relations</summary><ol class="static-edges">')
 for e in g["edges"]:parts.append(f'<li>{esc(e["id"])}: {esc(e["source"])} → {esc(e["target"])} · {esc(e["relation"])} (NONE_AUTOMATIC)</li>')
 parts.append('</ol></details><details><summary>17 вех / historical documentary records</summary><ol>')
 for e in d["timeline"]["events"]:parts.append(f'<li><strong>{esc(e["id"])} · {esc(e["product"])} · {esc(e["event_date"])}</strong> · published {esc(e.get("publication_date") or "UNKNOWN")} · {esc(e.get("source_id",""))}<p lang="en">{esc(e["summary"])} {esc(e["limitations"])}</p></li>')
 parts.append('</ol></details><details><summary>37 карточек альтернатив / hypothesis and unknown cards</summary><ol>')
 for c in d["workbook"]["claim_cases"]+d["workbook"]["unknown_cases"]:
  parts.append(f'<li><strong>{esc(c["id"])} · {esc(c.get("canonical_status","UNKNOWN"))}</strong><p lang="en">{esc(c.get("original_statement") or c.get("question") or c.get("scope",""))}</p><ul>')
  for a in c.get("alternatives",[]):parts.append(f'<li lang="en">{esc(a.get("id",""))} · {esc(a.get("statement",""))} · {esc(a.get("status",""))}; {esc(a.get("disconfirmation",""))}</li>')
  parts.append('</ul></li>')
 parts.append('</ol></details><p>FACT / INDIRECT_TRACE / RECONSTRUCTION / HYPOTHESIS / UNKNOWN — не единая шкала. OWN_DESIGN и MODEL_RESULT отдельно. Ни одна запись не повышает статус автоматически. <span lang="en">Source status, review status and claim status remain separate.</span></p>')
 return "\n".join(parts)
def build(root=ROOT,src=HERE/"src"):
 d=data(root)
 packed=json.dumps(d,separators=(",",":"),ensure_ascii=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026").replace("\u2028","\\u2028").replace("\u2029","\\u2029")
 values={"__INLINE_DATA__":"window.PALP_DATA="+packed+";","__INLINE_SIM__":(src/"simulator.js").read_text(),"__INLINE_GRAPH__":(src/"graph.js").read_text(),"__INLINE_APP__":(src/"app.js").read_text(),"__INLINE_CSS__":(src/"exhibit.css").read_text()+"\n"+(src/"graph.css").read_text(),"__STATIC_FALLBACK__":fallback(d,root)}
 template=(src/"index.template.html").read_text()
 for key,value in values.items():
  if template.count(key)!=1:raise ValueError("invalid placeholder "+key)
  if key.startswith("__INLINE_") and key!="__INLINE_CSS__" and re.search(r"</script",value,re.I):raise ValueError("script terminator")
  template=template.replace(key,value)
 scripts=re.findall(r"<script>(.*?)</script>",template,re.S)
 if len(scripts)!=4:raise ValueError("unexpected scripts")
 hashes=" ".join("'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in scripts)
 template=template.replace("script-src 'unsafe-inline'","script-src "+hashes)
 if re.search(r"script-src[^;]*unsafe-inline",template):raise ValueError("CSP script policy")
 return template.encode()
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--check",action="store_true");a.add_argument("--output",type=Path);args=a.parse_args()
 result=build()
 target=args.output or HERE/"index.html"
 if args.check:
  if target.read_bytes()!=result:raise ValueError("preview drift")
 else:target.write_bytes(result)
 print(json.dumps({"status":"PASS","sha256":sha(result),"bytes":len(result),"nodes":519,"edges":526,"steps":18,"scope":"deterministic local display projection"}))
if __name__=="__main__":main()
