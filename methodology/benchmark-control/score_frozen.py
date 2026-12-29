"""Descriptive paired scores on frozen units. No inference beyond this control."""
import json, pathlib, sys
from collections import Counter
def div(a,b):return a/b if b else None
def f1(p,r):
    if p is None or r is None:return None
    return 2*p*r/(p+r) if p+r else 0.0
def metrics(rows):
    # unresolved key omitted, no abstention counted as incorrect assertion.
    n=Counter()
    for r in rows:
        t,p=r['truth'],r['prediction']
        if t not in ('YES','NO'):n['KEY_UNRESOLVED']+=1;continue
        n[{('YES','YES'):'TP',('YES','NO'):'FN',('YES','UNKNOWN'):'AP',('NO','YES'):'FP',('NO','NO'):'TN',('NO','UNKNOWN'):'AN'}[(t,p)]]+=1
    tp,fp,fn,tn,ap,an=[n[k] for k in ('TP','FP','FN','TN','AP','AN')]
    total=tp+fp+fn+tn+ap+an; issued=tp+fp+fn+tn; precision=div(tp,tp+fp);recall=div(tp,tp+fn+ap); negprecision=div(tn,tn+fn);negrecall=div(tn,tn+fp+an)
    p_f=f1(precision,recall);n_f=f1(negprecision,negrecall)
    return dict(N=total,TP=tp,FP=fp,FN=fn,TN=tn,AP=ap,AN=an,key_unresolved=n['KEY_UNRESOLVED'],known_positives=tp+fn+ap,known_negatives=tn+fp+an,correct=tp+tn,wrong=fp+fn,abstained=ap+an,coverage=div(issued,total),abstention=div(ap+an,total),conditional_accuracy=div(tp+tn,issued),all_item_exact=div(tp+tn,total),positive_precision=precision,positive_recall=recall,positive_conditional_recall=div(tp,tp+fn),positive_f1=p_f,negative_precision=negprecision,negative_recall=negrecall,negative_conditional_recall=div(tn,tn+fp),negative_f1=n_f,macro_f1=(p_f+n_f)/2 if p_f is not None and n_f is not None else None)
def warrants(rows):
    n=Counter(r['warrant_status'] for r in rows)
    issued=sum(r['prediction']!='UNKNOWN' for r in rows)
    answerable=[r for r in rows if r['stratum'] in ('EXPLICIT','INFERABLE')]
    under=[r for r in rows if r['stratum']=='UNDERDETERMINED']
    correct_lucky=sum(r['truth'] in ('YES','NO') and r['truth']==r['prediction'] and r['warrant_status']=='UNSUPPORTED' for r in rows)
    warranted_false=sum(r['truth'] in ('YES','NO') and r['truth']!=r['prediction'] and r['warrant_status']=='WARRANTED_ASSERTION' for r in rows)
    return dict(N=len(rows),issued=issued,warranted_assertions=n['WARRANTED_ASSERTION'],warranted_unknown=n['WARRANTED_UNKNOWN'],unsupported_assertions=n['UNSUPPORTED'],unsubstantiated_abstentions=n['UNSUBSTANTIATED_ABSTENTION'],missed_answerable=n['MISSED_ANSWERABLE'],warrant_precision=div(n['WARRANTED_ASSERTION'],issued),warranted_decisions=div(n['WARRANTED_ASSERTION']+n['WARRANTED_UNKNOWN'],len(rows)),answerable_warranted_coverage=div(sum(r['warrant_status']=='WARRANTED_ASSERTION' for r in answerable),len(answerable)),under_warranted_unknown=div(sum(r['warrant_status']=='WARRANTED_UNKNOWN' for r in under),len(under)),lucky_unsupported_correct=correct_lucky,warranted_but_false=warranted_false)
def group(rows):
    return {'mechanism':metrics(rows),'warrant':warrants(rows),'strata':{k:{'mechanism':metrics([r for r in rows if r['stratum']==k]),'warrant':warrants([r for r in rows if r['stratum']==k])} for k in ['EXPLICIT','INFERABLE','UNDERDETERMINED']},'answerable':{'mechanism':metrics([r for r in rows if r['stratum']!='UNDERDETERMINED']),'warrant':warrants([r for r in rows if r['stratum']!='UNDERDETERMINED'])}}
def score(allrows):
    allowed={'WARRANTED_ASSERTION','WARRANTED_UNKNOWN','UNSUPPORTED','UNSUBSTANTIATED_ABSTENTION','MISSED_ANSWERABLE'}
    assert len({(r['arm'],r['unit_id']) for r in allrows})==len(allrows)
    for r in allrows:
        assert r['truth'] in {'YES','NO','KEY_UNRESOLVED'} and r['prediction'] in {'YES','NO','UNKNOWN'} and r['warrant_status'] in allowed
        if r['prediction']=='UNKNOWN':assert r['warrant_status'] in {'WARRANTED_UNKNOWN','UNSUBSTANTIATED_ABSTENTION','MISSED_ANSWERABLE'}
        else:assert r['warrant_status'] in {'WARRANTED_ASSERTION','UNSUPPORTED'}
        if r['stratum']=='UNDERDETERMINED': assert r['warrant_status']!='WARRANTED_ASSERTION'
        else: assert r['warrant_status']!='WARRANTED_UNKNOWN'
    strata={'OSS':[r for r in allrows if not r['unit_id'].startswith('SYN-')],'SYNTHETIC':[r for r in allrows if r['unit_id'].startswith('SYN-')]}
    out={}
    for name,rows in strata.items():
        b={r['unit_id']:r for r in rows if r['arm']=='BASELINE'};e={r['unit_id']:r for r in rows if r['arm']=='EWTAR'}
        assert set(b)==set(e) and len(b)==(21 if name=='OSS' else 4)
        pair=[]
        for i in b:
            x,y=b[i],e[i];assert x['truth']==y['truth'] and x['stratum']==y['stratum']
            def corr(r):return r['prediction']==r['truth'] if r['truth']!='KEY_UNRESOLVED' else None
            def war(r):return r['warrant_status'] in {'WARRANTED_ASSERTION','WARRANTED_UNKNOWN'}
            pair.append(dict(unit_id=i,mechanism_difference=None if corr(x) is None else int(corr(y))-int(corr(x)),warrant_difference=int(war(y))-int(war(x)),baseline_prediction=x['prediction'],ewtar_prediction=y['prediction']))
        out[name]={'baseline':group(list(b.values())),'ewtar':group(list(e.values())),'pairs':pair,'mechanism_gain_loss_tie':dict(Counter('UNRESOLVED' if x['mechanism_difference'] is None else 'GAIN' if x['mechanism_difference']>0 else 'LOSS' if x['mechanism_difference']<0 else 'TIE' for x in pair)),'warrant_gain_loss_tie':dict(Counter('GAIN' if x['warrant_difference']>0 else 'LOSS' if x['warrant_difference']<0 else 'TIE' for x in pair))}
    return dict(scope='One nonrandom OSS control, NOT_BLIND packet-constrained, separate artificial fixture. No p-values, CI, vendor inference or superiority claim.',**out)
if __name__=='__main__':
    rows=json.loads(pathlib.Path(sys.argv[1]).read_text());print(json.dumps(score(rows),indent=2))
