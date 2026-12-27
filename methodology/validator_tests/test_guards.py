#!/usr/bin/env python3
"""Synthetic controls; no vendor deployment tests or empirical claims."""
import argparse,copy,json
from pathlib import Path
from migrate import build,sha,scope,CUTOFF
from validate import validate,event_hash,ROOT
from jsonschema import ValidationError
from validate import GuardError

def new_bundle(base):
 b=copy.deepcopy(base); sc=scope('PUBLIC_ARTIFACT','Synthetic civil documentation assertion','2026-12-27','LIVE_RETRIEVAL','DISCLOSURE','ARTIFACT_SPECIFIC');sc.update(product='Toy inventory',version='v1',environment='fixture')
 temporal=dict(published_date='2026-12-27',retrieved_date='2026-12-27',retrieved_at='2026-12-27T00:00:00Z',published_or_version='synthetic fixture v1',historical_relation='NOT_PINNED_TO_HISTORICAL_CUTOFF',valid_from=None,valid_to=None)
 for i in range(2):
  sid=f'S-{130+i:03d}';oid=f'O-{113+i:03d}';root=f'TOY-ROOT-{i+1}';legacy={'synthetic':True};s=dict(id=sid,url=f'https://fixture{i+1}.invalid/doc',access_status='READ_RELEVANT',access_depth='SOURCE_READ',publication_scope='PUBLIC_METADATA_AND_PARAPHRASE',legacy_verification='RETRIEVED_SYNTHETIC',locator='Synthetic paragraph A',root_id=root,artifact_root_id=f'ART-{i+1}',publisher=f'Synthetic author {i+1}',body_sha256=None,scope=sc['description'],temporal=copy.deepcopy(temporal),legacy_record=legacy,legacy_sha256=sha(legacy));b['sources'].append(s)
  o=dict(id=oid,source_id=sid,epistemic_kind='FACT',origin='ILLUSTRATIVE',review_state='PROPOSED_SOURCE_OBSERVATION',statement='Synthetic documentation states stock is counted by unit.',locator='Synthetic paragraph A',limit='Only toy artifact; no external implementation',scope=copy.deepcopy(sc),temporal=copy.deepcopy(temporal),root_id=root,publication_scope='PUBLIC_METADATA_AND_PARAPHRASE',legacy_record=legacy,legacy_sha256=sha(legacy));b['observations'].append(o)
  ev=dict(event_id=f'V-{i+1:03d}',observation_id=oid,previous_event_id=None,action='ADMIT',recorded_at='2026-12-27T01:00:00Z',reviewer='synthetic reviewer',reason='Toy source reviewed for fixture only',source_id=sid,scope=copy.deepcopy(sc),locator=o['locator']);ev['event_sha256']=event_hash(ev);b['observation_reviews'].append(ev)
 legacy={'synthetic':True};c=dict(id='C-025',epistemic_kind='HYPOTHESIS',origin='ILLUSTRATIVE',verification_status='HYPOTHESIS',review_state='NOT_REVIEWED',supersedes_claim_id=None,revision_reason=None,statement='Synthetic public document states stock is counted by unit.',scope=copy.deepcopy(sc),alternatives=['No unit count','Count by batch'],prediction='Synthetic paragraph reports unit counting',falsifier='Synthetic paragraph reports only batch counting',next_evidence='Review toy records',related_observation_ids=[],proposed_observation_ids=['O-113','O-114'],public_source_ids=['S-130','S-131'],claim_status_effect='NONE_AUTOMATIC',legacy_record=legacy,legacy_sha256=sha(legacy));b['claims'].append(c)
 return b

def add_event(b,target='CONFIRMED',edges=None,event_type='EVIDENCE_ADMITTED',from_status='HYPOTHESIS',from_kind='HYPOTHESIS',to_kind=None,prior=None,reason='Synthetic scope-matched review'):
 rules=json.load(open(ROOT/'claim_transition_rules.json')); c=b['claims'][-1];e=dict(event_id=f'R-{len(b["claim_reviews"])+1:03d}',claim_id=c['id'],previous_event_id=prior['event_id'] if prior else None,from_status=from_status,to_status=target,from_kind=from_kind,to_kind=to_kind or ('FACT' if target=='CONFIRMED' else ('UNKNOWN' if target=='UNKNOWN' else 'HYPOTHESIS')),event_type=event_type,recorded_at='2026-12-27T02:00:00Z',reviewer='synthetic reviewer',reason=reason,scope=copy.deepcopy(c['scope']),evidence_edges=edges if edges is not None else [edge('O-113')],independence_witnesses=[dict(roots=['TOY-ROOT-1','TOY-ROOT-2'],rationale='Distinct simulated authors; no shared lineage in fixture',dependency_checked=True)] if target=='CORROBORATED' else [],witnesses=rules['statuses'][target]['required_witnesses'],surviving_alternatives=c['alternatives'],prior_conflict_disposition=None,previous_event_sha256=prior['event_sha256'] if prior else None);e['event_sha256']=event_hash(e);b['claim_reviews'].append(e);return e

