#!/usr/bin/env python3
"""Verify the frozen public lineage projection and date overlay, not external truth."""
import argparse,json
from pathlib import Path
from build_graph import build as build_graph
from build_version_timeline import bld as build_versions
from build_contradictions import build as build_contradictions
from validate_graph import validate as validate_graph
from validate_timeline import validate as validate_timeline

def check(ok,message):
    if not ok: raise ValueError(message)
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def verify_overlay(root,d,t):
    v=read(d/"version_timeline.json");h=read(d/"historical_timeline.json");c={x['id']:x for x in read(root/"reconstruction/CLAIMS.json")['claims']}
    check(t['baseline_sha']==v['baseline_sha']==h['baseline_sha'] and t['historical_cutoff']==v['historical_cutoff']==h['historical_cutoff'],'timeline baseline mismatch')
    check(t['events']==h['events'] and t['uncertainties']==h['uncertainties'],'historical event projection drift')
    pins={x['source_id']:x for x in v['sources'] if x['historical_relation']=='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION'}
    projected={x['source_id']:x for x in t['artifact_scope_projection']}
    check(len(projected)==len(t['artifact_scope_projection'])==35 and projected.keys()==pins.keys(),'artifact pin coverage')
    for sid,p in projected.items():
        s=pins[sid];rev=s['revision_at'];pub=s['date_publication']
        check(p['artifact_as_of']==(rev[:10] if rev else pub) and p['date_kind']==('GIT_REVISION' if rev else 'PATENT_PUBLICATION') and p['revision_at']==rev and p['publication_date']==pub and p['revision_id']==s['revision_id'],'artifact date drift')
        check(p['deployment_as_of'] is p['valid_from'] is p['valid_to'] is None and p['claim_status_effect']=='NONE_AUTOMATIC','fabricated deployment applicability')
    sem=read(d/'claim_semantics.json')['claims'];hist=read(d/'claim_history.json')['claims']
    check({x['claim_id'] for x in sem}==set(c) and len(sem)==24,'claim semantic coverage')
    for s in sem:
        x=c[s['claim_id']]
        check(s['status']==x['status'] and s['assumptions'] is None and not s['historical_deployment_verified'] and not s['alternative_set_exhaustive'] and not s['alternative_set_exclusive_established'],'claim semantic scope drift')
    check(all(x['statement']==c[x['id']]['claim'] for x in hist),'claim statement history drift')
    return {'artifact_pins':len(projected),'claim_semantics':len(sem),'history_statements':len(hist)}
def main():
    a=argparse.ArgumentParser();a.add_argument('baseline',type=Path);a.add_argument('directory',type=Path);p=a.parse_args();root,d=p.baseline,p.directory
    g,l=build_graph(root)
    check(g==read(d/'evidence_graph.json') and l==read(d/'claim_lineage.json'),'deterministic graph drift')
    check(build_versions(root)==read(d/'version_timeline.json'),'deterministic temporal drift')
    check(build_contradictions(root)==read(d/'contradiction_register.json'),'deterministic contradiction drift')
    r=validate_graph(root,g,l);v=validate_timeline(root,d);t=read(d/'timeline.json');overlay=verify_overlay(root,d,t)
    # Negative fixtures alter only an in-memory copy, never baseline data.
    import copy
    negatives=0
    for field,value in [('artifact_as_of','2027-01-01'),('deployment_as_of','2026-08-23')]:
        bad=copy.deepcopy(t);bad['artifact_scope_projection'][0][field]=value
        try: verify_overlay(root,d,bad)
        except ValueError: negatives+=1
        else: raise AssertionError('bad date accepted')
    bad=copy.deepcopy(t);bad['artifact_scope_projection'].pop()
    try: verify_overlay(root,d,bad)
    except ValueError: negatives+=1
    else: raise AssertionError('missing pin accepted')
    print(json.dumps({'status':'PASS','graph':r,'timeline':v,'overlay':overlay,'negative_overlay_cases':negatives,'scope':'Local provenance and temporal invariants only'},ensure_ascii=False))
if __name__=='__main__':main()
