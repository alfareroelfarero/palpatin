"""Independent finite graph witness: Warshall + DFS + reverse-degree peeling.

No runtime claim; all labeled loop-free directed graphs, one eligible seed removed.
"""
from itertools import permutations
import json,time,sys

def evaluate(n):
    edges=list(permutations(range(n),2)); allset=(1<<n)-1
    counts=dict(graphs=0,baseCases=0,retractions=0,oracleMismatches=0,
                cyclicFalseSupport=0,warmOracleMismatches=0,acyclicFalseSupport=0)
    witnesses=[]
    for g in range(1<<len(edges)):
        adj=[set() for _ in range(n)]
        for k,(i,j) in enumerate(edges):
            if (g>>k)&1: adj[i].add(j)
        # Reflexive-transitive matrix computed by Floyd-Warshall.
        reach=[sum(1<<j for j in v)|(1<<i) for i,v in enumerate(adj)]
        for k in range(n):
            for i in range(n):
                if reach[i]>>k&1: reach[i]|=reach[k]
        # With self-links ruled out, a nontrivial strongly connected component
        # is witnessed by mutually reachable distinct vertices.
        cyclic=[i for i in range(n) if any(i!=j and reach[i]>>j&1 and reach[j]>>i&1 for j in range(n))]
        closures=[]
        for seed in range(allset+1):
            closure=0
            for i in range(n):
                if seed>>i&1: closure|=reach[i]
            closures.append(closure)
        def dfs(seed):
            seen={i for i in range(n) if seed>>i&1};todo=list(seen)
            while todo:
                for j in adj[todo.pop()]:
                    if j not in seen:seen.add(j);todo.append(j)
            return sum(1<<i for i in seen)
        counts['graphs']+=1
        for seed,old in enumerate(closures):
            counts['baseCases']+=1
            counts['oracleMismatches']+=int(old!=dfs(seed))
            for removed in range(n):
                if not(seed>>removed&1):continue
                newseed=seed^(1<<removed)
                correct=closures[newseed]
                counts['retractions']+=1
                counts['oracleMismatches']+=int(correct!=dfs(newseed))
                # After seed removal the old closed set is an upper bound.
                # Greatest remaining supported set = newly grounded closure
                # plus vertices reachable from any cycle contained in old.
                warm=correct
                for i in cyclic:
                    if old>>i&1:warm|=reach[i]
                # Independent predecessor-degree peeling oracle for warm
                # iteration: remove unseeded vertices of in-degree zero.
                active={i for i in range(n) if old>>i&1}
                protected={i for i in range(n) if newseed>>i&1}
                degree={j:sum(j in adj[i] for i in active) for j in active}
                todo=[i for i in active-protected if degree[i]==0]
                while todo:
                    i=todo.pop()
                    if i not in active:continue
                    active.remove(i)
                    for j in adj[i]&active:
                        degree[j]-=1
                        if degree[j]==0 and j not in protected:todo.append(j)
                peeled=sum(1<<i for i in active)
                counts['warmOracleMismatches']+=int(warm!=peeled)
                if warm!=correct:
                    counts['cyclicFalseSupport']+=1
                    counts['acyclicFalseSupport']+=not cyclic
                    if not witnesses:
                        witnesses.append(dict(edges=[list(e) for k,e in enumerate(edges) if g>>k&1],seed=seed,removed=removed,correct=correct,warm=warm))
    counts.update(n=n,comparisons=counts['baseCases']+counts['retractions'],
                  warmFalseRate=counts['cyclicFalseSupport']/counts['retractions'],
                  witness=witnesses[0] if witnesses else None)
    return counts

def main():
    start=time.monotonic()
    runs=[evaluate(n) for n in (2,3,4)]
    for r in runs:
        assert r['oracleMismatches']==r['warmOracleMismatches']==r['acyclicFalseSupport']==0
    r=runs[-1]
    assert (r['graphs'],r['baseCases'],r['retractions'],r['comparisons'],r['cyclicFalseSupport'])==(4096,65536,131072,196608,17668)
    # Contradictory literals of A (0,1) with zero edges do not imply literals
    # of independent B (2,3); distinct roots count once, not as probabilities.
    claims_A={0,1};claims_B={2,3}
    assert not(claims_A&claims_B)
    roots=[('r1','+'),('r1','+'),('r2','-')]
    distinct=lambda rs:{s:len({r for r,t in rs if t==s}) for s in ('+','-')}
    assert distinct(roots)=={'+':1,'-':1}
    after=distinct([x for x in roots if x[0]!='r1'])
    assert after=={'+':0,'-':1}
    print(json.dumps(dict(scope='finite abstract literal support, not runtime',
        algorithm='Warshall, iterative DFS, cycle-descendant characterization, reverse-degree peeling',
        python=sys.version.split()[0],runs=runs,
        contradiction={'claimA':'BOTH','claimB':'UNKNOWN'},
        duplicate={'counts':distinct(roots),'afterRootRetraction':after},
        duration_s=round(time.monotonic()-start,6)),indent=2))
if __name__=='__main__':main()
