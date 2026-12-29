import hashlib,json,pathlib,subprocess,sys
D=pathlib.Path(__file__).resolve().parent
r=subprocess.run([sys.executable,str(D/'stats_recount.py'),str(D.parents[1])],capture_output=True,check=True)
expected=(D/'stats_recount.json').read_bytes()
if r.stdout!=expected:raise AssertionError('independent statistic recount changed')
print(json.dumps({'status':'PASS','recount_sha256':hashlib.sha256(expected).hexdigest(),'scope':'frozen scores and independent finite enumeration; no fresh predictions'}))
