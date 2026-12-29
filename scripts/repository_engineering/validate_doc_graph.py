#!/usr/bin/env python3
"""Verify selected documentation graph paths and closure, not actual vendor topology."""
import argparse,json
from pathlib import Path
def validate(root,graph):
    nodes=graph['nodes'];edges=graph['edges']
    ids={n['id'] for n in nodes}
    if len(ids)!=len(nodes):raise ValueError('duplicate documentation node ID')
    for n in nodes:
        path=Path(n['path'])
        if path.is_absolute() or '..' in path.parts:raise ValueError('unsafe path')
        p=(root/path).resolve()
        if not p.is_relative_to(root) or not p.exists():raise ValueError('missing documentation artifact: '+n['path'])
        if n['state'] not in ('PRESENT_BASELINE','PRESENT_STAGE12'):raise ValueError('unresolved proposed path')
    for e in edges:
        if e['from'] not in ids or e['to'] not in ids or not e['relation']:raise ValueError('unresolved relation')
    if len({(e['from'],e['to'],e['relation']) for e in edges})!=len(edges):raise ValueError('duplicate documentation relation')
    return {'status':'PASS','nodes':len(nodes),'edges':len(edges),'scope':'local documentation navigation and generation dependencies, not runtime topology'}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);a=p.parse_args();root=a.root.resolve();graph=json.loads((root/'docs/documentation_graph.json').read_text())
    print(json.dumps(validate(root,graph)))
if __name__=='__main__':main()
