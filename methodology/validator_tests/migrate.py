#!/usr/bin/env python3
"""Read an immutable public PALPATINE 1.3 checkout, create an EWTAR sidecar bundle."""
import argparse,hashlib,json
from pathlib import Path
BASELINE='b1a6873e8f99e73916cf997640d08af81594586d'; CUTOFF='2026-08-23'
FILES=('evidence/source-index.json','evidence/observations.json','reconstruction/CLAIMS.json','research/unified-core-obligations-009.json','evidence/manifest.json')
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(x):return hashlib.sha256(canonical(x)).hexdigest()
def read(root,path):return json.loads((root/path).read_text(encoding='utf-8'))
def scope(level,description,as_of=None,time_basis='UNKNOWN',modality='UNKNOWN',quantifier='UNKNOWN'):
 return dict(level=level,modality=modality,quantifier=quantifier,description=description,product=None,version=None,environment=None,as_of=as_of,time_basis=time_basis,valid_from=None,valid_to=None)
def temporal(x,s=None):
 s=s or {}; get=lambda k:x.get(k,s.get(k))
 return dict(published_date=get('date_publication'),retrieved_date=x.get('retrieved_date',x.get('date_retrieved',s.get('date_retrieved'))),retrieved_at=get('retrieved_at'),published_or_version=get('published_or_version'),historical_relation=get('historical_relation') or 'UNKNOWN',valid_from=get('valid_from'),valid_to=get('valid_to'))
def build(root):
 indexed=read(root,FILES[0])['sources']; observed=read(root,FILES[1])['observations']; hypotheses=read(root,FILES[2])['claims']; obligations=read(root,FILES[3]); src={x['id']:x for x in indexed}
 if len(indexed)!=129 or len(observed)!=112 or len(hypotheses)!=24 or len(obligations['obligations'])!=98:raise ValueError('baseline counts differ; pin the actual input version before migrating')
 manifest=read(root,FILES[4]);
 if any(hashlib.sha256((root/x['path']).read_bytes()).hexdigest()!=x['sha256'] for x in manifest['evidence_records']):raise ValueError('baseline manifest mismatch')
 sources=[]; observations=[];claims=[]
 for x in indexed:
  sources.append(dict(id=x['id'],url=x['url'],access_status=x['status'],access_depth=x['access_depth'],publication_scope=x['publication_scope'],legacy_verification=x['verification'],locator=x['locator'],root_id=x['independence_root_id'],artifact_root_id=x['artifact_root_id'],publisher=x['publisher'],body_sha256=x['body_sha256'],scope=x['scope'],temporal=temporal(x),legacy_record=x,legacy_sha256=sha(x)))
 for x in observed:
  s=src[x['source_id']];t=temporal(x,s);hist=t['historical_relation']=='PRE_CUTOFF_PUBLICATION_OR_GIT_REVISION';base=x['status']=='PUBLISHED_CONTRACT_OBSERVED';
  # For amended records, the old FACT tag describes the artifact or reported contract, not implementation.
  # Migration never claims explicit product/version applicability when source text is unstructured.
  sc=scope('PUBLIC_CONTRACT' if base else 'PUBLIC_ARTIFACT',x.get('scope',s['scope']),t['published_date'] if hist else x['retrieved_date'],'HISTORICAL_PIN' if hist else 'LIVE_RETRIEVAL','DISCLOSURE','ARTIFACT_SPECIFIC')
  observations.append(dict(id=x['id'],source_id=x['source_id'],epistemic_kind=x.get('epistemic_kind','FACT'),origin=x.get('origin','VENDOR_PUBLIC'),review_state=x['status'],statement=x['observation'],locator=x['section'],limit=x['limit'],scope=sc,temporal=t,root_id=s['independence_root_id'],publication_scope='PUBLIC_METADATA_AND_PARAPHRASE',legacy_record=x,legacy_sha256=sha(x)))
 for x in hypotheses:
  claims.append(dict(id=x['id'],epistemic_kind='UNKNOWN' if x['status']=='UNKNOWN' else 'HYPOTHESIS',origin='RESEARCH_SYNTHESIS',verification_status=x['status'],review_state='NOT_REVIEWED',supersedes_claim_id=None,revision_reason=None,statement=x['claim'],scope=scope('UNKNOWN',x['time_scope'],CUTOFF,'HISTORICAL_CUTOFF','FEASIBILITY' if x['id']=='C-009' else 'UNKNOWN'),alternatives=x['alternatives'],prediction=x['prediction'],falsifier=x['falsification'],next_evidence=x['next_evidence'],related_observation_ids=x['related_observation_ids'],proposed_observation_ids=x['proposed_observation_ids'],public_source_ids=x['public_source_ids'],claim_status_effect='NONE_AUTOMATIC',legacy_record=x,legacy_sha256=sha(x)))
 return dict(schema_version='EWTAR-0.1',baseline=dict(commit=BASELINE,historical_cutoff=CUTOFF,legacy_files=[dict(path=x,sha256=hashlib.sha256((root/x).read_bytes()).hexdigest()) for x in FILES],obligation_anchor_count=98),publication_scope='PUBLIC_RESEARCH_ONLY',private_corpus_included=False,sources=sources,observations=observations,claims=claims,observation_reviews=[],claim_reviews=[])
def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('output',type=Path);a=p.parse_args();b=build(a.baseline);a.output.parent.mkdir(exist_ok=True,parents=True);a.output.write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:len(b[k]) for k in ('sources','observations','claims','claim_reviews','observation_reviews')}))
if __name__=='__main__':main()
