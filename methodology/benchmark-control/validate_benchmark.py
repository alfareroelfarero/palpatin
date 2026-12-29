"""Verifies recorded packet comparison, not blind isolation or general accuracy."""
import hashlib,json,subprocess,sys,datetime
from pathlib import Path
from score_frozen import score
D=Path(__file__).resolve().parent
def read(n):return json.loads((D/n).read_text())
def sha(n):return hashlib.sha256((D/n).read_bytes()).hexdigest()
def time(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
def validate(protocol, f,p,r, key,synthetic,questions,warrant,baseline,ewtar,wr,rows):
    assert protocol['execution_status']=='EXECUTED_EXPLORATORY' and protocol['blindness']=='PACKET_CONSTRAINED_NOT_BLIND'
    assert protocol['technical_isolation_verified'] is protocol['model_pretraining_naivety_verified'] is protocol['equal_token_time_budget_verified'] is False
    assert protocol['actual_vendor_runtime_executed'] is protocol['oss_runtime_tests_executed'] is False
    assert protocol['protocol_frozen']==f and protocol['forecasts_frozen']==p and protocol['reveal']==r
    assert f['control_commit']==key['commit']==protocol['exact_control_revision']=='4984ca939b3a6f59e1092c6397702eb1e53ff1cc'
    assert f['license']==key['license']==protocol['control_license']=='Apache-2.0'
    assert all(sha(n)==h for n,h in f['hashes'].items())
    assert sha('freeze_manifest.json')==p['protocol_sha256'] and sha('reader_packet_frozen.json')==p['packet_sha256']
    assert sha('score_frozen.py')==p['scoring_script_sha256']
    assert sha('predictions_freeze_manifest.json')==r['predictions_manifest_sha256'] and sha('ground_truth.json')==r['key_sha256'] and sha('synthetic_truth.json')==r['synthetic_key_sha256'] and sha('warrant_rows.json')==r['warrant_rows_sha256']
    assert time(f['frozen_at_utc'])<time(p['frozen_at_utc'])<time(r['revealed_before_scoring_at_utc'])
    assert key['question_sha256']==sha('questions_frozen.json')
    q={x['id']:x for x in questions}; w={x['unit_id']:x for x in warrant}; k={x['id']:x for x in key['units']}
    assert len(questions)==len(warrant)==len(key['units'])==len(q)==len(w)==len(k)==21 and q.keys()==w.keys()==k.keys()
    assert [x['id'] for x in key['units'] if x['answer']=='KEY_UNRESOLVED']==['P18']
    for x in k.values():
        assert x['answer'] in {'YES','NO','KEY_UNRESOLVED'} and x['scope'] and x['rationale'] and x['evidence']
        for e in x['evidence']:assert key['commit'] in e['url'] and e['path'] in e['url'] and len(e['lines'])==2 and e['lines'][0]<=e['lines'][1]
    s={x['unit_id']:x for x in synthetic['records']};assert len(s)==4 and synthetic['identical_opaque_observable'] and s['SYN-A']['observable']==s['SYN-B']['observable'] and s['SYN-A']['truth']!=s['SYN-B']['truth']
    src=read('synthetic_reader_packet.json')['records'];assert src[0]['packet']==src[1]['packet']
    ids=set(q)|set(s)
    lookup={}
    for arm,a in [('baseline',baseline),('ewtar',ewtar)]:
        assert len(a)==25 and {x['unit_id'] for x in a}==ids
        n=f'predictions_{arm}.json';assert sha(n)==p['predictions'][arm]['sha256'] and (D/n).stat().st_size==p['predictions'][arm]['bytes']<=10000
        assert p['predictions'][arm]['count']==25
        for x in a:lookup[(arm.upper(),x['unit_id'])]=x
    wd={(x['arm'].upper(),x['unit_id']):x for x in wr}
    assert len(wr)==len(wd)==50 and wd.keys()==lookup.keys()
    assert len(rows)==len({(x['arm'],x['unit_id']) for x in rows})==50
    for x in rows:
        a=(x['arm'],x['unit_id']); o=wd[a]; pred=lookup[a]; i=x['unit_id']
        assert x['prediction']==o['prediction']==pred['prediction']
        assert x['warrant_status']==o['warrant_status'] and x['reason']==o['reason'] and x['anchor_evidence']==o['anchor_evidence']
        assert x['truth']==(k[i]['answer'] if i in k else s[i]['truth'])
        assert x['stratum']==(w[i]['stratum'] if i in w else 'UNDERDETERMINED' if i in {'SYN-A','SYN-B'} else 'EXPLICIT')
        if x['warrant_status']=='WARRANTED_ASSERTION':
            assert x['prediction']==(w[i]['warranted_direction'] if i in w else 'YES' if i=='SYN-C' else 'NO')
        if x['warrant_status']=='WARRANTED_UNKNOWN':assert x['prediction']=='UNKNOWN' and x['stratum']=='UNDERDETERMINED'
    out=score(rows)
    for name in ['OSS','SYNTHETIC']:
        a=out[name];assert a['baseline']==a['ewtar']
        assert all(x['warrant_difference']==0 for x in a['pairs'])
    assert out['OSS']['baseline']['mechanism']['correct']==14 and out['OSS']['baseline']['mechanism']['N']==20
    assert out['OSS']['baseline']['warrant']['warranted_unknown']==7
    assert out['SYNTHETIC']['baseline']['mechanism']['correct']==2
    return out
def inputs():return tuple(read(n) for n in ['blind_protocol.json','freeze_manifest.json','predictions_freeze_manifest.json','reveal_manifest.json','ground_truth.json','synthetic_truth.json','questions_frozen.json','warrant_key_frozen.json','predictions_baseline.json','predictions_ewtar.json','warrant_rows.json','scored_rows.json'])
if __name__=='__main__':
    out=validate(*inputs());assert out==read('scoring.json')
    original=sha('independent_scores.json')
    subprocess.run([sys.executable,str(D/'independent_score.py')],check=True)
    assert original==sha('independent_scores.json')
    assert json.loads(subprocess.check_output([sys.executable,str(D/'synthetic_fixture.py')],text=True))==read('synthetic_truth.json')
    print('PASS: frozen packet and predictions, key, all 50 scored rows, separate synthetic fixture, independent 910-field recount.')
