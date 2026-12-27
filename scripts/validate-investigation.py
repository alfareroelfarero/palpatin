#!/usr/bin/env python3
"""Verify public research records and model integrity; not external-source truth."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((root / path).read_text(encoding="utf-8"))
def require(condition, message):
    if not condition:
        raise ValueError(message)
def verify(path, expected):
    candidate = (root / path).resolve()
    require(candidate.is_relative_to(root), f"path escapes repository: {path}")
    require(candidate.is_file(), f"missing {path}")
    require(hashlib.sha256(candidate.read_bytes()).hexdigest() == expected, f"digest mismatch: {path}")
    return candidate
def main():
    m = read("evidence/manifest.json")
    require(m["publication_scope"] == "PUBLIC_RESEARCH_ONLY" and not m["private_corpus_included"], "private scope")
    require(not (root / "evidence" / "corpus").exists(), "private corpus present")
    sources = {}
    urls = set()
    for s in read("evidence/source-index.json")["sources"]:
        require(s["id"] not in sources and s["url"] not in urls, "duplicate source")
        u = urlsplit(s["url"])
        require(u.scheme == "https" and u.hostname and not u.username and not u.password, "invalid source URL")
        require(s["verification"] in {"NOT_REVERIFIED", "RETRIEVED_2026-12-27"}, "source status")
        sources[s["id"]] = s
        urls.add(s["url"])
    require(len(sources) == m["public_source_count"], "source count")
    obs = {}
    for o in read("evidence/observations.json")["observations"]:
        require(o["id"] not in obs and o["source_id"] in sources, "observation identity")
        require(sources[o["source_id"]]["verification"] == "RETRIEVED_2026-12-27", "unretrieved observation")
        require(o["status"] == "PUBLISHED_CONTRACT_OBSERVED" and o["section"] and o["limit"], "scope")
        obs[o["id"]] = o
    require(len(obs) == m["observations_count"], "observation count")
    ids = set()
    for c in read("reconstruction/CLAIMS.json")["claims"]:
        require(c["id"] not in ids, "duplicate claim")
        ids.add(c["id"])
        require(c["status"] in {"HYPOTHESIS", "UNKNOWN", "INFERRED", "CONTESTED", "REFUTED"}, "unsupported claim promotion")
        require(c["source_verification"] in {"PUBLIC_POINTERS_ONLY","NO_PUBLIC_POINTER"}, "claim source scope")
        require(all(s in sources for s in c["public_source_ids"]), "source link")
        require(all(o in obs for o in c["related_observation_ids"]), "observation link")
        require(len(c["alternatives"]) >= 2 and c["prediction"] and c["falsification"] and c["next_evidence"], "hypothesis fields")
    require(len(ids) == 24, "claim count")
    unknown = (root / "reconstruction/UNKNOWNS.md").read_text()
    require(re.findall(r"^## (U-\d+)", unknown, re.M) == [f"U-{n:02}" for n in range(1,13)], "unknown register IDs")
    for item in m["models"]:
        verify(item["path"], item["sha256"])
    require(len(m["models"]) == 18, "expected 17 models and runner")
    replay = json.loads(verify(m["replay"]["path"], m["replay"]["sha256"]).read_text())
    require(replay["total"] == replay["passed"] == 17 and len(replay["results"]) == 17 and all(r["pass"] for r in replay["results"]), "replay failure")
    print(json.dumps({"status":"PASS","sources":len(sources),"observations":len(obs),"claims":len(ids),"unknowns":12,"model_files":len(m["models"]),"replay_passed":17,"scope":"public integrity and traceability; external truth not certified"},ensure_ascii=False))
if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"FAIL: {exc}",file=sys.stderr)
        sys.exit(1)
