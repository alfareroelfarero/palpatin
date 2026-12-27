#!/usr/bin/env python3
"""Verify public research records and model integrity; not external-source truth."""
import hashlib
import json
from pathlib import Path
import re
import sys
from collections import Counter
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
    for item in m["evidence_records"]:
        verify(item["path"], item["sha256"])
    sources = {}
    urls = set()
    for s in read("evidence/source-index.json")["sources"]:
        require(s["id"] not in sources and s["url"] not in urls, "duplicate source")
        u = urlsplit(s["url"])
        require(u.scheme == "https" and u.hostname and not u.username and not u.password, "invalid source URL")
        require(s["verification"] in {"NOT_REVERIFIED", "RETRIEVED_2026-12-27"}, "source status")
        require(s["status"] in {"READ_RELEVANT","READ_NOT_RELEVANT","REDIRECT_VERIFIED","UNAVAILABLE","ACCESS_RESTRICTED","SUPERSEDED","DUPLICATE"}, "invalid access status")
        require(all(s.get(k) for k in ("access_depth","locator","retrieved_at","limitations")), "missing trace metadata")
        require(s.get("independence_root_id") and s.get("artifact_root_id"), "missing provenance root")
        require(s.get("root_id")==s["independence_root_id"], "source root alias mismatch")
        if s["status"]=="ACCESS_RESTRICTED":
            require(s.get("summary") is None and s.get("body_sha256") is None,"restricted source content admitted")
        if s["access_depth"] in {"INDEXED_EXCERPT","RESTRICTED"}:
            require(s["verification"] == "NOT_REVERIFIED", "excerpt/limited source incorrectly promoted")
        sources[s["id"]] = s
        urls.add(s["url"])
    require(len(sources) == m["public_source_count"], "source count")
    original = [dict(id=sources[f"S-{i:03d}"]["id"], url=sources[f"S-{i:03d}"]["url"]) for i in range(1,127)]
    canonical = json.dumps(original, ensure_ascii=False, separators=(",",":")).encode()
    require(hashlib.sha256(canonical).hexdigest()==m["baseline_source_id_url_sha256"], "baseline source ID/URL drift")
    require(set(sources)=={f"S-{i:03d}" for i in range(1,m["public_source_count"]+1)}, "source ID continuity")
    obs = {}
    for o in read("evidence/observations.json")["observations"]:
        require(o["id"] not in obs and o["source_id"] in sources, "observation identity")
        require(sources[o["source_id"]]["verification"] == "RETRIEVED_2026-12-27", "unretrieved observation")
        require(o["status"] in {"PUBLISHED_CONTRACT_OBSERVED","PROPOSED_SOURCE_OBSERVATION"} and o["section"] and o["limit"], "scope")
        require(sources[o["source_id"]]["status"] == "READ_RELEVANT" and sources[o["source_id"]]["access_depth"] not in {"INDEXED_EXCERPT","RESTRICTED"}, "invalid observation source admission")
        if o["status"] == "PROPOSED_SOURCE_OBSERVATION":
            require(o.get("epistemic_kind") in {"FACT","INDIRECT_TRACE"} and o.get("scope") and o.get("historical_relation") and o.get("retrieved_date"), "candidate observation scope")
            require(o.get("claim_status_effect") == "NONE_AUTOMATIC", "candidate claim promotion")
            source=sources[o["source_id"]]
            for k,sk in (("root_id","independence_root_id"),("artifact_root_id","artifact_root_id"),("historical_relation","historical_relation"),("body_sha256","body_sha256"),("access_depth","access_depth"),("date_publication","date_publication"),("valid_from","valid_from"),("valid_to","valid_to"),("url","url")):
                require(o.get(k)==source.get(sk),"observation source metadata mismatch: "+k)

        obs[o["id"]] = o
    require(len(obs) == m["observations_count"], "observation count")
    observed_counts = Counter(o["status"] for o in obs.values())
    require(observed_counts["PUBLISHED_CONTRACT_OBSERVED"] == m["reviewed_observations_count"] and observed_counts["PROPOSED_SOURCE_OBSERVATION"] == m["proposed_observations_count"], "observation types/count")
    require(set(obs)=={f"O-{i:03d}" for i in range(1,m["observations_count"]+1)}, "observation ID continuity")
    ids = set()
    for c in read("reconstruction/CLAIMS.json")["claims"]:
        require(c["id"] not in ids, "duplicate claim")
        ids.add(c["id"])
        require(c["status"] in {"HYPOTHESIS", "UNKNOWN", "INFERRED", "CONTESTED", "REFUTED"}, "unsupported claim promotion")
        require(c["source_verification"] in {"PUBLIC_POINTERS_ONLY","NO_PUBLIC_POINTER"}, "claim source scope")
        require(all(s in sources for s in c["public_source_ids"]), "source link")
        require(all(o in obs for o in c["related_observation_ids"]), "observation link")
        context = c.get("contextual_source_ids",[])
        require(all(s in sources for s in context), "context source link")
        require(all(obs[o]["source_id"] in set(c["public_source_ids"])|set(context) for o in c["related_observation_ids"]), "observation source relationship missing")
        require(c.get("claim_status_effect") == "NONE_AUTOMATIC", "claim status effect")
        linked=set(c["public_source_ids"])|set(context)
        direct=set(c.get("direct_source_ids",[]))
        require(direct<=linked and direct.isdisjoint(context), "direct/context relationship")
        require(all(o in obs and obs[o]["status"]=="PROPOSED_SOURCE_OBSERVATION" and obs[o]["source_id"] in linked for o in c.get("proposed_observation_ids",[])), "proposed observation link")
        relations = c.get("source_relationships",[])
        require(len({r.get("source_id") for r in relations})==len(relations) and {r.get("source_id") for r in relations}==linked, "typed source coverage")
        require({r["source_id"] for r in relations if r["relation"]=="CONTEXT_ONLY"}==set(context), "typed context relationship mismatch")
        require({r["source_id"] for r in relations if r["relation"].startswith("DIRECT_")}==direct, "typed direct relationship mismatch")
        for relation in relations:
            require(relation.get("source_id") in sources and relation.get("relation") and relation.get("limit"), "invalid typed source relation")
            require(all(o in obs and obs[o]["source_id"]==relation["source_id"] for o in relation.get("observation_ids",[])), "typed observation link")
        require(len(c["alternatives"]) >= 2 and c["prediction"] and c["falsification"] and c["next_evidence"], "hypothesis fields")
    require(len(ids) == 24, "claim count")
    require(Counter(c["status"] for c in read("reconstruction/CLAIMS.json")["claims"]) == {"HYPOTHESIS":22,"UNKNOWN":2}, "baseline claim statuses changed")
    register = read("research/unified-core-obligations-009.json")
    require(register["source_provenance"]["baseline_role"] == "PUBLIC_PROJECTION_SOURCE_COMMIT", "obligation provenance role")
    require(register["baseline"] == m["source_projection_baseline"] and register["consolidation016"]["revision"] is None, "obligation revision provenance")
    anchors = Counter()
    require(len(register["obligations"]) == 98, "obligation inventory")
    for item in register["obligations"]:
        a = item["source"]
        f = (root / a["path"]).resolve()
        require(f.is_relative_to(root) and f.is_file(), "obligation path")
        raw = f.read_bytes()
        digest = hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
        require(digest == a["blob"], "obligation blob mismatch: "+item["id"])
        lines=raw.decode("utf-8").splitlines()
        require(0<a["line"]<=len(lines) and lines[a["line"]-1] == a["text"], "obligation line/text: "+item["id"])
        require(a["anchor_kind"] in {"PUBLIC_EXACT_TEXT","PUBLIC_EQUIVALENT_BRAND_RENAME"}, "obligation anchor kind")
        if a["anchor_kind"]=="PUBLIC_EQUIVALENT_BRAND_RENAME":
            require(a.get("anchor_note"), "equivalent anchor note missing")
        anchors[a["anchor_kind"]]+=1
    require(anchors == {"PUBLIC_EXACT_TEXT":97,"PUBLIC_EQUIVALENT_BRAND_RENAME":1}, "obligation anchor classification")

    unknown = (root / "reconstruction/UNKNOWNS.md").read_text()
    require(re.findall(r"^## (U-\d+)", unknown, re.M) == [f"U-{n:02}" for n in range(1,13)], "unknown register IDs")
    for item in m["models"]:
        verify(item["path"], item["sha256"])
    require(len(m["models"]) == 18, "expected 17 models and runner")
    replay = json.loads(verify(m["replay"]["path"], m["replay"]["sha256"]).read_text())
    require(replay["total"] == replay["passed"] == 17 and len(replay["results"]) == 17 and all(r["pass"] for r in replay["results"]), "replay failure")
    print(json.dumps({"status":"PASS","sources":len(sources),"observations":len(obs),"reviewed":observed_counts["PUBLISHED_CONTRACT_OBSERVED"],"proposed":observed_counts["PROPOSED_SOURCE_OBSERVATION"],"obligation_anchors":sum(anchors.values()),"claims":len(ids),"unknowns":12,"model_files":len(m["models"]),"replay_passed":17,"scope":"public integrity and traceability; external truth not certified"},ensure_ascii=False))
if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"FAIL: {exc}",file=sys.stderr)
        sys.exit(1)
