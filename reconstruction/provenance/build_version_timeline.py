#!/usr/bin/env python3
"""Stage04 public temporal sidecar; no mutation or architecture promotion."""
import argparse,calendar,datetime as dt,hashlib,json,re
from collections import Counter
from pathlib import Path
CUTOFF='2026-08-23'
SHA='b9d3f1125660eb0f8570e920eb0f3aceb5e2f2f6'
SEC={
 'S-125':{'url':'https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/0001321655-26-000011-index.htm','locator':'Filing Detail, Filing Date / Accepted / Period of Report; lines 13–34','period_end':'2025-12-31','filing_date':'2026-02-17','accepted_local':'2026-02-17 06:14:19'},
 'S-126':{'url':'https://www.sec.gov/Archives/edgar/data/1321655/000132165526000041/0001321655-26-000041-index.htm','locator':'Filing Detail, Filing Date / Accepted / Period of Report; lines 13–34','period_end':'2026-06-30','filing_date':'2026-08-04','accepted_local':'2026-08-03 18:06:38'},
}
RECHECK={
 'S-099':{'url':'https://www.palantir.com/docs/foundry/object-backend/overview','locator':'Evolution of the Ontology backend > Object Storage v1 (Phonograph) architecture [Planned deprecation], lines 583–599','date_label':'2026-06-30','event_type':'PLANNED_DEPRECATION','scope':'Current vendor-displayed plan; actual retirement/completion and customer rollout unverified.'},
 'S-107':{'url':'https://www.palantir.com/docs/foundry/ontologies/query-compute-usage','locator':'Ontology Query Compute (2026), lines 575–615','date_label':'2026-01-01','event_type':'DOCUMENTED_POLICY_EFFECTIVE_DATE','scope':'Current vendor-stated compute accounting policy date, not original publication, optimizer launch or deployment proof.'}
}
def bld(root):
 src=json.loads((root/'evidence/source-index.json').read_text())['sources']
 obs=json.loads((root/'evidence/observations.json').read_text())['observations']
 assert len(src)==129 and len(obs)==112
 ss=[];oo=[];events=[]
 def event(x,k,date,note,precision='DAY',extra=None):
  ev={'source_id':x['id'],'kind':k,'date':date,'precision':precision,'url':x['url'],'locator':x['locator'],'root_id':x['independence_root_id'],'scope':note,'retrieval_date':x['date_retrieved'],'technical_deployment_date':None,'claim_status_effect':'NONE_AUTOMATIC'}
  if extra:ev.update(extra)
  events.append(ev)
  return ev
 for x in src:
  sid=x['id'];pv=x['published_or_version'];stat=x['status'];p=x['date_publication']; revision=None;rev_id=None;displayed=None;reported_start=None;reported_end=None;event_dates=[];lastmod=None
  if x['kind']=='PUBLIC_CODE_HISTORY':
   if x.get('commit_sha'):
    revision=pv;rev_id=x['commit_sha']
   else:
    revision=re.search(r'commit date (\S+),',pv).group(1);rev_id=re.search(r'commit ([0-9a-f]{40})',pv).group(1)
   event(x,'PUBLIC_GIT_REVISION',revision,'Time of pinned public artifact only; no release or deployment event established.','TIMESTAMP')
  if x['kind']=='PATENT_DISCLOSURE':
   assert x['priority_date']<=x['filing_date']<=p==x['publication_date']
   event(x,'PATENT_PRIORITY',x['priority_date'],'Bibliographic priority, not public disclosure or deployment.')
   event(x,'PATENT_FILING',x['filing_date'],'Bibliographic filing, not public disclosure or deployment.')
   event(x,'PATENT_PUBLICATION',p,'Publication of a patent document; not evidence of adoption.')
  if isinstance(pv,dict):lastmod=pv.get('response_last_modified')
  # Preserve older reported dates separately from structured canonical pins.
  if stat!='ACCESS_RESTRICTED':
   if re.fullmatch(r'202\d-\d\d-\d\d|201\d-\d\d-\d\d',str(pv)):
    displayed=pv
    kind=('INDEX_REPORTED_COMMUNITY_POST_DATE' if x['kind']=='COMMUNITY_REPORT' else 'INDEX_REPORTED_DOCUMENT_DATE') if x['access_depth']=='INDEXED_EXCERPT' else 'TRANSCRIPT_REPORTED_EVENT_DATE'
    event(x,kind,displayed,'Date recorded in baseline notes; not a new applicability pin. Full original not read if excerpt-only.')
   if sid=='S-010':
    reported_start='2026-02-16';reported_end='2026-02-17'
    event(x,'COMMUNITY_POST_DATE_RANGE',reported_start,'Reported thread dates, not feature launch or incident timing verified.','DAY_RANGE',{'date_end':reported_end})
   if sid=='S-011':
    displayed='2025-09-02';event(x,'SPECIFICATION_VERSION_LABEL',displayed,'Indexed version label, source not relevant to architecture and not fully read.')
   if sid=='S-031':event(x,'REPORT_PERIOD_LABEL','2022-Q1','Business report period label only, not dated architecture disclosure.','QUARTER')
  if sid in SEC:
   e=SEC[sid]; event_dates.append({'date':e['period_end'],'kind':'REPORT_PERIOD_END'})
   event_dates.append({'date':e['filing_date'],'kind':'SEC_FILING_DATE','source_url':e['url'],'locator':e['locator'],'checked_on':'2026-12-27'})
   event(x,'SEC_REPORT_PERIOD_END',e['period_end'],'Financial reporting period boundary, does not date a mechanism.',extra={'metadata_url':e['url'],'metadata_locator':e['locator']})
   event(x,'SEC_FILING_DATE',e['filing_date'],'Independently checked official EDGAR filing metadata; same issuer is not independent technology corroboration.',extra={'metadata_url':e['url'],'metadata_locator':e['locator'],'accepted_display':e['accepted_local'],'accepted_timezone':None,'checked_on':'2026-12-27'})
  if sid in RECHECK:
   e=RECHECK[sid]; event_dates.append({'date':e['date_label'],'kind':e['event_type'],'source_url':e['url'],'locator':e['locator'],'checked_on':'2026-12-27'})
   event(x,e['event_type'],e['date_label'],e['scope'],extra={'metadata_url':e['url'],'metadata_locator':e['locator'],'checked_on':'2026-12-27'})
  row={'source_id':sid,'url':x['url'],'locator':x['locator'],'scope':x['scope'],'source_status':stat,'access_depth':x['access_depth'],'review_status':'AS_IN_PUBLISHED_BASELINE','historical_relation':x['historical_relation'],'date_publication':p,'revision_at':revision,'revision_id':rev_id,'patent_priority_date':x.get('priority_date'),'patent_filing_date':x.get('filing_date'),'reported_date_label':displayed,'reported_date_range':{'from':reported_start,'to':reported_end} if reported_start else None,'reported_event_dates':event_dates,'http_last_modified_metadata':lastmod,'retrieved_at':x['retrieved_at'],'retrieved_date':x['date_retrieved'],'valid_from':x['valid_from'],'valid_to':x['valid_to'],'technical_deployment_date':None,'first_feature_introduction_date':None,'claim_status_effect':'NONE_AUTOMATIC'}
  assert dt.datetime.fromisoformat(x['retrieved_at'].replace('Z','+00:00')).date().isoformat()==x['date_retrieved']
  ss.append(row)
 by={x['id']:x for x in src};tm={x['source_id']:x for x in ss}
 for o in obs:
  s=by[o['source_id']];row=tm[o['source_id']]
  for ak,bk in [('historical_relation','historical_relation'),('published_or_version','published_or_version'),('date_publication','date_publication'),('valid_from','valid_from'),('valid_to','valid_to'),('retrieved_date','date_retrieved')]:
   if ak in o:assert o[ak]==s[bk],(o['id'],ak)
  oo.append({'observation_id':o['id'],'source_id':o['source_id'],'review_state':o['status'],'locator':o['section'],'historical_relation':s['historical_relation'],'temporal_basis':'SOURCE_JOIN_WITH_EXPLICIT_FIELDS_CHECKED' if 'historical_relation' in o else 'LEGACY_SOURCE_JOIN','date_publication':row['date_publication'],'revision_at':row['revision_at'],'retrieved_date':o['retrieved_date'],'valid_from':row['valid_from'],'valid_to':row['valid_to'],'technical_deployment_date':None})
 counts={'sources':len(ss),'observations':len(oo),'baseline_historical_pins':sum(x['historical_relation'].startswith('PRE_') for x in ss),'public_git_revision_dates':sum(bool(x['revision_at']) for x in ss),'patent_publication_dates':sum(bool(x['date_publication']) for x in ss),'baseline_unpinned':sum(x['historical_relation'].startswith('NOT_') for x in ss),'non_null_applicability':sum(bool(x['valid_from'] or x['valid_to']) for x in ss),'http_last_modified_headers':sum(bool(x['http_last_modified_metadata']) for x in ss),'observation_temporal_consistency':len(oo),'legacy_observation_source_joins':sum(x['temporal_basis']=='LEGACY_SOURCE_JOIN' for x in oo),'supplemental_metadata_checks':4}
 events.sort(key=lambda e:(e['date'],e['source_id'],e['kind']))
 assert counts['baseline_historical_pins']==35 and counts['public_git_revision_dates']==19 and counts['patent_publication_dates']==16 and counts['non_null_applicability']==0
 assert all(e['date'][:10]<=CUTOFF for e in events if e['kind'] in {'PUBLIC_GIT_REVISION','PATENT_PUBLICATION'})
 return {'schema_version':'PALPATINE_TEMPORAL_SIDECAR_1','baseline_sha':SHA,'historical_cutoff':CUTOFF,'observation_retrieval_date':'2026-12-27','counts':counts,'sources':ss,'observations':oo,'events':events,'limitations':['Dates of records, publications, current policy assertions and retrievals are different axes. No technical introduction/deployment dates have been established.','Baseline admission states unchanged; SEC and live policy rereads are supplemental temporal metadata only.','Restricted sources retain pointer metadata; no contents admitted.','No independent replay of observed vendor behavior.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('output',type=Path);a=p.parse_args();d=bld(a.baseline);a.output.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print(json.dumps(d['counts'],ensure_ascii=False))
