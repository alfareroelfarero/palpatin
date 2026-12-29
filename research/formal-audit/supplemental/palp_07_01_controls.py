"""Small independent checks on conditional claims, no vendor inference."""
from itertools import product
import json
n=3; V=set(range(n)); edges=[(a,b) for a,b in product(range(n),repeat=2) if a!=b]
def subset(mask):return {i for i in V if mask>>i&1}
def sets(S):return [subset(m) for m in range(1<<n) if subset(m)<=S]
checks=0
for mask in range(1<<len(edges)):
 E=[e for k,e in enumerate(edges) if mask>>k&1]
 for seed in range(1<<n):
  root=subset(seed)
  # Fixed points defined set-theoretically rather than operational closure.
  def F(P):return root|{b for a,b in E if a in P}
  fixed=[p for p in sets(V) if F(p)==p]
  m=set.intersection(*fixed)
  T=set()
  for _ in range(n+1):T=F(T)
  assert F(T)==T==m
  checks+=1
# Different terminal losses, same current recommended action (choose 0 on tie),
# same action availability and observation transition to known bit, same acquisition cost.
results=[]
for loss in (1,10):
 stop=loss/2; acquire=1
 results.append(dict(wrong_terminal_loss=loss,acquisition_cost=1,stop_loss=stop,acquire_loss=acquire,optimum=min(stop,acquire),policy='stop' if stop<=acquire else 'acquire'))
assert results[0]['policy']!=results[1]['policy']
print(json.dumps(dict(scope='generic fictional finite models',least_fixed_point_cases=checks,terminal_loss_alias_counterexample=results),indent=2))
