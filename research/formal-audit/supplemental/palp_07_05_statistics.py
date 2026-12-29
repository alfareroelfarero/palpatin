"""Independent finite enumeration by paths and cycle reachability, no vendor inference."""
from collections import defaultdict
import json
from pathlib import Path
N=4
edges=[(i,j) for i in range(N) for j in range(N) if i!=j]
results=defaultdict(lambda:[0,0])
by_graph={}
base_total=0
for g in range(1<<len(edges)):
    reach=[0]*N
    for k,(i,j) in enumerate(edges):
        if g>>k&1: reach[i]|=1<<j
    # Warshall using positive-length paths; self reachable iff on a cycle.
    for k in range(N):
        for i in range(N):
            if reach[i]>>k&1: reach[i]|=reach[k]
    cyclic=sum((1<<i) for i in range(N) if reach[i]>>i&1)
    def closure(s):
        return s | __import__('functools').reduce(int.__or__,(reach[i] for i in range(N) if s>>i&1),0)
    fail=0
    for s in range(1<<N):
        base_total+=1
        old=closure(s)
        for i in range(N):
            if not s>>i&1: continue
            next_s=s&~(1<<i)
            ground=closure(next_s)
            warm=closure(next_s|(old&cyclic))
            bad=warm!=ground
            fail+=bad
            for key in ('total',f'seed_count_{s.bit_count()}',f'edge_count_{g.bit_count()}',f'has_cycle_{bool(cyclic)}'):
                results[key][0]+=1
                results[key][1]+=bad
    by_graph[g]=fail
assert results['total']==[131072,17668] and base_total==65536
print(json.dumps(dict(method="Warshall positive-length transitive closure; warm fixed point from grounded plus cyclic literals in old reachable set", graphs=len(by_graph),baseCases=base_total,comparisons=base_total+results['total'][0],graphs_with_any_failure=sum(x>0 for x in by_graph.values()),partitions={k:dict(n=v[0],failures=v[1],fraction=v[1]/v[0]) for k,v in sorted(results.items())}),indent=2))
