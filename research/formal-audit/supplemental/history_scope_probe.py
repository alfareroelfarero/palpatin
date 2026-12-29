"""Show a finite history bound monitor does not specify exact historical retrieval."""
import pathlib,tempfile,subprocess,json
root=pathlib.Path(__file__).resolve().parents[3]
p=root/'research/unified-core-joint-model.mjs'
text=p.read_text()
old='mut==="history"?s.v:1'; new='mut==="history"?s.v:0'
assert text.count(old)==1
with tempfile.TemporaryDirectory() as d:
    f=pathlib.Path(d)/'history-lower-bound.mjs';f.write_text(text.replace(old,new))
    a=subprocess.run(['node',str(f)],check=True,capture_output=True,text=True)
    records=json.loads(a.stdout)
assert records[0]['violation'] is None and records[0]['discovered']==3408 and records[0]['edges']==14168
print(json.dumps(records,indent=2))
