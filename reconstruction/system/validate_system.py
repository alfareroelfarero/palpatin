"""Structural and epistemic scope checks, not truth/production tests."""
import json,re,pathlib,subprocess,sys,hashlib
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def read(p): return json.loads(p.read_text())
def validate(m,im,g):
    N={x['id']:x for x in g['nodes']}; E={x['id']:x for x in g['edges']}
    records=m['actors']+m['groups']+m['components']+m['opaque_boundaries']; edges=im['interfaces']
    ids={x['id']:x for x in records}
    assert len(ids)==len(records) and len({e['id'] for e in edges})==len(edges)
    assert set(ids).isdisjoint(e['id'] for e in edges)
    assert m['baseline_sha']==im['baseline_sha']=='2971c0444929fdd96028a2a341fa81e3a8462f69'
    assert m['historical_cutoff']=='2026-08-23' and m['source_snapshot_date']=='2026-12-27'
    for x in records+edges:
        assert x['physical_topology']=='UNKNOWN' and x['vendor_implementation_status']=='UNKNOWN'
        assert x['deployment_valid_from'] is None and x['deployment_valid_to'] is None and x['deployment_version'] is None
        assert x['evidence_effect']=='NONE_AUTOMATIC' and x['historical_cutoff']=='2026-08-23'
        assert x['source_snapshot_date']=='2026-12-27'
        assert x['epistemic_kind'] in {'FACT','INDIRECT_TRACE','RECONSTRUCTION','HYPOTHESIS','UNKNOWN'}
        assert 'CONFIRMED'!=x['status']
        if x['status'] in {'DOCUMENT_DESCRIPTION_ONLY','PROPOSED_DESCRIPTION_ONLY'}: assert x['evidence']
        if x['epistemic_kind']=='FACT': assert x['origin']=='VENDOR_PUBLIC'
        for ref in x['claim_refs']:
            assert N[ref['id']]['type']=='CLAIM' and ref['status']==N[ref['id']]['verification_status'] and ref['association']=='CONTEXT_ONLY'
        for i in x['unknown_refs']: assert N[i]['type']=='UNKNOWN'
        for s in x['evidence']:
            o=N[s['observation_id']]; source=N[s['source_id']]; e=E[s['provenance_edge_id']]
            assert o['type']=='OBSERVATION' and source['type']=='SOURCE'
            assert e['source']==o['id'] and e['target']==source['id'] and e['relation']=='derived_from'
            assert o['source_id']==source['id'] and s['root_id']==o['root_id']
            assert s['review_state']==o['review_state'] and s['time']==o['time'] and s['locator']==o['locator']
            assert s['scope']==o['scope'] and s['source_url']==source['locator']['external_url'] and s['source_limit']==o['limit']
            assert s['relation']==('CONTEXT_ONLY' if o['id']=='O-036' else 'DOCUMENT_DESCRIPTION_ONLY')
    for c in m['components']+m['opaque_boundaries']:
        for k in ['owner','what','why','example','inputs','process','outputs','state','failure','lifecycle','alternatives','falsifier','unknown']: assert c[k]
        assert c['relations']==[e['id'] for e in edges if c['id'] in (e['source'],e['target'])]
        if c in m['components']: assert ids[c['group']]['level']=='L1'
        else: assert c['epistemic_kind']==c['status']=='UNKNOWN' and c['group']=='OPAQUE'
    assert {u for c in m['opaque_boundaries'] for u in c['unknown_refs']}=={n for n in N if re.fullmatch(r'U-\d\d',n)}
    claim_ids={n for n in N if N[n]['type']=='CLAIM'}
    assert set(m['claim_crosswalk'])==claim_ids
    for i,rs in m['claim_crosswalk'].items():
        assert rs==sorted(n['id'] for n in m['components']+m['opaque_boundaries']+edges if i in [x['id'] for x in n['claim_refs']]) and rs
    for e in edges:
        assert e['source'] in ids and e['target'] in ids and e['source']!=e['target']
        assert e['transaction_boundary']=='UNKNOWN'
        assert e['scope'] and e['payload'] and e['failure']
        assert e['epistemic_kind']=={'DOCUMENTED_CONTRACT':'FACT','BOUNDED_RECONSTRUCTION':'RECONSTRUCTION','ILLUSTRATIVE':'RECONSTRUCTION','UNKNOWN':'UNKNOWN'}[e['type']]
        assert e['origin']=={'DOCUMENTED_CONTRACT':'VENDOR_PUBLIC','BOUNDED_RECONSTRUCTION':'RESEARCH_SYNTHESIS','ILLUSTRATIVE':'ILLUSTRATIVE','UNKNOWN':'RESEARCH_SYNTHESIS'}[e['type']]
        assert e['status']=={'DOCUMENTED_CONTRACT':'DOCUMENT_DESCRIPTION_ONLY','BOUNDED_RECONSTRUCTION':'HYPOTHESIS','ILLUSTRATIVE':'ILLUSTRATIVE_ONLY','UNKNOWN':'UNKNOWN'}[e['type']]
    assert m['counts']==dict(actors=len(m['actors']),groups=len(m['groups']),components=len(m['components']),opaque_boundaries=len(m['opaque_boundaries']),interfaces=len(edges))
    return m['counts']
def main():
    m=read(HERE/'system_map.json'); im=read(HERE/'interface_matrix.json'); g=read(ROOT/'reconstruction/provenance/evidence_graph.json')
    print(validate(m,im,g))
    # Every explicitly labeled edge of each visual view must resolve and match endpoints.
    edge_by={e['id']:e for e in im['interfaces']}
    for p in (HERE/'architecture_views').glob('*.md'):
        for line in p.read_text().splitlines():
            if '-.' not in line or '.->' not in line: continue
            a=re.match(r'\s*(\w+)(?:\["[^"]+"\])?\s+-\.\s*(.*?)\s*\.->\s*(\w+)',line)
            assert a,line
            for i in re.findall(r'I\d\d',a[2]):
                e=edge_by[i]; assert (e['source'],e['target'])==(a[1],a[3]),(p.name,i,a.groups())
    # Deterministic generated artefacts; no changes if already clean.
    paths=[HERE/'system_map.json',HERE/'interface_matrix.json',HERE/'component_catalog.md',HERE/'interface_matrix.md']+sorted((HERE/'architecture_views').glob('*.md'))
    before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    subprocess.run([sys.executable,str(HERE/'build_system.py')],check=True)
    assert before=={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    print('Scope, exact provenance joins, open questions, complete claim crosswalk, figure edge matches and deterministic output: PASS')
if __name__=='__main__': main()
