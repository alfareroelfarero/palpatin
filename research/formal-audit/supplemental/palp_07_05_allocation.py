"""Finite three-task utility decomposition using exact rational greedy and exhaustive subsets."""
from itertools import product
from fractions import Fraction
import json
stats=dict(cases=0,shared_vs_greedy=0,isolated_exact_vs_greedy=0,shared_vs_isolated_exact=0,both=0,greedy_only=0,sharing_only=0,neither=0)
for ds in product(range(1,8),repeat=3):
    d=[{j for j in range(3) if d>>j&1} for d in ds]
    for v in product(range(1,4),repeat=3):
        rank=sorted(range(3),key=lambda j:(-Fraction(v[j],len(d[j])),j))
        for allowed in range(8):
            subsets=[[j for j in range(3) if mask>>j&1] for mask in range(8) if mask&~allowed==0]
            options=[(sum(v[j] for j in q),sum(len(d[j]) for j in q),len(set().union(*(d[j] for j in q)))) for q in subsets]
            for budget in range(4):
                exact_isolated=max(s for s,c,u in options if c<=budget)
                exact_shared=max(s for s,c,u in options if u<=budget)
                remain=budget;greedy=0
                for j in rank:
                    if allowed>>j&1 and len(d[j])<=remain:
                        remain-=len(d[j]);greedy+=v[j]
                assert greedy<=exact_isolated<=exact_shared
                a,b=(exact_isolated>greedy,exact_shared>exact_isolated)
                stats['cases']+=1
                stats['shared_vs_greedy']+=exact_shared>greedy
                stats['isolated_exact_vs_greedy']+=a
                stats['shared_vs_isolated_exact']+=b
                stats['both' if a and b else 'greedy_only' if a else 'sharing_only' if b else 'neither']+=1
assert stats['cases']==296352 and stats['shared_vs_greedy']==38961
print(json.dumps(stats,indent=2))
