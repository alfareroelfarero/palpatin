#!/usr/bin/env python3
"""EWTAR shape + conservative structural/semantic review guard; not an authority on truth."""
import argparse,json,re
from datetime import datetime
from itertools import combinations
from pathlib import Path
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator,FormatChecker
from migrate import sha,build
ROOT=Path(__file__).resolve().parents[1]
DIRECT={'SOURCE_READ','PUBLIC_CONNECTOR','SOURCE_READ_RENDERED'}
ACTIVE={'SUPPORT','CONTRADICT','REPORTED_CONFLICT'}
STRONG={'INFERRED','CORROBORATED','CONFIRMED','CONTESTED','REFUTED'}
NON_VENDOR={'RESEARCH_SYNTHESIS','OWN_DESIGN','MODEL_RESULT','ILLUSTRATIVE'}
class GuardError(ValueError): pass
def check(x,m):
 if not x: raise GuardError(m)
def keyed(rows):
 d={x['id']:x for x in rows};check(len(d)==len(rows),'duplicate record ID');return d
def utc(x):
 d=datetime.fromisoformat(x.replace('Z','+00:00'));check(d.utcoffset() is not None and d.utcoffset().total_seconds()==0,'non-UTC review timestamp');return d
def scope_ok(claim,obs,source):
 c=claim['scope'];o=obs['scope'];t=obs['temporal']
 # A positive assertion needs exact structured scope; null means lack of information, not wildcard.
 if any(c[k] is None or o[k] is None for k in ('product','version','environment','as_of')):return False
 if any(c[k]=='UNKNOWN' or o[k]=='UNKNOWN' for k in ('level','modality','quantifier')):return False
 if any(c[k]!=o[k] for k in ('level','modality','quantifier','product','version','environment')):return False
 if c['time_basis']=='HISTORICAL_CUTOFF':
  # Historical implementation requires explicit interval proof; publication/retrieval dates never imply adoption.
  if t['historical_relation']!='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION' or not t['valid_from'] or not t['valid_to']:return False
  if source['temporal']['historical_relation']!='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION':return False
  return t['valid_from']<=c['as_of']<=t['valid_to'] and o['valid_from']==t['valid_from'] and o['valid_to']==t['valid_to']
 if c['as_of']==o['as_of'] and c['time_basis']==o['time_basis']:return True
 return bool(o['valid_from'] and o['valid_to'] and o['valid_from']<=c['as_of']<=o['valid_to'] and t['valid_from']==o['valid_from'] and t['valid_to']==o['valid_to'])
def admissible(source,obs):
 return source['access_status']=='READ_RELEVANT' and source['access_depth'] in DIRECT and source['publication_scope']=='PUBLIC_METADATA_AND_PARAPHRASE' and bool(obs['locator'] and obs['limit']) and obs['root_id']==source['root_id']
def event_hash(e):return sha({k:v for k,v in e.items() if k!='event_sha256'})
def cycle(graph):
 visiting=set();done=set()
 def visit(x):
  if x in visiting:return True
  if x in done:return False
  visiting.add(x)
  if any(visit(y) for y in graph.get(x,())):return True
  visiting.remove(x);done.add(x);return False
 return any(visit(x) for x in graph)
