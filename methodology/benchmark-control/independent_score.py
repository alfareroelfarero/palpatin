"""Independent post-reveal recount (stdlib only); never imports original scorer."""
from pathlib import Path
import json, hashlib, collections, math
D=Path(__file__).parent
def read(name): return json.loads((D/name).read_text())
def sha(name): return hashlib.sha256((D/name).read_bytes()).hexdigest()
f=read('freeze_manifest.json'); p=read('predictions_freeze_manifest.json'); v=read('reveal_manifest.json')
for name,h in f['hashes'].items(): assert sha(name)==h, name
assert sha('freeze_manifest.json')==p['protocol_sha256']
assert sha('reader_packet_frozen.json')==p['packet_sha256']
assert sha('score_frozen.py')==p['scoring_script_sha256']
assert sha('predictions_freeze_manifest.json')==v['predictions_manifest_sha256']
for name,field in [('ground_truth.json','key_sha256'),('synthetic_truth.json','synthetic_key_sha256'),('warrant_rows.json','warrant_rows_sha256')]: assert sha(name)==v[field]
def unique(rows,k):
    out={k(r):r for r in rows}
    assert len(out)==len(rows)
    return out
questions=unique(read('questions_frozen.json'),lambda r:r['id'])
rubric=unique(read('warrant_key_frozen.json'),lambda r:r['unit_id'])
assert set(questions)==set(rubric) and all(r['eligible'] for r in rubric.values())
keys={r['id']:r['answer'] for r in read('ground_truth.json')['units']}
synthetic={r['unit_id']:r['truth'] for r in read('synthetic_truth.json')['records']}
assert set(keys)==set(questions) and not (set(keys)&set(synthetic))
truth=keys|synthetic
warrant=unique(read('warrant_rows.json'),lambda r:(r['arm'].upper(),r['unit_id']))
scored=unique(read('scored_rows.json'),lambda r:(r['arm'].upper(),r['unit_id']))
assert len(scored)==len(warrant)==50
rows=[]
for arm,meta in p['predictions'].items():
    name=f'predictions_{arm}.json'
    assert sha(name)==meta['sha256'] and (D/name).stat().st_size==meta['bytes']
    preds=unique(read(name),lambda r:r['unit_id'])
    assert len(preds)==meta['count']==25 and set(preds)==set(truth)
    for i, pred in preds.items():
        w=warrant[arm.upper(),i]
        s=scored[arm.upper(),i]
        assert pred['prediction']==w['prediction']==s['prediction']
        assert s['truth']==truth[i] and s['warrant_status']==w['warrant_status']
        assert s['stratum']==w['stratum']
        if i in rubric: assert w['stratum']==rubric[i]['stratum']
        rows.append(dict(arm=arm,id=i,t=truth[i],p=pred['prediction'],w=w['warrant_status'],s=w['stratum']))
assert {tuple((r['arm'].upper(),r['id'])) for r in rows}==set(scored)==set(warrant)

def div(a,b): return a/b if b else None
def f1(p,r): return div(2*p*r,p+r) if p is not None and r is not None else None
def mechanism(rr):
    counts=collections.Counter()
    code={('YES','YES'):'TP',('NO','YES'):'FP',('NO','NO'):'TN',('YES','NO'):'FN',('YES','UNKNOWN'):'AP',('NO','UNKNOWN'):'AN'}
    for r in rr: counts[code[r['t'],r['p']] if r['t'] in ('YES','NO') else 'key_unresolved']+=1
    d={k:counts[k] for k in ('TP','FP','TN','FN','AP','AN','key_unresolved')}
    tp,fp,tn,fn,ap,an=[d[k] for k in ('TP','FP','TN','FN','AP','AN')]
    n=tp+fp+tn+fn+ap+an; pos=tp+fn+ap; neg=tn+fp+an
    issued=tp+fp+tn+fn
    pp=div(tp,tp+fp);pr=div(tp,pos);np=div(tn,tn+fn);nr=div(tn,neg)
    pf=f1(pp,pr); nf=f1(np,nr)
    return d|dict(N=n,known_positives=pos,known_negatives=neg,correct=tp+tn,wrong=fp+fn,abstained=ap+an,coverage=div(issued,n),abstention=div(ap+an,n),conditional_accuracy=div(tp+tn,issued),all_item_exact=div(tp+tn,n),positive_precision=pp,positive_recall=pr,positive_conditional_recall=div(tp,tp+fn),positive_f1=pf,negative_precision=np,negative_recall=nr,negative_conditional_recall=div(tn,tn+fp),negative_f1=nf,macro_f1=(pf+nf)/2 if pf is not None and nf is not None else None)
