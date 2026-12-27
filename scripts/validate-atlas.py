#!/usr/bin/env python3
"""Check public atlas integrity, IDs, deterministic rendering, alt text and Markdown links."""
from pathlib import Path
import json
import re
import hashlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT / p).read_text(encoding="utf-8"))
def require(test, message):
    if not test: raise ValueError(message)
def main():
    figures=read("docs/atlas/index.json")["figures"]
    require(len(figures)==13 and [f["number"] for f in figures]==list(range(1,14)), "figure inventory")
    claims={x["id"] for x in read("reconstruction/CLAIMS.json")["claims"]}
    obs={x["id"] for x in read("evidence/observations.json")["observations"]}
    unknowns=set(re.findall(r"^## (U-\d+)",(ROOT/"reconstruction/UNKNOWNS.md").read_text(),re.M))
    refs=claims|obs|unknowns|{"M-REPLAY"}
    atlas=(ROOT/"docs/ATLAS.md").read_text()
    svg_paths=[ROOT/"docs/atlas"/f["file"] for f in figures]
    for f,p in zip(figures,svg_paths):
        require(p.is_file(),f"missing {p}")
        require(set(f["references"])<=refs,f"unresolved IDs: {f['file']}")
        require(f["scope"] and f["alt"],f"missing scope/alt: {p}")
        require(f["file"] in atlas,f"figure not presented: {p}")
        svg=ET.parse(p).getroot()
        ns="{http://www.w3.org/2000/svg}"
        require(svg.tag==ns+"svg" and svg.find(ns+"title") is not None and svg.find(ns+"desc") is not None,f"missing accessible SVG metadata: {p}")
        require(svg.get("role")=="img" and int(svg.get("width"))==1200,f"bad SVG dimensions: {p}")
    require(set(svg_paths)==set((ROOT/"docs/atlas").glob("*.svg")),"orphan figures")
    before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in svg_paths+[ROOT/"docs/atlas/index.json"]}
    subprocess.run([sys.executable,str(ROOT/"scripts/generate-atlas.py")],check=True,capture_output=True)
    require(all(hashlib.sha256(p.read_bytes()).hexdigest()==h for p,h in before.items()),"atlas regeneration drift")
    broken=[]; checked=0
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts: continue
        for match in re.finditer(r"\]\(([^)\s]+)\)",p.read_text(encoding="utf-8")):
            dest=match.group(1)
            if dest.startswith(("#","https:","http:","mailto:")): continue
            checked+=1
            q=(p.parent/unquote(dest.split("#")[0])).resolve()
            if not q.is_relative_to(ROOT) or not q.exists(): broken.append(f"{p.relative_to(ROOT)}: {dest}")
    require(not broken,"unresolved links: "+str(broken[:20]))
    require(not (ROOT/"evidence/corpus").exists(),"private corpus present")
    print(json.dumps({"status":"PASS","figures":len(figures),"relative_links_checked":checked,"deterministic":True,"scope":"presentation and traceability only"}))
if __name__=="__main__":
    try: main()
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as exc:
        print(f"FAIL: {exc}",file=sys.stderr);sys.exit(1)
