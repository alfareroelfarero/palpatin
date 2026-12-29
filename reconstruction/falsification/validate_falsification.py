"""Structural checks of non-promoting falsification overlay; not truth verification."""
from pathlib import Path
import json,csv,hashlib,subprocess,sys
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
def read(p):return json.loads(p.read_text())
def h(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def validate(w,log,C,G,S,O,M,I):
    N={n['id']:n for n in G['nodes']}; E={e['id']:e for e in G['edges']}; C={c['id']:c for c in C}
    S={x['id']:x for x in S}; O={x['id']:x for x in O}
    cases=w['claim_cases']+w['unknown_cases']; subjects={c['id']:c for c in cases}
    L={x['id']:x for x in w['provisional_leads']}; X={x['id']:x for x in w['negative_checks']}
    assert len(subjects)==len(cases)==37
    assert {c['id'] for c in w['claim_cases']}==set(C)=={x for x,n in N.items() if n['type']=='CLAIM'}
    assert {c['id'] for c in w['unknown_cases']}=={x for x,n in N.items() if n['type']=='UNKNOWN'}|{'X13'}
    assert w['baseline_sha']==log['baseline_sha']=='4fbf34e29739aecafc4c31fa670382c6473aecf7'
    assert w['historical_cutoff']=='2026-08-23' and w['checked_date']=='2026-12-29'
    assert hashlib.sha256((HERE/'pre_registration.tsv').read_bytes()).hexdigest()==w['pre_registration_sha256']
    assert len(L)==len(w['provisional_leads'])==7 and len(X)==len(w['negative_checks'])==11
    assert not(set(L)&set(N)) and not(set(X)&set(N))
    sysrefs={x['id']:x for x in M['components']+M['opaque_boundaries']+I}
    for c in cases:
        i=c['id'];assert c['canonical_status']==(C[i]['status'] if i in C else 'UNKNOWN')
        assert c['original_statement']==(C[i]['claim'] if i in C else N[i]['statement'] if i in N else 'Security audit completeness')
        assert c['canonical_record_hash']==(h(C[i]) if i in C else h(N[i]) if i in N else None)
        assert c['nonexclusive'] and c['nonexhaustive'] and c['confidence'] is None
        assert c['historical_cutoff']=='2026-08-23' and c['checked_date']=='2026-12-29'
        assert c['valid_from'] is c['valid_to'] is c['version'] is None
        assert c['H0']['outcome']=='INSUFFICIENT' and c['outcome']=='INSUFFICIENT' and c['runtime_test']=='NOT_RUN'
        assert c['claim_status_effect']=='NONE_AUTOMATIC' and c['discriminator'] and c['method'] and c['scope']
        assert len(c['alternatives'])==2 and len({a['statement'] for a in c['alternatives']})==2
        for a in c['alternatives']: assert a['prediction'] and a['disconfirmation'] and a['status']=='LIVE' and a['qualification']
        inherited=[e['source'] for e in G['edges'] if e['target']==i and e['relation']=='alternative_to']
        assert [x['id'] for x in c['inherited_alternative_nodes']]==inherited
        for a in c['inherited_alternative_nodes']:
            assert a['statement']==N[a['id']]['statement'] and a['status']=='INSUFFICIENT'
        if i in C:assert c['original_alternatives']==C[i]['alternatives'] and c['canonical_source_context']==C[i]['public_source_ids']
        elif i in N:assert c['original_alternatives']==[a['statement'] for a in c['inherited_alternative_nodes']] and c['canonical_source_context']==[e['source'] for e in G['edges'] if e['target']==i and e['relation']=='public_lead']
        else: assert c['original_alternatives']==[] and c['canonical_source_context']==[]
        expected=[x for x in sysrefs.values() if i in x.get('unknown_refs',[]) or i in [h['id'] for h in x.get('claim_refs',[])] or x['id']==i]
        assert c['system_refs']==[x['id'] for x in expected]
        assert [e['observation_id'] for e in c['context_evidence']]==sorted({e['observation_id'] for x in expected for e in x['evidence']})
        for o in c['context_evidence']:
            n=N[o['observation_id']]; e=E[o['provenance_edge_id']]
            assert n['source_id']==o['source_id']==e['target'] and e['source']==n['id'] and e['relation']=='derived_from'
            assert o['root_id']==n['root_id'] and o['review_state']==n['review_state'] and o['scope']==n['scope'] and o['time']==n['time'] and o['locator']==n['locator']
            assert o['source_url']==S[o['source_id']]['url'] and o['relation']=='CONTEXT_ONLY'
        assert c['negative_check_ids']==[x['id'] for x in X.values() if i in x['targets']]
        assert c['provisional_lead_ids']==[l['id'] for l in L.values() if i in l['related_ids']]
    for l in L.values():
        assert l['status']=='PROPOSED_UNADMITTED' and l['claim_status_effect']=='NONE_AUTOMATIC' and l['root_id']=='ROOT-PALANTIR'
        assert l['publication_date'] is l['valid_from'] is l['valid_to'] is None and not l['historic_deployment_verified'] and l['retrieved_date']=='2026-12-29'
        assert l['description'] and l['limit'] and l['locator'] and set(l['related_ids'])<=set(subjects)
        assert l['url'] not in {s['url'] for s in S.values()}
    for n in X.values():
        assert n['test_type']=='DOCUMENTARY_COUNTEREXAMPLE_TO_STRONGER_PROPOSITION' and n['outcome']=='REFUTED_SCOPED_DOCUMENTARY_ONLY'
        assert n['scope'] and n['counterevidence'] and n['proposition'] and n['locator'] and set(n['targets'])<=set(subjects)
        assert n['canonical_claim_effect']=='NONE_AUTOMATIC' and n['deployment_validity'] is None and n['retrieved_date']=='2026-12-29'
        if n['lead_id']:
            l=L[n['lead_id']]; assert n['admission']=='PROVISIONAL_NOT_ADMITTED' and n['source_id'] is n['observation_id'] is n['provenance_edge_id'] is None and n['source_url']==l['url'] and n['root_id']==l['root_id']
        else:
            e=E[n['provenance_edge_id']]; assert n['admission']=='EXISTING_CONTEXT' and e['source']==n['observation_id'] and e['target']==n['source_id'] and e['relation']=='derived_from'
            assert n['source_url']==S[n['source_id']]['url'] and n['root_id']==N[n['observation_id']]['root_id']
    assert log['canonical_review_events_added']==0 and log['previous_history_preserved']
    assert {x['claim_id'] for x in log['records']}==set(C) and len(log['records'])==24
    prev=None
    for entry in log['records']:
        v=C[entry['claim_id']]
        assert entry['prior_status']==entry['after_status']==v['status'] and entry['prior_statement']==entry['after_statement']==v['claim'] and entry['record_hash']==h(v)
        assert not entry['canonical_review_event'] and entry['previous_entry_hash']==prev and entry['entry_hash']==h({k:vv for k,vv in entry.items() if k!='entry_hash'})
        prev=entry['entry_hash']
    assert w['counts']==dict(claims=24,legacy_unknowns=12,additional_unknowns=1,alternatives=74,h0=37,documentary_counterexamples=11,provisional_leads=7,canonical_changes=0)
    return w['counts']
def inputs():
    return (read(HERE/'unknowns_workbook.json'),read(HERE/'claim_revision_log.json'),read(ROOT/'reconstruction/CLAIMS.json')['claims'],read(ROOT/'reconstruction/provenance/evidence_graph.json'),read(ROOT/'evidence/source-index.json')['sources'],read(ROOT/'evidence/observations.json')['observations'],read(ROOT/'reconstruction/system/system_map.json'),read(ROOT/'reconstruction/system/interface_matrix.json')['interfaces'])
def main():
    print(validate(*inputs()))
    with (HERE/'falsification_matrix.csv').open() as f: r=list(csv.DictReader(f));assert len(r)==111 and len({x['alternative_id'] for x in r})==111
    cards=list((HERE/'hypothesis_cards').glob('*.md'));assert len(cards)==37
    paths=[HERE/'unknowns_workbook.json',HERE/'claim_revision_log.json',HERE/'falsification_matrix.csv',HERE/'negative_findings.md']+cards
    attrs={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    subprocess.run([sys.executable,str(HERE/'build_falsification.py')],check=True)
    assert attrs=={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    result=json.loads(subprocess.check_output([sys.executable,str(HERE/'palp_06_06_synthetic.py')],text=True))
    assert result==read(HERE/'palp_06_06_synthetic.json')
    print('PASS: complete coverage, provenance, immutable statuses, scope, nonpromotion, deterministic generation and synthetic replay')
if __name__=='__main__':main()
