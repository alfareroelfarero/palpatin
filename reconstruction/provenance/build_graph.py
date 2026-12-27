#!/usr/bin/env python3
"""Deterministic provenance projection of immutable PALPATINE 1.4 public records.
No new claim status reviews, private archive reads or external access.
"""
import argparse,collections,hashlib,json,re
from pathlib import Path
BASE='b9d3f1125660eb0f8570e920eb0f3aceb5e2f2f6'
CUT='2026-08-23'

def build(root):
 def load(p): return json.loads((root/p).read_text())
 def digest(p):return hashlib.sha256((root/p).read_bytes()).hexdigest()
 sp='evidence/source-index.json';op='evidence/observations.json';cp='reconstruction/CLAIMS.json';up='reconstruction/UNKNOWNS.md';mp='evidence/manifest.json';dp='research/unified-core-obligations-009.json';rp='evidence/model-replay-local.json'
 s=load(sp)['sources'];o=load(op)['observations'];c=load(cp)['claims'];manifest=load(mp);design=load(dp);replay=load(rp)
 assert (len(s),len(o),len(c),len(design['obligations']))==(129,112,24,98)
 assert all(digest(x['path'])==x['sha256'] for x in manifest['evidence_records'])
 nodes=[];edges=[];lineage=[];unknown_lineage=[];seen=set()
 si={x['id']:x for x in s};oi={x['id']:x for x in o}
 paths={}
 def loc(p,**kw):
  assert (root/p).is_file();paths[p]=True
  return {'path':p,**kw}
 def node(id,type,locator,scope,**kw):
  assert id not in seen;seen.add(id);nodes.append(dict(id=id,type=type,locator=locator,scope=scope,**kw))
 def edge(fr,to,rel,locator,scope,**kw):
  assert fr in seen and to in seen
  edges.append(dict(id=f'E-{len(edges)+1:04d}',source=fr,target=to,relation=rel,locator=locator,scope=scope,evidence_effect='NONE_AUTOMATIC',**kw))
 def time(s):
  return {k:s.get(k) for k in ('date_publication','published_or_version','retrieved_at','date_retrieved','valid_from','valid_to','historical_relation')}
 for i,x in enumerate(s):
  node(x['id'],'SOURCE',loc(sp,json_pointer=f'/sources/{i}',external_url=x['url'],section=x['locator']),x['scope'],access_status=x['status'],access_depth=x['access_depth'],root_id=x['independence_root_id'],artifact_root_id=x['artifact_root_id'],publication_scope=x['publication_scope'],summary=x['summary'] if x['publication_scope']=='PUBLIC_METADATA_AND_PARAPHRASE' else None,body_sha256=x['body_sha256'],time=time(x),origin='PUBLIC_SOURCE_POINTER',verification=x['verification'])
 for i,x in enumerate(o):
  z=si[x['source_id']]
  node(x['id'],'OBSERVATION',loc(op,json_pointer=f'/observations/{i}',section=x['section']),x.get('scope',z['scope']),statement=x['observation'],limit=x['limit'],source_id=z['id'],root_id=z['independence_root_id'],epistemic_kind=x.get('epistemic_kind','FACT'),origin=x.get('origin','VENDOR_PUBLIC'),review_state=x['status'],time=time(z))
  edge(x['id'],z['id'],'derived_from',loc(op,json_pointer=f'/observations/{i}/source_id',section=x['section']),x.get('scope',z['scope']),relation_semantics='Observation provenance; source reading is not vendor implementation evidence')
 for i,x in enumerate(c):
  scope=x['time_scope'];ptr=f'/claims/{i}'
  node(x['id'],'CLAIM',loc(cp,json_pointer=ptr),scope,statement=x['claim'],verification_status=x['status'],epistemic_kind=x['status'],origin='RESEARCH_SYNTHESIS',prediction=x['prediction'],falsifier=x['falsification'],next_evidence=x['next_evidence'],source_verification=x['source_verification'])
  aids=[];asids=[]
  for j,a in enumerate(x['alternatives']):
   aid=f"A-{x['id']}-{j+1:02d}";aids.append(aid)
   node(aid,'ALTERNATIVE',loc(cp,json_pointer=f'{ptr}/alternatives/{j}'),scope,statement=a,epistemic_kind='HYPOTHESIS',origin='RESEARCH_SYNTHESIS',verification_status='HYPOTHESIS')
   edge(aid,x['id'],'alternative_to',loc(cp,json_pointer=f'{ptr}/alternatives/{j}'),scope,relation_semantics='Candidate mechanism, not a contradiction or supporting ground')
  sid=f"AS-{x['id']}-01";asids.append(sid)
  node(sid,'ASSUMPTION',loc(cp,json_pointer=ptr),scope,statement='No separately enumerated joint assumption register in this legacy claim; scope and test prerequisites remain to be established.',status='UNSPECIFIED_IN_BASELINE',origin='OWN_DESIGN',status_effect='NONE_AUTOMATIC')
  edge(x['id'],sid,'requires',loc(cp,json_pointer=ptr),scope,relation_semantics='Missing prerequisite marker; no fabricated assumption')
  ctx=[];prop=[];rids=[]
  for j,r in enumerate(x['source_relationships']):
   source=si[r['source_id']];rid=r['relation']
   rel='public_lead' if rid=='PUBLIC_LEAD' or rid.startswith('TOPICAL_OTHER') else 'context_only'
   ecl=loc(cp,json_pointer=f'{ptr}/source_relationships/{j}')
   edge(source['id'],x['id'],rel,ecl,scope,original_relation=rid,limit=r['limit'],source_status=source['status'])
   rids.append(edges[-1]['id'])
   for oid in r['observation_ids']:
    xobs=oi[oid]; assert xobs['source_id']==source['id']
    edge(oid,x['id'],'context_only',ecl,scope,original_relation=rid,limit=r['limit'],observation_status=xobs['status'])
    (ctx if xobs['status']=='PUBLISHED_CONTRACT_OBSERVED' else prop).append(oid)
    rids.append(edges[-1]['id'])
  assert sorted(ctx)==sorted(x['related_observation_ids'])
  assert sorted(prop)==sorted(x['proposed_observation_ids'])
  lineage.append(dict(id=x['id'],status=x['status'],locator=loc(cp,json_pointer=ptr),scope=scope,source_ids=x['public_source_ids'],observation_ids=ctx,proposed_observation_ids=prop,alternative_ids=aids,assumption_ids=asids,edge_ids=rids,coverage='CONTEXT_ONLY_OR_PROPOSED_WITH_EXPLICIT_GAP' if ctx or prop else 'PUBLIC_LEADS_WITH_EXPLICIT_GAP',evidence_gap=x['next_evidence'],current_review_status='NOT_REVIEWED_AS_VENDOR_MECHANISM',claim_status_effect='NONE_AUTOMATIC',direct_mechanism_evidence_count=0))
 # Preserve exact unknown section, leads and hypotheses, all separately unresolved.
 txt=(root/up).read_text()
 matches=list(re.finditer(r'^## (U-\d\d) — (.+)$',txt,re.M))
 assert len(matches)==12
 for i,m in enumerate(matches):
  k,title=m.groups();section=txt[m.start():(matches[i+1].start() if i+1<len(matches) else len(txt))]
  line=txt.count('\n',0,m.start())+1
  b=lambda label: re.search(r'^- \*\*'+re.escape(label)+r':\*\* (.+)$',section,re.M).group(1)
  refs=re.findall(r'\[(S-\d+)\]',b('Public research pointers'));alts=[a.strip().rstrip('.') for a in b('Competing hypotheses').split(';')]
  scope='Unresolved inherited architectural question; no verified implementation or temporal deployment scope.'
  disc=b('Discriminator / next evidence')
  l=loc(up,heading=f'{k} — {title}',line=line)
  node(k,'UNKNOWN',l,scope,statement=title,verification_status='UNKNOWN',epistemic_kind='UNKNOWN',origin='RESEARCH_SYNTHESIS',discriminator=disc,resolution=b('Resolution'))
  aids=[]
  for j,a in enumerate(alts):
   aid=f'A-{k}-{j+1:02d}';aids.append(aid)
   node(aid,'ALTERNATIVE',l,scope,statement=a,origin='RESEARCH_SYNTHESIS',epistemic_kind='HYPOTHESIS',verification_status='HYPOTHESIS')
   edge(aid,k,'alternative_to',l,scope,relation_semantics='Competing candidate only')
  sid=f'AS-{k}-01'
  node(sid,'ASSUMPTION',l,scope,statement='Scope, applicability and joint test prerequisites unrecorded; discriminator remains required.',status='UNSPECIFIED_IN_BASELINE',origin='OWN_DESIGN')
  edge(k,sid,'requires',l,scope,relation_semantics='Missing prerequisite marker')
  for ref in refs: edge(ref,k,'public_lead',l,scope,relation_semantics='Related lead, not proof')
  unknown_lineage.append(dict(id=k,status='UNKNOWN',locator=l,source_ids=refs,alternative_ids=aids,assumption_ids=[sid],coverage='PUBLIC_LEADS_WITH_EXPLICIT_GAP',evidence_gap=disc,claim_status_effect='NONE_AUTOMATIC',direct_mechanism_evidence_count=0))
 # Preserve independent design boundaries and source anchors, without converting them into vendor evidence.
 designscope='Independent PALPATINE reference design only; no Palantir implementation proof.'
 node('D-001','DESIGN',loc('architecture/README.md',heading='Индекс архитектуры PALPATINE'),designscope,origin='OWN_DESIGN',statement='Independent reference design index')
 for j,x in enumerate(design['obligations']):
  anchor=x['source'];p=anchor['path'];l=loc(dp,json_pointer=f'/obligations/{j}')
  assert (root/p).read_text().splitlines()[anchor['line']-1]==anchor['text']
  node(x['id'],'DESIGN',l,designscope,origin='OWN_DESIGN',statement=x['normalized'],anchor=loc(p,line=anchor['line'],blob=anchor['blob'],anchor_kind=anchor['anchor_kind']),status=x['status'])
  edge(x['id'],'D-001','scope_member_of',l,designscope,relation_semantics='Own design obligation registration; not vendor evidence')
 byname={Path(x['path']).stem.replace('unified-core-','').replace('-model',''):x for x in manifest['models'] if x['path'].endswith('-model.mjs')}
 assert len(byname)==17
 for i,x in enumerate(replay['results']):
  a=byname[x['name']];assert digest(a['path'])==a['sha256']
  l=loc(rp,json_pointer=f'/results/{i}')
  mid=f'M-{i+1:03d}';scope='Finite local model of independent reference design; no production implementation claim.'
  node(mid,'MODEL',l,scope,origin='MODEL_RESULT',name=x['name'],artifact=loc(a['path'],sha256=a['sha256']),passed=x['pass'])
  edge(mid,'D-001','context_only',l,scope,relation_semantics='Model replay belongs to independent design scope; no evidence transfer to CLAIM nodes')
 # Verify structural graph (all directed edges acyclic; no support or contradictory semantics inferred).
 indeg={n['id']:0 for n in nodes};adj=collections.defaultdict(list)
 for e in edges:adj[e['source']].append(e['target']);indeg[e['target']]+=1
 q=collections.deque(sorted(k for k,v in indeg.items() if not v));visited=0
 while q:
  k=q.popleft();visited+=1
  for x in adj[k]:
   indeg[x]-=1
   if indeg[x]==0:q.append(x)
 assert visited==len(nodes),'cycle'
 degree=collections.Counter()
 for e in edges:degree.update([e['source'],e['target']])
 orphan=[n['id'] for n in nodes if degree[n['id']]==0]
 assert all(x.startswith('S-') for x in orphan)
 policy={'edge_orientation':'subject to object: OBSERVATION derived_from SOURCE; SOURCE/OBSERVATION context_only/public_lead CLAIM; ALTERNATIVE alternative_to CLAIM/UNKNOWN; CLAIM/UNKNOWN requires ASSUMPTION; independent design scope members refer to D-001. This is a typed directed graph, not an evidentiary proof graph.','promotions':'None. Proposed observations remain proposed, reviewed contract records remain scope-bounded. No registered HYPOTHESIS/UNKNOWN has an admitted implementation proof; supports, contradicts and supersedes reserved for reviewed exact relations (no instances).','ownership':'MODEL and DESIGN never seed support for vendor CLAIM. Unspecified assumption nodes are explicit gaps, not assertions.','orphan_policy':'Unlinked SOURCE research leads intentionally retained, never silently deleted.'}
 count={'nodes':dict(sorted(collections.Counter(n['type'] for n in nodes).items())),'edges':dict(sorted(collections.Counter(e['relation'] for e in edges).items())),'node_total':len(nodes),'edge_total':len(edges),'orphan_source_ids':orphan,'orphan_count':len(orphan),'cycles':0}
 graph=dict(schema_version='1.0',baseline_sha=BASE,historical_cutoff=CUT,projection_policy=policy,supported_relation_types=['supports','contradicts','requires','supersedes','derived_from','context_only','public_lead','alternative_to','scope_member_of'],counts=count,nodes=nodes,edges=edges)
 lin=dict(schema_version='1.0',baseline_sha=BASE,historical_cutoff=CUT,claim_count=len(lineage),unknown_count=len(unknown_lineage),claims=lineage,unknowns=unknown_lineage,coverage={'covered_claims':len(lineage),'covered_unknowns':len(unknown_lineage),'covered_by_implementation_proof':0,'explicit_gap_count':len(lineage)+len(unknown_lineage)},caveat='Coverage is traceability or explicit gap; not confirmed architecture coverage.')
 return graph,lin
def main():
 a=argparse.ArgumentParser();a.add_argument('baseline',type=Path);a.add_argument('output',type=Path);p=a.parse_args();g,l=build(p.baseline);p.output.mkdir(parents=True,exist_ok=True)
 for name,d in [('evidence_graph.json',g),('claim_lineage.json',l)]: (p.output/name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(g['counts'],ensure_ascii=False))
if __name__=='__main__':main()
