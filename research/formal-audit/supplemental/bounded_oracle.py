"""Independent tuple implementation of the fictional finite admission model."""
import json
from collections import deque
def explore(n=2,capacity=1,mutant='none'):
    # (rev, remaining, [(phase, revision, count)], bad_auth)
    start=(0,capacity,(('P',-1,0),)*n,False)
    q=deque([(start,())]);visited={start};steps=edges=0
    while q:
        s,tr=q.popleft();rev,remaining,jobs,bad_auth=s;steps+=1
        reason=('budget conservation' if remaining<0 or remaining+sum(p!='P' for p,_,_ in jobs)!=capacity else 'stale authority at dispatch' if bad_auth else 'duplicate external effect' if any(x>1 for _,_,x in jobs) else None)
        if reason:return dict(states=steps,edges=edges,violation=reason,trace=list(tr))
        def emit(t,label):
            nonlocal edges
            edges+=1
            if t not in visited:visited.add(t);q.append((t,tr+(label,)))
        def job(i,p,a,x,remaining_=remaining,bad_=bad_auth):
            return (rev,remaining_,jobs[:i]+((p,a,x),)+jobs[i+1:],bad_)
        if rev==0:emit((1,remaining,jobs,bad_auth),'revoke authority')
        for i,(p,a,x) in enumerate(jobs):
            if p=='P' and rev==0 and (remaining>0 or mutant=='budget'):emit(job(i,'R',rev,x,remaining-1),f'reserve job {i}')
            if p=='R' and ((rev==0 and a==rev) or mutant=='auth'):emit(job(i,'S',a,x+1,bad_=bad_auth or rev!=0 or a!=rev),f'dispatch job {i}')
            if p=='S':
                emit(job(i,'C',a,x),f'receipt job {i}')
                emit(job(i,'U',a,x),f'lose receipt job {i}')
            if p=='U' and mutant=='retry' and rev==0:emit(job(i,'S',a,x+1),f'blind retry job {i}')
    return dict(states=steps,edges=edges,violation=None)
baseline={m:explore(mutant=m) for m in ['none','budget','auth','retry']}
sensitivity=[dict(tasks=n,capacity=c,**explore(n,c)) for n in range(1,5) for c in range(1,3)]
print(json.dumps(dict(baseline=baseline,sensitivity=sensitivity),indent=2))
