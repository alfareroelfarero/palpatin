#!/usr/bin/env python3
"""Check temporal and claim-history projections against immutable local records."""
import argparse,collections,json,re
from pathlib import Path
from validate_graph import read,require,BASE,CUT,mapping
def validate(root,work):
 S=mapping(read(root,'evidence/source-index.json')['sources']);O=mapping(read(root,'evidence/observations.json')['observations']);C=mapping(read(root,'reconstruction/CLAIMS.json')['claims'])
 h=read(work,'historical_timeline.json');v=read(work,'version_timeline.json');history=read(work,'claim_history.json')
 require(h['baseline_sha']==v['baseline_sha']==history['baseline_sha']==BASE,'history baseline mismatch')
 require(h['historical_cutoff']==v['historical_cutoff']==CUT,'timeline cutoff mismatch')
 sv={x['source_id']:x for x in v['sources']};ov={x['observation_id']:x for x in v['observations']}
 require(len(sv)==len(v['sources'])==len(S) and set(sv)==set(S),'source date coverage')
 require(len(ov)==len(v['observations'])==len(O) and set(ov)==set(O),'observation date coverage')
 for id,x in S.items():
  t=sv[id]
  require((t['url'],t['locator'],t['historical_relation'],t['date_publication'],t['retrieved_at'],t['retrieved_date'],t['valid_from'],t['valid_to'])==(x['url'],x['locator'],x['historical_relation'],x['date_publication'],x['retrieved_at'],x['date_retrieved'],x['valid_from'],x['valid_to']),'source temporal drift')
  require(t['technical_deployment_date'] is None and t['first_feature_introduction_date'] is None and t['claim_status_effect']=='NONE_AUTOMATIC','unsupported implementation date')
 for id,x in O.items():
  t=ov[id];s=S[x['source_id']]
  require((t['source_id'],t['review_state'],t['retrieved_date'],t['historical_relation'],t['date_publication'],t['valid_from'],t['valid_to'])==(x['source_id'],x['status'],x['retrieved_date'],s['historical_relation'],s['date_publication'],s['valid_from'],s['valid_to']),'observation timeline drift')
 for e in v['events']:
  s=S[e['source_id']]
  require(e['url']==s['url'] and e['locator']==s['locator'] and e['retrieval_date']==s['date_retrieved'],'version event locator drift')
  require(e['technical_deployment_date'] is None and e['claim_status_effect']=='NONE_AUTOMATIC','version event deployment claim')
  if e['kind']=='PUBLIC_GIT_REVISION':require(e['date'][:10]<=CUT and s['historical_relation']=='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION','wrong revision cutoff')
  if e['kind']=='PATENT_PUBLICATION':require(e['date']==s['date_publication'] and e['date']<=CUT,'wrong patent date')
 ns=mapping(h['new_sources']);he=mapping(h['events']);require(not set(ns)&set(S),'duplicate timeline source IDs')
 for e in he.values():
  require(e['source_id'] in set(S)|set(ns) and set(e['source_ids'])<=set(S)|set(ns),'event source missing')
  require(e['locator'] and e['scope'] and e['limitations'] and e['claim_status_effect']=='NONE_AUTOMATIC','event scope missing/promotion')
  require(e['valid_from'] is None and e['valid_to'] is None,'unwitnessed historical applicability interval')
  require(set(e['contextual_claim_ids'])<=set(C),'event claim missing')
  if e['event_type']=='LIVE_SOURCE_OBSERVATION':require(e['event_date'] is None and e['publication_date'] is None,'live doc backdated')
  if e['source_id'] in ns:require(ns[e['source_id']]['review_state']=='PROPOSED_HISTORICAL_SOURCE','new source review fabricated')
 for u in h['uncertainties']:require(set(u['event_ids'])<=set(he) and set(u['source_ids'])<=set(S)|set(ns) and u['alternatives'] and u['discriminator'],'historical competing scope incomplete')
 commits=history['commits'];require(len(commits)==6 and commits[-1]['sha']==BASE,'commit history pin')
 for i,x in enumerate(commits):require(x['parents']==([commits[i-1]['sha']] if i else []),'commit parent discontinuity')
 hh=mapping(history['claims']);require(set(hh)==set(C),'claim history coverage')
 observed=[x for x in commits if x['registry_state']=='RETRIEVED']
 for id,x in hh.items():
  events=x['events'];require([e['commit'] for e in events]==[a['sha'] for a in observed],'claim history snapshot sequence')
  for i,e in enumerate(events):
   require(e['previous_commit']==(events[i-1]['commit'] if i else None) and e['recorded_at']==observed[i]['date'] and not e['review_event'],'claim history chain or review fabricated')
  require(all(e['status']==C[id]['status'] for e in events),'claim history status drift')
 return {'status':'PASS','baseline_sha':BASE,'sources':len(sv),'observations':len(ov),'version_events':len(v['events']),'historical_sources_proposed':len(ns),'historical_events':len(he),'competing_timelines':len(h['uncertainties']),'claim_history_snapshots':sum(len(x['events']) for x in hh.values()),'public_commit_chain':len(commits),'scope':'Local temporal projection integrity; external date and historical deployment truth not certified'}
def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('directory',type=Path);a=p.parse_args();print(json.dumps(validate(a.baseline,a.directory),ensure_ascii=False))
if __name__=='__main__':main()
