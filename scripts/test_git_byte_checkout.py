"""Check actual local Git autocrlf checkout preserves representative frozen bytes."""
from pathlib import Path
import json
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[1]
def main():
    names=(".gitattributes","README.md","reconstruction/falsification/falsification_matrix.csv")
    data={name:(ROOT/name).read_bytes() for name in names}
    assert b"\r\n" in data[names[2]], "historical CRLF fixture changed"
    assert b"\n" in data[names[1]] and b"\r\n" not in data[names[1]]
    def git(*args,cwd=None):
        return subprocess.check_output(["git",*args],cwd=cwd,stderr=subprocess.PIPE,timeout=30)
    with tempfile.TemporaryDirectory(prefix="palp-git-byte-checkout-") as tmp:
        remote=Path(tmp)/"source";remote.mkdir()
        for name,raw in data.items():
            f=remote/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(raw)
        git("-c","init.defaultBranch=main","init","-q",cwd=remote)
        git("-c","core.autocrlf=false","add",".",cwd=remote)
        git("-c","user.name=Local Fixture","-c","user.email="+("fixture"+"@"+"example.invalid"),
            "commit","-qm","Synthetic local Git checkout control",cwd=remote)
        for setting in ("true","false","input"):
            target=Path(tmp)/setting
            git("-c",f"core.autocrlf={setting}","clone","-q","--no-hardlinks",str(remote),str(target))
            assert all((target/name).read_bytes()==raw for name,raw in data.items()),setting
    print(json.dumps({"status":"PASS","git_configurations":3,"files_per_configuration":len(data),"scope":"actual local Git autocrlf checkout; not a physical Windows test"}))
if __name__=="__main__":main()
