#!/usr/bin/env python3
"""Independent structural/provenance checks for the pinned 1.4 graph, not vendor truth."""
import argparse,collections,hashlib,json,re
from pathlib import Path
BASE='b9d3f1125660eb0f8570e920eb0f3aceb5e2f2f6'
CUT='2026-08-23'
TIME=('date_publication','published_or_version','retrieved_at','date_retrieved','valid_from','valid_to','historical_relation')
def require(x,msg):
    if not x: raise ValueError(msg)
def read(root,p):return json.loads((root/p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mapping(rows):
    d={r['id']:r for r in rows};require(len(d)==len(rows),'duplicate ID');return d
def validate(root,graph,lineage):
    root=root.resolve()
    require(graph['baseline_sha']==lineage['baseline_sha']==BASE and graph['historical_cutoff']==lineage['historical_cutoff']==CUT,'baseline/cutoff mismatch')
    m=read(root,'evidence/manifest.json')
    require(m['publication_scope']=='PUBLIC_RESEARCH_ONLY' and not m['private_corpus_included'],'non-public scope')
    for item in m['evidence_records']:
        p=(root/item['path']).resolve();require(p.is_relative_to(root) and p.is_file(),'unsafe manifest path');require(sha(p)==item['sha256'],'immutable baseline hash mismatch')
    S=mapping(read(root,'evidence/source-index.json')['sources']);O=mapping(read(root,'evidence/observations.json')['observations']);C=mapping(read(root,'reconstruction/CLAIMS.json')['claims'])
    require((len(S),len(O),len(C))==(129,112,24),'baseline coverage')
    require(collections.Counter(c['status'] for c in C.values())=={'HYPOTHESIS':22,'UNKNOWN':2},'claim baseline changed')
    N=mapping(graph['nodes']); E=mapping(graph['edges'])
    def subset(typ):return {k:n for k,n in N.items() if n['type']==typ}
    require(set(subset('SOURCE'))==set(S) and set(subset('OBSERVATION'))==set(O) and set(subset('CLAIM'))==set(C),'source/observation/claim graph coverage mismatch')
    require(set(n['type'] for n in N.values())=={'SOURCE','OBSERVATION','CLAIM','ALTERNATIVE','ASSUMPTION','UNKNOWN','MODEL','DESIGN'},'node type mismatch')
    cache={}
    def locator(obj):
        loc=obj['locator'];p=(root/loc['path']).resolve()
        require(p.is_relative_to(root) and p.is_file(),'locator path invalid')
        if p not in cache:cache[p]=p.read_text(encoding='utf-8')
        if 'json_pointer' in loc:
            v=json.loads(cache[p]);pointer=loc['json_pointer'];require(pointer.startswith('/'),'bad JSON pointer')
            try:
                for frag in pointer.split('/')[1:]:
                    frag=frag.replace('~1','/').replace('~0','~');v=v[int(frag)] if isinstance(v,list) else v[frag]
            except (KeyError,IndexError,ValueError,TypeError):raise ValueError('unresolved JSON pointer')
            return v
        if 'line' in loc:
            lines=cache[p].splitlines();i=loc['line'];require(isinstance(i,int) and 1<=i<=len(lines),'bad line locator')
            if 'heading' in loc:require(lines[i-1].lstrip('# ').strip()==loc['heading'],'heading-line mismatch')
            return lines[i-1]
        if 'heading' in loc:
            require(any(line.lstrip('# ').strip()==loc['heading'] for line in cache[p].splitlines() if line.startswith('#')),'unresolved heading locator')
        else:raise ValueError('missing locator target')
    for n in N.values():
        require(n.get('scope') and n.get('origin'),'missing node scope/origin')
        v=locator(n);id=n['id']
        if n['type']=='SOURCE':
            x=S[id];require(v==x,'source locator record mismatch')
            require(n['scope']==x['scope'] and n['locator']['external_url']==x['url'] and n['locator']['section']==x['locator'],'source scope/URL/section mismatch')
            require(n['time']=={k:x.get(k) for k in TIME},'source time backdating/drift')
            require(n['root_id']==x['independence_root_id'] and n['artifact_root_id']==x['artifact_root_id'],'source root mismatch')
            require((n['access_status'],n['access_depth'],n['verification'],n['publication_scope'],n['body_sha256'])==(x['status'],x['access_depth'],x['verification'],x['publication_scope'],x['body_sha256']),'source metadata mismatch')
            require(n['summary']==(x['summary'] if x['publication_scope']=='PUBLIC_METADATA_AND_PARAPHRASE' else None),'source summary or restricted content drift')
        if n['type']=='OBSERVATION':
            x=O[id];s=S[x['source_id']];require(v==x,'observation locator record mismatch')
            require(n['source_id']==x['source_id'] and n['review_state']==x['status'] and n['statement']==x['observation'] and n['limit']==x['limit'] and n['locator']['section']==x['section'],'observation statement/status/source mismatch')
            require(n['scope']==x.get('scope',s['scope']) and n['root_id']==s['independence_root_id'] and n['time']=={k:s.get(k) for k in TIME},'observation scope/root/time mismatch')
            require(n['epistemic_kind']==x.get('epistemic_kind','FACT') and n['origin']==x.get('origin','VENDOR_PUBLIC'),'observation kind/origin mismatch')
        if n['type']=='CLAIM':
            x=C[id];require(v==x,'claim locator record mismatch')
            require((n['statement'],n['verification_status'],n['scope'],n['prediction'],n['falsifier'],n['next_evidence'],n['source_verification'])==(x['claim'],x['status'],x['time_scope'],x['prediction'],x['falsification'],x['next_evidence'],x['source_verification']),'claim immutable text/status/scope mismatch')
            require(n['epistemic_kind']==x['status'] and n['origin']=='RESEARCH_SYNTHESIS','claim kind/origin promotion')
        if n['type']=='ASSUMPTION':require(n['status']=='UNSPECIFIED_IN_BASELINE','invented assumption')
        if n['type']=='ALTERNATIVE':
            require(n['verification_status']=='HYPOTHESIS' and n['epistemic_kind']=='HYPOTHESIS','alternative promoted')
            if isinstance(v,str) and n['locator']['path']=='reconstruction/CLAIMS.json':require(n['statement']==v,'alternative text drift')
        if n['type'] in {'MODEL','DESIGN'}:require(n['origin']==('MODEL_RESULT' if n['type']=='MODEL' else 'OWN_DESIGN'),'model/design origin drift')
        if n['type']=='UNKNOWN':require(n['verification_status']==n['epistemic_kind']=='UNKNOWN','unknown promoted')
    design=mapping(read(root,'research/unified-core-obligations-009.json')['obligations'])
    require(set(subset('DESIGN'))==set(design)|{'D-001'},'design obligation coverage')
    for id,x in design.items():
        n=N[id]; require(locator(n)==x and n['statement']==x['normalized'] and n['status']==x['status'],'design obligation drift')
        anchor=n['anchor']; ref=x['source']; require(all(anchor[k]==ref[k] for k in ('path','line','blob','anchor_kind')),'design anchor mismatch')
    replay=read(root,'evidence/model-replay-local.json')['results']; models=list(subset('MODEL').values())
    require(len(models)==len(replay)==17 and {n['name'] for n in models}=={x['name'] for x in replay},'model coverage')
    manifest={x['path']:x['sha256'] for x in m['models']}
    for n in models:
        x=locator(n);a=n['artifact'];p=(root/a['path']).resolve()
        require(n['name']==x['name'] and n['passed']==x['pass'] and a['path'] in manifest and p.is_relative_to(root) and sha(p)==a['sha256']==manifest[a['path']],'model artifact integrity')
    adj=collections.defaultdict(list);deg={k:0 for k in N};degree=collections.Counter();pairs=set()
    for e in E.values():
        a,b,rel=e['source'],e['target'],e['relation'];require(a in N and b in N and a!=b,'dangling edge or self cycle')
        require(e.get('scope') and (e.get('relation_semantics') or e.get('limit')),'missing edge scope/semantics');require(e['evidence_effect']=='NONE_AUTOMATIC','edge outcome promoted')
        require(rel in {'derived_from','context_only','public_lead','alternative_to','requires','scope_member_of'},'unadmitted proof/contradiction/supersession edge')
        v=locator(e);na,nb=N[a],N[b]
        if rel=='derived_from':require(na['type']=='OBSERVATION' and nb['type']=='SOURCE' and v==b and O[a]['source_id']==b,'wrong provenance edge')
        elif rel=='requires':require(na['type'] in {'CLAIM','UNKNOWN'} and nb['type']=='ASSUMPTION','wrong prerequisite edge')
        elif rel=='alternative_to':require(na['type']=='ALTERNATIVE' and nb['type'] in {'CLAIM','UNKNOWN'},'wrong alternative endpoint')
        elif rel=='scope_member_of':require(na['type']==nb['type']=='DESIGN','wrong scope membership')
        elif nb['type']=='CLAIM':
            require(isinstance(v,dict) and v.get('source_id') and v.get('relation')==e['original_relation'] and v.get('limit')==e['limit'],'claim relation locator/semantic mismatch')
            sid=v['source_id'];require(na['type'] in {'SOURCE','OBSERVATION'} and ((na['type']=='SOURCE' and a==sid) or (na['type']=='OBSERVATION' and a in v['observation_ids'] and O[a]['source_id']==sid)),'wrong claim relation source')
            expected='public_lead' if na['type']=='SOURCE' and (v['relation']=='PUBLIC_LEAD' or v['relation'].startswith('TOPICAL_OTHER')) else 'context_only'
            require(rel==expected and e['scope']==C[b]['time_scope'],'wrong claim relation kind/scope')
        else:require((rel=='public_lead' and na['type']=='SOURCE' and nb['type']=='UNKNOWN') or (rel=='context_only' and na['type']=='MODEL' and nb['type']=='DESIGN'),'wrong context endpoint')
        pair=(a,b,rel);require(pair not in pairs,'duplicate edge');pairs.add(pair);adj[a].append(b);deg[b]+=1;degree.update([a,b])
    q=collections.deque(k for k in deg if not deg[k]);visited=0
    while q:
        a=q.popleft();visited+=1
        for b in adj[a]:
            deg[b]-=1
            if not deg[b]:q.append(b)
    require(visited==len(N),'cyclic graph')
    require({(a,b) for a,b,r in pairs if r=='derived_from'}=={(o['id'],o['source_id']) for o in O.values()},'missing observation provenance')
    L=mapping(lineage['claims']);U=mapping(lineage['unknowns']);require(set(L)==set(C) and set(U)==set(subset('UNKNOWN')),'lineage coverage')
    for id,x in C.items():
        p=L[id];require(p['status']==x['status'] and p['scope']==x['time_scope'] and locator(p)==x,'claim lineage immutable fields')
        require(set(p['source_ids'])==set(x['public_source_ids']) and set(p['observation_ids'])==set(x['related_observation_ids']) and set(p['proposed_observation_ids'])==set(x['proposed_observation_ids']),'claim lineage S/O coverage')
        related={e['id'] for e in E.values() if e['target']==id and e['relation'] in {'context_only','public_lead'}}
        require(set(p['edge_ids'])==related,'claim lineage edge coverage')
        require({E[e]['source'] for e in related}==set(x['public_source_ids']+x['related_observation_ids']+x['proposed_observation_ids']),'missing source/observation-to-claim edge')
        require(p['evidence_gap']==x['next_evidence'] and p['direct_mechanism_evidence_count']==0 and p['claim_status_effect']=='NONE_AUTOMATIC','claim gap or proof promotion')
        require([N[a]['statement'] for a in p['alternative_ids']]==x['alternatives'] and all((a,id,'alternative_to') in pairs for a in p['alternative_ids']),'claim alternative coverage')
        require(len(p['assumption_ids'])==1 and all((id,a,'requires') in pairs for a in p['assumption_ids']),'claim assumption gap missing')
    unknown_text=(root/'reconstruction/UNKNOWNS.md').read_text();matches=list(re.finditer(r'^## (U-\d\d) — (.+)$',unknown_text,re.M))
    require(set(U)=={a.group(1) for a in matches} and len(U)==12,'unknown register coverage')
    for i,match in enumerate(matches):
        id=match.group(1);segment=unknown_text[match.start():matches[i+1].start() if i+1<len(matches) else len(unknown_text)]
        refs=set(re.findall(r'\[(S-\d+)\]',segment));p=U[id]
        require(p['status']=='UNKNOWN' and p['evidence_gap'] and p['direct_mechanism_evidence_count']==0 and p['claim_status_effect']=='NONE_AUTOMATIC','unknown gap/status drift')
        require(set(p['source_ids'])==refs=={a for a,b,r in pairs if b==id and r=='public_lead'},'unknown source coverage')
        require(all((a,id,'alternative_to') in pairs for a in p['alternative_ids']) and len(p['assumption_ids'])==1 and all((id,a,'requires') in pairs for a in p['assumption_ids']),'unknown alternative/assumption gap')
    orphan=sorted(k for k in N if degree[k]==0);require(all(k in S for k in orphan),'unexpected orphan')
    require(graph['counts']['node_total']==len(N) and graph['counts']['edge_total']==len(E) and graph['counts']['orphan_count']==len(orphan) and sorted(graph['counts']['orphan_source_ids'])==orphan and graph['counts']['cycles']==0,'graph counters mismatch')
    require(graph['counts']['nodes']==dict(collections.Counter(n['type'] for n in N.values())) and graph['counts']['edges']==dict(collections.Counter(e['relation'] for e in E.values())),'type counters mismatch')
    return {'status':'PASS','baseline_sha':BASE,'nodes':len(N),'edges':len(E),'sources':len(S),'observations':len(O),'claims':len(C),'unknowns':len(U),'explicit_gap_count':len(L)+len(U),'cycles':0,'orphan_source_leads':len(orphan),'direct_vendor_mechanism_proofs':0,'scope':'Local structural projection; not vendor truth or semantic entailment'}
def main():
    p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('directory',type=Path);a=p.parse_args()
    print(json.dumps(validate(a.baseline,read(a.directory,'evidence_graph.json'),read(a.directory,'claim_lineage.json')),ensure_ascii=False))
if __name__=='__main__':main()