def edge(oid,relation='SUPPORT',entailment='EXACT',deps=None):return dict(observation_id=oid,relation=relation,entailment=entailment,rationale='Synthetic predicate inspected; no external verification',assumptions=[],depends_on_claim_ids=deps or [])
def rehash(x):x['event_sha256']=event_hash(x)
def run_negative(name,b,expected,results,baseline=None,previous=None):
 try:validate(b,baseline,previous)
 except (GuardError,ValidationError) as e:
  if expected not in str(e):raise AssertionError(f'{name}: wrong reason: {e}') from e
  results.append(dict(case=name,status='PASS',rejected=True,expected=expected,observed=str(e).split('\n')[0][:140]))
 else:raise AssertionError(name+' accepted invalid case')
def run_positive(name,b,results,baseline=None,previous=None):
 r=validate(b,baseline,previous);results.append(dict(case=name,status='PASS',rejected=False,current_statuses=r['current_statuses']))

def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('output',type=Path);args=p.parse_args();base=build(args.baseline);r=[]
 run_positive('migration preserved original records',base,r,args.baseline)
 a=new_bundle(base);add_event(a);run_positive('exact factual review admission',a,r,args.baseline)
 b=new_bundle(base);add_event(b,target='CORROBORATED',edges=[edge('O-113'),edge('O-114','SUPPORT','DISCRIMINATING')]);run_positive('two distinct roots plus explicit independence witness',b,r,args.baseline)
 c=new_bundle(base);add_event(c,target='INFERRED',edges=[edge('O-113','SUPPORT','DISCRIMINATING')]);run_positive('scope-matched discriminating observation',c,r,args.baseline)
 c=new_bundle(base);add_event(c,target='REFUTED',edges=[edge('O-113','CONTRADICT','EXACT')]);run_positive('exact scoped counterexample',c,r,args.baseline)
 c=new_bundle(base);add_event(c,target='CONTESTED',edges=[edge('O-113'),edge('O-114','CONTRADICT')]);run_positive('active conflict remains contested',c,r,args.baseline)
 c=new_bundle(base);add_event(c,target='UNKNOWN',edges=[]);run_positive('reassessed unknown with no discriminator',c,r,args.baseline)
 c=new_bundle(base);add_event(c,event_type='INITIAL_REVIEW',from_status=None,from_kind=None);run_positive('initial review of newly registered proposition',c,r,args.baseline)
 c=copy.deepcopy(base);c['claims']=c['claims'];add_event(c,event_type='INITIAL_REVIEW',from_status=None,from_kind=None,edges=[]);run_negative('initial review erases migrated historical status',c,'initial review cannot overwrite',r,args.baseline)
 c=new_bundle(base);add_event(c,edges=[]);run_negative('unsupported promotion',c,'unsupported promotion',r,args.baseline)
 c=new_bundle(base);add_event(c);c['observation_reviews']=[];run_negative('proposed observation not admitted',c,'not admitted',r,args.baseline)
 c=new_bundle(base);add_event(c,target='CORROBORATED',edges=[edge('O-113'),edge('O-114')]);c['sources'][-1]['root_id']='TOY-ROOT-1';c['observations'][-1]['root_id']='TOY-ROOT-1';run_negative('dependent roots counted twice',c,'dependent roots',r,args.baseline)
 c=new_bundle(base);e=add_event(c,target='CORROBORATED',edges=[edge('O-113'),edge('O-114')]);c['sources'][-1]['root_id']='TOY-PROVISIONAL';c['observations'][-1]['root_id']='TOY-PROVISIONAL';e['independence_witnesses'][0]['roots']=['TOY-ROOT-1','TOY-PROVISIONAL'];rehash(e);run_negative('provisional root improperly credited',c,'dependent roots',r,args.baseline)
 c=new_bundle(base);c['observations'][-1]['temporal']['retrieved_date']='2026-08-23';run_negative('observation temporal metadata conflicts with source record',c,'observation/source temporal provenance mismatch',r,args.baseline)
 c=new_bundle(base);c['observations'][-1]['scope']['as_of']='2026-08-23';run_negative('live scope date fabricated',c,'live scope date not retrieval date',r,args.baseline)
 c=new_bundle(base);add_event(c,edges=[edge('O-113',deps=['C-025'])]);run_negative('circular self-support',c,'claim-derived assertion',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claims'][-1]['scope']['time_basis']='HISTORICAL_CUTOFF';c['claims'][-1]['scope']['as_of']=CUTOFF;e=c['claim_reviews'][-1];e['scope']=copy.deepcopy(c['claims'][-1]['scope']);rehash(e);run_negative('live docs backdated to historical deployment',c,'scope/time mismatch',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claims'][-1]['scope']['level']='DEPLOYMENT';c['claims'][-1]['scope']['modality']='ACTUAL';e=c['claim_reviews'][-1];e['scope']=copy.deepcopy(c['claims'][-1]['scope']);rehash(e);run_negative('public disclosure promoted to deployment',c,'scope/time mismatch',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claims'][-1]['scope']['quantifier']='UNIVERSAL';e=c['claim_reviews'][-1];e['scope']=copy.deepcopy(c['claims'][-1]['scope']);rehash(e);run_negative('artifact claim generalized universally',c,'scope/time mismatch',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claims'][-1]['scope']['version']='v2';e=c['claim_reviews'][-1];e['scope']=copy.deepcopy(c['claims'][-1]['scope']);rehash(e);run_negative('different version exact entailment',c,'scope/time mismatch',r,args.baseline)
 c=copy.deepcopy(base);c['private_corpus_included']=True;run_negative('private material flag',c,'False was expected',r)
 c=new_bundle(base);c['sources'][-1].update(access_depth='INDEXED_EXCERPT',legacy_verification='RETRIEVED_2026-12-27');run_negative('source access type conflation',c,'source-status conflation',r,args.baseline)
 c=new_bundle(base);c['claims'][-1]['related_observation_ids']=['O-113'];run_negative('proposed observation conflated with reviewed',c,'source-status conflation',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claims'][-1]['origin']='RESEARCH_SYNTHESIS';run_negative('own/synthetic result used as vendor evidence',c,'self/model/design origin',r,args.baseline)
 c=new_bundle(base);add_event(c,edges=[edge('O-113'),edge('O-114','CONTRADICT')]);run_negative('live conflict silently confirmed',c,'material conflict first',r,args.baseline)
 c=new_bundle(base);add_event(c);prev=copy.deepcopy(c);c['claim_reviews'].clear();run_negative('prior review erased',c,'append-only prefix violation',r,args.baseline,prev)
 c=new_bundle(base);add_event(c);o=c['observations'][-2];ev=dict(event_id='V-003',observation_id=o['id'],previous_event_id='V-001',action='WITHDRAW',recorded_at='2026-12-27T03:00:00Z',reviewer='fixture reviewer',reason='Withdraw synthetic evidence',source_id=o['source_id'],scope=o['scope'],locator=o['locator']);rehash(ev);c['observation_reviews'].append(ev);run_negative('withdrawal leaves stale strong status',c,'stale status after evidence withdrawal',r,args.baseline)
 c=new_bundle(base);c['claims'][-1].update(supersedes_claim_id='C-001',revision_reason='Synthetic new bounded proposition; no evidence transfer');run_positive('linked new scope revision preserves prior claim',c,r,args.baseline)
 c=new_bundle(base);c['claims'][-1].update(supersedes_claim_id='C-025',revision_reason='self revision');run_negative('cyclic claim revision',c,'revision parent must be an earlier claim',r,args.baseline)
 c=copy.deepcopy(base);c['claims'][0]['statement']+=' tampered';run_negative('legacy claim changed',c,'migration baseline changed',r,args.baseline)
 c=new_bundle(base);add_event(c);c['claim_reviews'][0]['reason']='tampered after hash';run_negative('review event hash tampering',c,'review event digest',r,args.baseline)
 out=dict(status='PASS',cases=len(r),positive=sum(not x['rejected'] for x in r),negative=sum(x['rejected'] for x in r),results=r,limit='Synthetic controls only; no real user, deployment, external source truth or actual independence tested.');args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='results'}))
if __name__=='__main__':main()
