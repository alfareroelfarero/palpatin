"""Finite unary-rule theorem check: source-grounded vs unsupported cyclic support.
Independent own-design math, not vendor evidence."""
from itertools import product
import json,time

def mask_members(mask,n): return [i for i in range(n) if (mask>>i)&1]
def test(n):
    edges=[(i,j) for i in range(n) for j in range(n) if i!=j]
    N=1<<n
    counts=dict(n=n,graphs=0,base_cases=0,retractions=0,greatest_fixed_mismatch=0,unsupported_warm_cases=0,extra_literal_count=0,cyclic_graphs=0)
    example=None
    for g in range(1<<len(edges)):
        # Warshall transitive closure, WITHOUT self identity; diagonal iff nonempty closed walk.
        direct=[0]*n
        for bit,(i,j) in enumerate(edges):
            if (g>>bit)&1: direct[i]|=1<<j
        reach=direct.copy()
        for k in range(n):
            for i in range(n):
                if reach[i]>>k&1:reach[i]|=reach[k]
        cycles=sum(1<<i for i in range(n) if reach[i]>>i&1)
        if cycles:counts['cyclic_graphs']+=1
        # Construct reachability including length zero from any seed.
        def grounded(seed):
            y=seed
            for i in mask_members(seed,n):y|=reach[i]
            return y
        # Enumerate exactly fixed points for every seed, not iterative warm start.
        fixed={}
        for seed in range(N):
            fps=[]
            for x in range(N):
                y=seed
                for i in mask_members(x,n):y|=direct[i]
                if x==y:fps.append(x)
            fixed[seed]=fps
        counts['graphs']+=1
        for seed in range(N):
            old=grounded(seed); counts['base_cases']+=1
            assert old in fixed[seed] and all((old & ~x)==0 for x in fixed[seed])
            for i in mask_members(seed,n):
                s=seed&~(1<<i); new=grounded(s);counts['retractions']+=1
                below=[x for x in fixed[s] if not x&~old]
                # subset union is greatest fixed point: assert it truly is a fixed point.
                greatest=0
                for x in below:greatest|=x
                assert greatest in below
                formula=grounded(s|(cycles&old))
                if formula!=greatest:counts['greatest_fixed_mismatch']+=1
                if greatest!=new:
                    counts['unsupported_warm_cases']+=1;counts['extra_literal_count']+=(greatest&~new).bit_count()
                    if example is None:example=dict(edges=[list(e) for k,e in enumerate(edges) if g>>k&1],seed=seed,removed=i,remaining=s,grounded=new,greatest_fixed=greatest)
    counts['comparisons']=counts['base_cases']+counts['retractions']
    counts['minimal_first_enumerated_witness']=example
    return counts

r=[test(n) for n in [2,3,4]]
assert all(x['greatest_fixed_mismatch']==0 for x in r)
assert r[-1]['graphs']==4096 and r[-1]['base_cases']==65536 and r[-1]['retractions']==131072 and r[-1]['unsupported_warm_cases']==17668
print(json.dumps(dict(scope='OWN_DESIGN finite positive unary graph, no self edges, full enumeration; not vendor/runtime inference',results=r),indent=2))