def evidence(rr):
    a=[r for r in rr if r['p']!='UNKNOWN']; u=[r for r in rr if r['s']=='UNDERDETERMINED']; answer=[r for r in rr if r['s']!='UNDERDETERMINED']
    wa=sum(r['w']=='WARRANTED_ASSERTION' for r in a)
    wu=sum(r['w']=='WARRANTED_UNKNOWN' for r in u)
    cross=collections.defaultdict(collections.Counter)
    for r in rr:
        correctness='UNRESOLVED' if r['t']=='KEY_UNRESOLVED' else ('ABSTAINED' if r['p']=='UNKNOWN' else ('CORRECT' if r['p']==r['t'] else 'WRONG'))
        cross[correctness][r['w']]+=1
    return dict(N=len(rr),issued=len(a),warranted_assertions=wa,warranted_unknown=wu,unsupported_assertions=len(a)-wa,unsubstantiated_abstentions=sum(r['p']=='UNKNOWN' and r['w']!='WARRANTED_UNKNOWN' and r['s']=='UNDERDETERMINED' for r in rr),missed_answerable=sum(r['p']=='UNKNOWN' for r in answer),warrant_precision=div(wa,len(a)),warranted_decisions=div(wa+wu,len(rr)),answerable_warranted_coverage=div(sum(r['w']=='WARRANTED_ASSERTION' for r in answer),len(answer)),under_warranted_unknown=div(wu,len(u)),lucky_unsupported_correct=sum(r['p']==r['t'] and r['w']!='WARRANTED_ASSERTION' for r in a),warranted_but_false=sum(r['t'] in ('YES','NO') and r['p']!=r['t'] and r['w']=='WARRANTED_ASSERTION' for r in a),mechanism_warrant_crosstab={k:dict(v) for k,v in cross.items()})
def summary(rr):return {'mechanism':mechanism(rr),'warrant':evidence(rr)}
out={}
for group, ids in [('OSS',keys),('SYNTHETIC',synthetic)]:
    group_result={}
    for arm in ('baseline','ewtar'):
        rr=[r for r in rows if r['arm']==arm and r['id'] in ids]
        group_result[arm]=summary(rr)|{'strata':{s:summary([r for r in rr if r['s']==s]) for s in ('EXPLICIT','INFERABLE','UNDERDETERMINED')},'answerable':summary([r for r in rr if r['s']!='UNDERDETERMINED'])}
    lookup={(r['arm'],r['id']):r for r in rows}
    pairs=[]
    for i in ids:
        b=lookup['baseline',i];e=lookup['ewtar',i]
        assert b['t']==e['t'] and b['s']==e['s']
        m=None if b['t']=='KEY_UNRESOLVED' else int(e['p']==e['t'])-int(b['p']==b['t'])
        w=lambda r:int(r['w'] in ('WARRANTED_ASSERTION','WARRANTED_UNKNOWN'))
        pairs.append(dict(unit_id=i,mechanism_difference=m,warrant_difference=w(e)-w(b),baseline_prediction=b['p'],ewtar_prediction=e['p']))
    labels={None:'UNRESOLVED',0:'TIE',1:'GAIN',-1:'LOSS'}
    group_result['pairs']=pairs
    for var in ['mechanism','warrant']:
        group_result[var+'_gain_loss_tie']=dict(collections.Counter(labels[r[var+'_difference']] for r in pairs))
    group_result['changed_prediction']=sum(r['baseline_prediction']!=r['ewtar_prediction'] for r in pairs)
    group_result['changed_abstention']=sum((r['baseline_prediction']=='UNKNOWN')!=(r['ewtar_prediction']=='UNKNOWN') for r in pairs)
    out[group]=group_result
# Compare original scorer *after* completing independent recount.
original=read('scoring.json')
nmatched=0
def compare(a,b,path):
    global nmatched
    if isinstance(a,dict):
        for k,v in a.items():compare(v,b[k],path+'/'+k)
    elif isinstance(a,list):
        assert len(a)==len(b),path
        for ai,bi in zip(sorted(a,key=lambda x:x['unit_id']),sorted(b,key=lambda x:x['unit_id'])):compare(ai,bi,path)
    elif isinstance(a,float):assert math.isclose(a,b,abs_tol=1e-14),path; nmatched+=1
    else:assert a==b,(path,a,b); nmatched+=1
for group in ('OSS','SYNTHETIC'): compare(original[group],out[group],group)
out['verification']={'raw_row_join':50,'matched_original_fields':nmatched,'verified_frozen_hashes':len(f['hashes'])+2+1+1+3+2,'exact_method':'Recount independently from frozen rows joined with manifest, predictions and keys; original scorer not imported.'}
(D/'independent_scores.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['verification'])
