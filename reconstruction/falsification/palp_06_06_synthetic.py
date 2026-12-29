"""Finite witness of non-identifiability; not a vendor or performance experiment."""
from collections import defaultdict
import json
# Two hypothetical local doc catalog indexing designs share a public version-label API.
# Evidence packet includes optional *actual scope-matched* discriminator. All cases fictional.
worlds = (
    ("single_replace", "snapshot_read"),
    ("dual_version", "snapshot_read"),
    ("single_replace", "retained_old_view"),
    ("dual_version", "retained_old_view"),
)
# Scope-matched disclosure of the number of simultaneous versions is the synthetic
# discriminator: it is not inferred from user-facing labels or reading behavior.
def obs(w, revealed):
    mech, interface = w
    return (interface, mech if revealed else None)
results=[]
for revealed in (False, True):
    fibers=defaultdict(set)
    for w in worlds: fibers[obs(w,revealed)].add(w[0])
    for packet, support in sorted(fibers.items()):
        results.append(dict(revealed=revealed, packet=packet, compatible=sorted(support),
                            outcome=next(iter(support)) if len(support)==1 else "UNKNOWN"))
# No warrant for mechanism on any opaque packet; full warrant on synthetic disclosed packets.
assert sum(x["outcome"]=="UNKNOWN" for x in results if not x["revealed"]) == 2
assert sum(x["outcome"]!="UNKNOWN" for x in results if x["revealed"]) == 4
# Increasing repetition of identical observations cannot split observational equivalence.
for w in worlds:
    rivals = {v[0] for v in worlds if obs(v,False)==obs(w,False)}
    for repeat in (1, 10, 100):
        new = {v[0] for v in worlds if (obs(v,False),)*repeat==(obs(w,False),)*repeat}
        assert new == rivals
print(json.dumps(dict(scope="fictional local document catalogue, no vendor inference",worlds=len(worlds),
                      opaque_packets=2,disclosed_packets=4,repetition_checks=12,results=results),indent=2))
