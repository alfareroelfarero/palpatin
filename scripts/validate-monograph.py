#!/usr/bin/env python3
"""Check exact reviewed manuscript, citations and source bindings; no semantic proof or network."""
import argparse, collections, copy, hashlib, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/'docs/monograph'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def need(x,message):
    if not x:raise ValueError(message)
def val(root, lock, docs, metadata, bib):
    need(lock['schema_version']==1,'schema')
    need(set(docs)=={'en','ru'},'missing language')
    need(metadata['manuscript_version']=='1.15' and metadata['manuscript_date']=='2026-12-29','version or date')
    need(metadata['publication_status']=='LOCAL_UNPUBLISHED_RESEARCH_MANUSCRIPT' and metadata['peer_review_status']=='NOT_ESTABLISHED','overclaim publication/review')
    need(all(metadata[k] is None for k in ('publication_date','doi','license','funding_declaration','competing_interests_declaration')),'unverified metadata')
    need(all(metadata['author_attribution'][k] is None for k in ('legal_name','orcid','affiliation')),'unverified identity')
    need(metadata['author_attribution']['handle']=='alfareroelfarero','public handle')
    keys=re.findall(r'^@\w+\{([^,\s]+),',bib,re.M)
    need(len(keys)==17 and len(set(keys))==17,'bibliography duplicate/missing record')
    for lang,t in docs.items():
        need(t.splitlines()[0]=='# '+metadata['title'][lang],'title mismatch')
        cite=set(re.findall(r'@([A-Za-z][A-Za-z0-9]+)',t))
        need(cite<=set(keys) and len(cite)>=12,'citation consistency')
        markers=re.findall(r'^## (\d+)\.',t,re.M) if lang=='en' else re.findall(r'^## M(\d+) —',t,re.M)
        need([int(x) for x in markers]==list(range(1,11)),'section coverage')
        for s in ('129','112','107','24','519','526','14/20','14/14','7/7','131,072' if lang=='en' else '131 072','17,668' if lang=='en' else '17 668'):
            need(s in t,'missing key result '+lang+': '+s)
        need('NOT_BLIND' in t,'missing protocol limitation')
    for p,h in lock['source_sha256'].items():
        f=(root/p).resolve()
        need(f.is_relative_to(root.resolve()) and f.is_file() and sha(f)==h,'frozen source drift '+p)
    for p,h in lock['reviewed_text_sha256'].items():
        f=(root/p).resolve()
        need(f.is_relative_to(root.resolve()) and f.is_file() and sha(f)==h,'reviewed text drift '+p)
    def data(p):return load(root/p)
    s=data('evidence/source-index.json')['sources'];o=data('evidence/observations.json')['observations'];c=data('reconstruction/CLAIMS.json')['claims'];g=data('reconstruction/provenance/evidence_graph.json');m=data('reconstruction/system/system_map.json');i=data('reconstruction/system/interface_matrix.json')['interfaces']
    need(len(s)==129 and len(o)==112 and len(c)==24,'registry count')
    need(collections.Counter(x['status'] for x in c)=={'HYPOTHESIS':22,'UNKNOWN':2},'claim state drift')
    need(collections.Counter(x['status'] for x in o)=={'PROPOSED_SOURCE_OBSERVATION':107,'PUBLISHED_CONTRACT_OBSERVED':5},'observation state drift')
    need(sum(x['independence_root_id']=='ROOT-PALANTIR' for x in s)==120 and all(x['valid_from'] is None and x['valid_to'] is None for x in s),'origin/validity drift')
    need(len(g['nodes'])==519 and len(g['edges'])==526 and not any(e['relation']=='supports' for e in g['edges']),'graph drift')
    need(len(m['components'])==28 and len(m['groups'])==6 and len(m['opaque_boundaries'])==13 and len(i)==36,'architecture counts')
    need(collections.Counter(x['type'] for x in i)=={'DOCUMENTED_CONTRACT':18,'BOUNDED_RECONSTRUCTION':12,'ILLUSTRATIVE':5,'UNKNOWN':1},'interface classes')
    rows=data('methodology/benchmark-control/scored_rows.json')
    for arm in ('BASELINE','EWTAR'):
        a=[x for x in rows if x['arm']==arm and x['unit_id'].startswith('P')];known=[x for x in a if x['truth']!='KEY_UNRESOLVED']
        need(len(a)==21 and len(known)==20 and sum(x['prediction']==x['truth'] for x in known)==14 and sum(x['prediction']=='UNKNOWN' for x in known)==6,'benchmark counts')
        need(sum(x['warrant_status']=='WARRANTED_UNKNOWN' for x in a)==7 and all(x['warrant_status'].startswith('WARRANTED_') for x in a),'warrant counts')
    need({x['unit_id']:x['prediction'] for x in rows if x['arm']=='BASELINE'}=={x['unit_id']:x['prediction'] for x in rows if x['arm']=='EWTAR'},'paired predictions')
    f=data('research/formal-audit/supplemental/lead_cycle_characterization.json')['results'][-1]
    need((f['graphs'],f['base_cases'],f['retractions'],f['comparisons'],f['unsupported_warm_cases'],f['greatest_fixed_mismatch'])==(4096,65536,131072,196608,17668,0),'finite replay counts')
    return {'status':'PASS','reviewed_files':len(lock['reviewed_text_sha256']),'source_files':len(lock['source_sha256']),'bibliography_records':len(keys),'sections_per_language':10,'scope':'checked text identity, citation keys, selected source-derived facts; no semantic truth, external review, or deployment proof'}
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--self-test',action='store_true');q=a.parse_args()
    lock=load(D/'monograph_review_lock.json');docs={l:(D/f'manuscript_{l}.md').read_text() for l in ('en','ru')};m=load(D/'citation_metadata.json');b=(D/'bibliography.bib').read_text()
    result=val(ROOT,lock,docs,m,b)
    if q.self_test:
        cases=[]
        def reject(label,L=lock,T=docs,M=m,B=b):
            try:val(ROOT,L,T,M,B)
            except ValueError:cases.append(label);return
            raise AssertionError('accepted invalid input '+label)
        n=copy.deepcopy(m);n['doi']='unverified';reject('unverified DOI',M=n)
        n=copy.deepcopy(m);n['publication_status']='PUBLISHED';reject('invented publication',M=n)
        n=copy.deepcopy(m);n['author_attribution']['orcid']='unverified';reject('unverified ORCID',M=n)
        t=docs.copy();t['ru']=t['ru'].replace('## M07 —','## M11 —');reject('lost section',T=t)
        t=docs.copy();t['en']=t['en']+'\n[@NonexistentReference]';reject('unresolved citation',T=t)
        reject('duplicate reference',B=b+b)
        l=copy.deepcopy(lock);p=next(iter(l['source_sha256']));l['source_sha256'][p]='0'*64;reject('frozen source drift',L=l)
        l=copy.deepcopy(lock);p=next(iter(l['reviewed_text_sha256']));l['reviewed_text_sha256'][p]='0'*64;reject('review drift',L=l)
        result={'status':'PASS','negative_guards':len(cases),'cases':cases}
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
