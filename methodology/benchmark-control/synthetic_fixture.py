"""Artificial four controls only; no OSS source or vendor behavior."""
import json
class History:
    def __init__(self): self.events=[]
    def create(self,i,v):self.events.append((i,v));return {'ok':True,'id':i}
    def rename(self,i,v):self.events.append((i,v));return {'ok':True,'id':i}
    def current(self):return dict(self.events)
class Snapshot:
    def __init__(self):self.current_state={}
    def create(self,i,v):self.current_state[i]=v;return {'ok':True,'id':i}
    def rename(self,i,v):self.current_state[i]=v;return {'ok':True,'id':i}
    def current(self):return self.current_state.copy()
def output(x):return [x.create('D','red'),x.rename('D','blue'),x.current()]
a,b,c,d=History(),Snapshot(),History(),Snapshot()
at,bt,ct,dt=map(output,[a,b,c,d])
assert at==bt==ct==dt and a.events==[('D','red'),('D','blue')] and b.current_state=={'D':'blue'}
print(json.dumps(dict(scope='SYNTHETIC separate four controls; hidden state only evidenced by this toy source',records=[dict(unit_id='SYN-A',truth='YES',observable=at,proof='History.events retains both mutations; current projects history'),dict(unit_id='SYN-B',truth='NO',observable=bt,proof='Snapshot.current_state overwrites value, no history'),dict(unit_id='SYN-C',truth='YES',observable=ct,proof='History plus explicit fictional disclosure'),dict(unit_id='SYN-D',truth='NO',observable=dt,proof='Snapshot plus explicit fictional disclosure')],identical_opaque_observable=True),indent=2))