def validate(bundle,baseline=None,previous=None):
 schema=json.load(open(ROOT/'epistemic_schema.json'));rules=json.load(open(ROOT/'claim_transition_rules.json'))
 Draft202012Validator.check_schema(schema);Draft202012Validator(schema,format_checker=FormatChecker()).validate(bundle)
 if baseline is not None:
  old=build(baseline)
  for k in ('baseline','sources','observations','claims'):
   # Existing input records must survive unchanged; new future rows append, no reclassification in place.
   check(bundle[k]==old[k] if k=='baseline' else bundle[k][:len(old[k])]==old[k],'migration baseline changed: '+k)
  check(all(o['review_state']=='PROPOSED_SOURCE_OBSERVATION' for o in bundle['observations'][len(old['observations']):]),'new observation must enter as proposed')
 if previous is not None:
  check(bundle['baseline']==previous['baseline'],'baseline changed across snapshots')
  for k in ('sources','observations','claims','claim_reviews','observation_reviews'):
   check(bundle[k][:len(previous[k])]==previous[k],'append-only prefix violation: '+k)
 sources=keyed(bundle['sources']); obs=keyed(bundle['observations']); claims=keyed(bundle['claims'])
 for x in (*sources.values(),*obs.values(),*claims.values()):check(sha(x['legacy_record'])==x['legacy_sha256'],'legacy digest mismatch')
 check(len({s['url'] for s in sources.values()})==len(sources),'duplicate source URL')
 for s in sources.values():
  u=urlsplit(s['url']);check(u.scheme=='https' and u.hostname and not u.username and not u.password,'unsafe public source locator')
  if s['access_depth'] in {'INDEXED_EXCERPT','RESTRICTED'}:check(s['legacy_verification']=='NOT_REVERIFIED','source-status conflation')
  t=s['temporal'];check(not (t['valid_from'] and t['valid_to']) or t['valid_from']<=t['valid_to'],'source validity interval inverted')
  if s['publication_scope']=='EXCLUDE_SUBSTANTIVE_CONTENT':check(s['legacy_record'].get('summary') is None and s['body_sha256'] is None,'restricted substantive content')
 for o in obs.values():
  check(o['source_id'] in sources,'dangling observation source');s=sources[o['source_id']]
  check(o['root_id']==s['root_id'],'root mismatch')
  check(o['temporal']==s['temporal'],'observation/source temporal provenance mismatch')
  t=o['temporal'];sc=o['scope'];check(sc['valid_from']==t['valid_from'] and sc['valid_to']==t['valid_to'],'scope validity not sourced')
  if sc['time_basis']=='LIVE_RETRIEVAL':check(sc['as_of']==t['retrieved_date'],'live scope date not retrieval date')
  if sc['time_basis']=='HISTORICAL_PIN':check(t['historical_relation']=='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION' and sc['as_of']==t['published_date'],'historical scope date not pinned publication date')
  check(admissible(s,o),'observation source restricted/excerpt/unread')
 earlier_claim_ids=set()
 for c in claims.values():
  parent=c['supersedes_claim_id'];check(parent is None or parent in earlier_claim_ids,'revision parent must be an earlier claim')
  check((parent is None and c['revision_reason'] is None) or (parent is not None and bool(c['revision_reason'])),'missing/unexpected revision reason')
  earlier_claim_ids.add(c['id'])
  check(set(c['public_source_ids'])<=sources.keys(),'dangling claim source')
  check(set(c['related_observation_ids']+c['proposed_observation_ids'])<=obs.keys(),'dangling claim observation')
  check(c['epistemic_kind']!='FACT' or c['verification_status']=='CONFIRMED','FACT claim without direct confirmed assessment')
  check(c['verification_status'] not in STRONG,'new strong assessment must be represented by append-only review event')
  for oid in c['related_observation_ids']:check(obs[oid]['review_state']=='PUBLISHED_CONTRACT_OBSERVED','source-status conflation: proposed observation falsely reviewed')
  for oid in c['proposed_observation_ids']:check(obs[oid]['review_state']=='PROPOSED_SOURCE_OBSERVATION','proposed relation mismatch')
 # Admission timeline: reviewed baseline observations eligible only as source-scoped records.
 seen=set();ob_events={};ob_last={};ob_active={o['id']:o['review_state']=='PUBLISHED_CONTRACT_OBSERVED' for o in obs.values()};ob_time={}
 for e in bundle['observation_reviews']:
  check(e['event_id'] not in seen,'duplicate review event');seen.add(e['event_id']);now=utc(e['recorded_at']);check(e['event_sha256']==event_hash(e),'review event digest')
  oid=e['observation_id'];check(oid in obs,'unknown observation review');o=obs[oid];check(e['previous_event_id']==ob_last.get(oid),'observation review chain');check(oid not in ob_time or now>=ob_time[oid],'review time went backwards')
  check(e['source_id']==o['source_id'] and e['scope']==o['scope'] and e['locator']==o['locator'],'observation review scope/locator mismatch')
  if o['temporal']['retrieved_date']:check(now.date().isoformat()>=o['temporal']['retrieved_date'],'observation review predates retrieval')
  if e['action']=='ADMIT':check(not ob_active[oid] and admissible(sources[o['source_id']],o),'invalid observation admission');ob_active[oid]=True
  elif e['action']=='WITHDRAW':check(ob_active[oid],'withdrawal of unavailable observation');ob_active[oid]=False
  else:check(not ob_active[oid],'reopen active observation');ob_active[oid]=False
  ob_last[oid]=e['event_id'];ob_time[oid]=now;ob_events.setdefault(oid,[]).append((now,ob_active[oid]))
 def active_at(oid,when):
  active=obs[oid]['review_state']=='PUBLISHED_CONTRACT_OBSERVED';
  for t,a in ob_events.get(oid,[]):
   if t<=when:active=a
  return active
 status={k:v['verification_status'] for k,v in claims.items()};kind={k:v['epistemic_kind'] for k,v in claims.items()};last={};last_hash={};last_time={};graph={};active_edges={}
 transitions={(r['from'],r['to']):r for r in rules['allowed_transitions']}
 for e in bundle['claim_reviews']:
  now=utc(e['recorded_at']);cid=e['claim_id'];check(cid in claims,'unknown claim review');c=claims[cid]
  check(e['event_id'] not in seen,'duplicate review event');seen.add(e['event_id']);check(e['event_sha256']==event_hash(e),'review event digest')
  check(e['previous_event_id']==last.get(cid) and e['previous_event_sha256']==last_hash.get(cid),'claim review chain');check(cid not in last_time or now>=last_time[cid],'review time went backwards')
  check(e['scope']==c['scope'],'claim scope changed; new linked revision required')
  if e['event_type']=='INITIAL_REVIEW':
   check(cid not in last and e['from_status'] is None and e['from_kind'] is None and c['legacy_record'].get('status') is None,'initial review cannot overwrite migrated status or prior review')
   rule={'additional_guards':[]}
  else:
   check(e['from_status']==status[cid] and e['from_kind']==kind[cid],'review previous status/kind mismatch')
   rule=transitions.get((e['from_status'],e['to_status']));check(rule and e['event_type'] in rule['allowed_events'],'forbidden transition/event')
  witnesses=set(e['witnesses']); target=e['to_status'];guards=rules['statuses'][target]
  check(set(guards['required_witnesses'])<=witnesses and not(set(guards['forbidden_witnesses'])&witnesses),'missing/forbidden transition witnesses')
  if rule.get('additional_guards'):check(bool(e['prior_conflict_disposition']),'prior conflict/refutation disposition missing')
  if e['to_kind']=='FACT':check(target=='CONFIRMED','FACT claim without direct confirmed assessment')
  if e['to_kind']=='UNKNOWN':check(target=='UNKNOWN','UNKNOWN kind with non-UNKNOWN verification')
  if target=='UNKNOWN':check(e['to_kind']=='UNKNOWN','UNKNOWN verification must preserve unresolved kind')
  if target=='HYPOTHESIS':check(e['to_kind']=='HYPOTHESIS','HYPOTHESIS verification must preserve candidate kind')
  positive=[];negative=[];reports=[];deps=set();seen_edges=set()
  for edge in e['evidence_edges']:
   oid=edge['observation_id'];check(oid in obs,'unknown evidence edge');o=obs[oid];s=sources[o['source_id']]
   check((oid,edge['relation']) not in seen_edges,'duplicate evidence edge');seen_edges.add((oid,edge['relation']))
   check(set(edge['depends_on_claim_ids'])<=claims.keys(),'unknown dependent claim')
   if edge['relation'] not in ACTIVE:continue
   check(active_at(oid,now) and admissible(s,o),'proposed/excerpt/restricted evidence not admitted')
   if o['temporal']['retrieved_date']:check(now.date().isoformat()>=o['temporal']['retrieved_date'],'claim review predates retrieval')
   check(scope_ok(c,o,s),'scope/time mismatch')
   if c['origin'] in {'VENDOR_PUBLIC','PUBLIC_SOURCE','RESEARCH_SYNTHESIS'}:
    check(o['origin'] not in NON_VENDOR,'self/model/design origin used as outside evidence')
   elif c['origin'] in {'OWN_DESIGN','MODEL_RESULT'}:check(o['origin'] in {'OWN_DESIGN','MODEL_RESULT'},'design/model claim source origin mismatch')
   # A claim-derived chain is never a primary seed; no arbitrary claim self-support.
   deps.update(edge['depends_on_claim_ids']);check(not edge['depends_on_claim_ids'],'claim-derived assertion used as primary evidence')
   if edge['relation']=='SUPPORT':positive.append((o,edge))
   elif edge['relation']=='CONTRADICT':negative.append((o,edge))
   else:reports.append((o,edge))
  graph[cid]=deps;check(not cycle(graph),'circular claim support')
  if target=='UNKNOWN':check(not positive and not negative and not reports,'UNKNOWN with active discriminator')
  if target in {'HYPOTHESIS','INFERRED'}:check(len(c['alternatives'])>=2 and c['prediction'] and c['falsifier'],'missing alternatives/prediction/falsifier')
  if target in {'INFERRED','CORROBORATED'}:check(any(edge['entailment'] in {'DISCRIMINATING','EXACT'} for _,edge in positive),'no discriminating support')
  if target=='CONFIRMED':check(any(edge['entailment']=='EXACT' and o['epistemic_kind']=='FACT' for o,edge in positive),'unsupported promotion: no exact direct FACT support')
  if target=='REFUTED':check(any(edge['entailment']=='EXACT' for _,edge in negative) and not positive and not reports,'no exact scoped counterexample or live conflict')
  if target=='CONTESTED':check(positive and (negative or reports),'material conflict witnesses lack active evidence')
  if positive and (negative or reports):check(target=='CONTESTED','material conflict first')
  if target=='CORROBORATED':
   roots={o['root_id'] for o,_ in positive if not any(flag in o['root_id'].upper() for flag in ('UNRESOLVED','PROVISIONAL','UNKNOWN'))}
   check(len(roots)>=2,'dependent roots: fewer than two known roots')
   check(any(set(w['roots'])<=roots and len(set(w['roots']))==2 and w['dependency_checked'] for w in e['independence_witnesses']),'missing independent-root witness')
  status[cid]=target;kind[cid]=e['to_kind'];last[cid]=e['event_id'];last_hash[cid]=e['event_sha256'];last_time[cid]=now;active_edges[cid]=e['evidence_edges']
 # No strong state is carried across withdrawn supporting observations without a review.
 for cid,edges in active_edges.items():
  if status[cid] in STRONG:
   check(all(ob_active[e['observation_id']] for e in edges if e['relation'] in ACTIVE),'stale status after evidence withdrawal; recompute')
 return {'sources':len(sources),'observations':len(obs),'claims':len(claims),'observation_reviews':len(bundle['observation_reviews']),'claim_reviews':len(bundle['claim_reviews']),'current_statuses':{s:sum(x==s for x in status.values()) for s in rules['statuses']},'scope':'shape, preservation, traceability and conservative guards only; external truth not certified'}
def main():
 p=argparse.ArgumentParser();p.add_argument('bundle',type=Path);p.add_argument('--baseline',type=Path);p.add_argument('--previous',type=Path);a=p.parse_args();b=json.load(open(a.bundle));prev=json.load(open(a.previous)) if a.previous else None;print(json.dumps(validate(b,a.baseline,prev),ensure_ascii=False))
if __name__=='__main__':main()
