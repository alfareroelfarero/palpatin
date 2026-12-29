"""Finite witness of missing atomicity in a fictional local document catalogue.
No external systems; not a new vendor/reproduction model."""
from itertools import permutations
import json
# Two records are initially active. Both snapshot proposals request deactivate,
# and the invariant is at least one active record. A readset check is complete
# but has no atomic relationship to the later write in this variant.
def run_schedule(order):
    active=[True,True]
    versions=[0,0]
    permitted={}
    for step, owner in order:
        if step=="check":
            permitted[owner]=versions==[0,0]
        elif permitted[owner]:
            versions[owner]+=1; active[owner]=False
    return dict(order=order, final_active=active, invariant=any(active))
actions=[("check",0),("check",1),("write",0),("write",1)]
schedules=[run_schedule(o) for o in permutations(actions) if all(o.index(("check",i))<o.index(("write",i)) for i in [0,1])]
assert len(schedules)==6
bad=[r for r in schedules if not r["invariant"]]
assert len(bad)==4
# Serial abstract check+commit pairs have only the two orderings.
atomic=[run_schedule((("check",i),("write",i),("check",1-i),("write",1-i))) for i in [0,1]]
assert all(r["invariant"] for r in atomic)
# A closed cut does not imply requested freshness: event 1 requires event 0;
# only 0 is available; request requires event 1.
edges={(0,1)}
available={0}
eligible=[{i for i in range(2) if mask & 1<<i} for mask in range(4)]
feasible=[s for s in eligible if s<=available and all(v not in s or u in s for u,v in edges)]
greatest=set().union(*feasible)
assert greatest=={0} and not {1}<=greatest
# Pure epistemic receipt ambiguity: same observation, different hidden truth.
worlds=[dict(effect=False,receipt=False),dict(effect=True,receipt=False)]
assert len({w["receipt"] for w in worlds})==1 and len({w["effect"] for w in worlds})==2
print(json.dumps(dict(scope="fictional document catalogue; finite schedules only",
   split_schedules=len(schedules),split_violations=len(bad),minimal_witness=bad[0],
   atomic_schedules=len(atomic),atomic_violations=sum(not r["invariant"] for r in atomic),
   cut={"available":[0],"greatest":[0],"requested":[1],"freshness_satisfied":False},
   receipt_worlds=worlds,warranted_outcome="UNKNOWN"),indent=2))
