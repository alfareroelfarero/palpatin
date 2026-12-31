#!/usr/bin/env python3
"""Read-only checks for both themes, evidence links and deterministic generation."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from urllib.parse import unquote
from functools import lru_cache

ROOT=Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def check(condition, message):
    if not condition:
        raise ValueError(message)

@lru_cache(None)
def anchors(p):
    content=p.read_text(encoding="utf-8")
    titles=re.findall(r"^#{1,6}\s+(.+)$",content,re.M)
    explicit=set(re.findall(r'^<a id="([^"<>]+)"></a>\s*$',content,re.M))
    return {re.sub(r"[^\w -]","",t.lower()).replace(" ","-") for t in titles}|explicit

def main():
    records=read("docs/atlas/index.json")["figures"]
    claims=read("reconstruction/CLAIMS.json")["claims"]
    obs=read("evidence/observations.json")["observations"]
    ids={x["id"] for x in claims+obs}
    evidence=ROOT/"docs/EVIDENCE_MAP.md"
    check({x.lower() for x in ids}<=anchors(evidence),"Missing evidence anchors")
    refs=ids|set(re.findall(r"^## (U-\d+)",(ROOT/"reconstruction/UNKNOWNS.md").read_text(),re.M))|{"M-REPLAY"}
    check([f["number"] for f in records]==list(range(1,14)),"Atlas inventory")
    atlas=(ROOT/"docs/ATLAS.md").read_text()
    expected=set()
    for f in records:
        check(set(f["references"])<=refs and f["alt"] and f["scope"],f["file"])
        for src in [f["file"],f["dark_file"]]:
            check("atlas/"+src in atlas,src)
            expected.add("docs/atlas/"+src)
    for name in ("map","retraction"):
        for lang in ("","-ru"):
            for theme in ("","-dark"):
                path=f"docs/plates/{name}{lang}{theme}.svg"
                check(path in (ROOT/("README.ru.md" if lang else "README.md")).read_text(),path)
                expected.add(path)
    check(len(expected)==34,"Missing legacy diagram variant")
    banners={f"docs/plates/palpatine-banner-{theme}.webp" for theme in ("light","dark")}
    for path in banners:
        for rootfile in ("README.md","README.ru.md"):
            check(path in (ROOT/rootfile).read_text(),path+" -> "+rootfile)
        check((ROOT/path).is_file() and (ROOT/path).read_bytes()[:4]==b"RIFF",path)
    check({str(p.relative_to(ROOT)) for p in (ROOT/"docs/plates").glob("*.webp")}==banners,"Unexpected banner asset")
    actual={str(p.relative_to(ROOT)) for d in ["docs/atlas","docs/plates"] for p in (ROOT/d).glob("*.svg")}
    check(actual==expected,actual^expected)
    for file in expected:
        doc=ET.parse(ROOT/file).getroot()
        ns="{http://www.w3.org/2000/svg}"
        check(doc.tag==ns+"svg" and doc.get("role")=="img" and doc.get("width")=="1200",file)
        check(doc.findtext(ns+"title") and doc.findtext(ns+"desc"),file)
        check(not any(e.tag in {ns+"script",ns+"image",ns+"foreignObject"} for e in doc.iter()),file)
    with tempfile.TemporaryDirectory() as tmp:
        target=Path(tmp)
        for file in ["scripts/plates.mjs","docs/atlas/index.json","reconstruction/CLAIMS.json","evidence/observations.json","evidence/source-index.json","evidence/model-replay-local.json"]:
            (target/file).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(ROOT/file,target/file)
        subprocess.run(["node",str(target/"scripts/plates.mjs")],check=True)
        for file in expected|{"docs/EVIDENCE_MAP.md"}:
            check((ROOT/file).read_bytes()==(target/file).read_bytes(),f"Regeneration drift in {file}")
    checked=fragments=0
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts: continue
        body=p.read_text(encoding="utf-8")
        links=re.findall(r"\]\(([^)\s]+)\)",body)+re.findall(r'(?:href|src|srcset)="([^"]+)"',body)
        for href in links:
            if href.startswith(("http:","https:","mailto:")): continue
            file,_,anchor=unquote(href).partition("#")
            q=(p.parent/file).resolve() if file else p
            check(q.is_relative_to(ROOT) and q.exists(),f"{p.name} -> {href}")
            checked+=1
            if anchor and q.suffix==".md" and p.relative_to(ROOT).as_posix() in ("README.md","README.ru.md","docs/ATLAS.md","docs/EVIDENCE_MAP.md"):
                check(anchor in anchors(q),f"Unknown section {href} in {p}")
                fragments+=1
    check(not (ROOT/"evidence/corpus").exists(),"Private corpus present")
    print(json.dumps(dict(status="PASS",figures=len(records),theme_and_language_assets=len(expected)+len(banners),editorial_raster_assets=len(banners),local_paths=checked,entry_point_fragments=fragments,deterministic=True)))
if __name__=="__main__":
    main()
