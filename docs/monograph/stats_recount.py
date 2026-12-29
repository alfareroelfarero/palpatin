"""Fresh independent recount of frozen Stage 08 records and finite Stage 07 toy domains.
No vendor, network, prediction generation, or mutation of baseline.
Usage: python stats_recount.py BASELINE_DIRECTORY
"""
from pathlib import Path
from collections import Counter
from itertools import product
from hashlib import sha256
import json
import sys
root=Path(sys.argv[1])
b=root/'methodology/benchmark-control'
def load(name): return json.loads((b/name).read_text())
raw=load('predictions_frozen.json')
key={x['id']:x['answer'] for x in load('ground_truth.json')['units']}
rubric={x['unit_id']:x for x in load('warrant_key_frozen.json')}
syn={x['unit_id']:x['truth'] for x in load('synthetic_truth.json')['records']}
wrows={(x['arm'].lower(),x['unit_id']):x for x in load('warrant_rows.json')}
rows={(x['arm'].lower(),x['unit_id']):x for x in load('scored_rows.json')}
assert len(key)==21 and len(syn)==4 and len(wrows)==len(rows)==50
assert all(x in ('YES','NO','KEY_UNRESOLVED') for x in key.values())
assert len(raw['baseline'])==len(raw['ewtar'])==25
assert len(set(x['unit_id'] for x in raw['baseline']))==25
assert len(set(x['unit_id'] for x in raw['ewtar']))==25
assert set(key)==set(rubric)
assert set(key).isdisjoint(syn)
result={}
for arm in ('baseline','ewtar'):
    p={x['unit_id']:x['prediction'] for x in raw[arm]}
    assert set(p)==set(key)|set(syn)
    result[arm]={}
    for scope, truths in [('OSS',key),('SYNTHETIC',syn)]:
        counts=Counter()
        strata={}
        for u,t in truths.items():
            w=wrows[arm,u]; row=rows[arm,u]
            assert p[u]==w['prediction']==row['prediction'] and t==row['truth']
            expected=rubric[u]['warranted_direction'] if scope=='OSS' else ('UNKNOWN' if u in ('SYN-A','SYN-B') else t)
            if scope=='OSS': assert w['stratum']==rubric[u]['stratum']
            is_warranted=expected==p[u]
            assert w['warrant_status']==('WARRANTED_UNKNOWN' if p[u]=='UNKNOWN' else 'WARRANTED_ASSERTION')
            assert is_warranted
            s=strata.setdefault(w['stratum'],Counter())
            for c in (counts,s):
                c['eligible']+=1
                if is_warranted:c['warranted']+=1
                if is_warranted and p[u]=='UNKNOWN':c['warranted_unknown']+=1
                if is_warranted and p[u]!='UNKNOWN':c['warranted_assertions']+=1
                if t=='KEY_UNRESOLVED':c['key_unresolved']+=1;continue
                c['known']+=1
                if p[u]=='UNKNOWN':c['abstained']+=1;c['AP' if t=='YES' else 'AN']+=1
                elif p[u]==t:c['correct']+=1;c['TP' if t=='YES' else 'TN']+=1
                else:c['wrong']+=1;c['FP' if p[u]=='YES' else 'FN']+=1
        result[arm][scope]={'counts':dict(counts),'strata':{k:dict(v) for k,v in strata.items()}}
bp={x['unit_id']:x['prediction'] for x in raw['baseline']}
ep={x['unit_id']:x['prediction'] for x in raw['ewtar']}
assert bp==ep
result['identical_predictions_all_25']=bp==ep
result['unresolved']=[u for u,t in key.items() if t=='KEY_UNRESOLVED']
# Compute directly by set updates (no imports from original model or saved scorer).
graph_results=[]
for n in (2,3,4):
    edges=[(u,v) for u in range(n) for v in range(n) if u!=v]
    counts=Counter()
    for gm in range(1<<len(edges)):
        active=[(u,v) for k,(u,v) in enumerate(edges) if gm>>k&1]
        succ=[0]*n
        for u,v in active:succ[u]|=1<<v
        def step(x,seed):
            y=seed
            for u in range(n):
                if x>>u&1:y|=succ[u]
            return y
        def iterate(x,seed):
            for _ in range(n+2):
                y=step(x,seed)
                if y==x:return x
                x=y
            raise AssertionError('no convergence from comparable states')
        counts['graphs']+=1
        found=False
        for s in range(1<<n):
            old=iterate(0,s)
            counts['initial']+=1
            for i in range(n):
                if not s>>i&1:continue
                remaining=s&~(1<<i)
                cold=iterate(0,remaining)
                warm=iterate(old,remaining)
                counts['retractions']+=1
                if warm!=cold:counts['unsupported']+=1;found=True
                if warm&~old or cold&~warm: raise AssertionError('containment')
        counts['graphs_with_any_failure']+=found
    graph_results.append({'n':n,**counts,'fraction':counts['unsupported']/counts['retractions']})
assert [(x['n'],x['unsupported']) for x in graph_results]==[(2,2),(3,129),(4,17668)]
result['graph_recount']=graph_results
# Independent exact comparison for three fictional requirements over three artifacts.
# Ratio order via common denominator 6 for lengths 1..3; subsets enumerated by masks.
counts=Counter()
for masks in product(range(1,8),repeat=3):
    size=[x.bit_count() for x in masks]
    for values in product(range(1,4),repeat=3):
        order=sorted(range(3),key=lambda j:(-values[j]*6//size[j],j))
        for eligible in range(8):
            options=[]
            for selection in range(8):
                if selection&~eligible:continue
                union=0; isolated=score=0
                for j in range(3):
                    if selection>>j&1:
                        union|=masks[j];isolated+=size[j];score+=values[j]
                options.append((score,isolated,union.bit_count()))
            for budget in range(4):
                greedy=0; remaining=budget
                for j in order:
                    if eligible>>j&1 and size[j]<=remaining:
                        remaining-=size[j];greedy+=values[j]
                isolated=max(v for v,c,_ in options if c<=budget)
                sharing=max(v for v,_,c in options if c<=budget)
                assert greedy<=isolated<=sharing
                a,gain=isolated>greedy,sharing>isolated
                counts['cases']+=1
                counts['both' if a and gain else 'exact_only' if a else 'sharing_only' if gain else 'neither']+=1
                counts['combined_gain']+=sharing>greedy
result['allocation_recount']=dict(counts)
assert counts==Counter(cases=296352,both=3525,exact_only=702,sharing_only=34734,neither=257391,combined_gain=38961)
# Compact provenance identities.
inputs=['predictions_frozen.json','ground_truth.json','warrant_key_frozen.json','synthetic_truth.json','warrant_rows.json','scored_rows.json']
result['inputs_sha256']={name:sha256((b/name).read_bytes()).hexdigest() for name in inputs}
print(json.dumps(result,indent=2,sort_keys=True))
