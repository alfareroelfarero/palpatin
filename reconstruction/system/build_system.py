"""Generate scope-bounded descriptive sidecar, never modify the canonical graph."""
import csv,json,pathlib,re,html
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
G=json.loads((ROOT/'reconstruction/provenance/evidence_graph.json').read_text())
N={n['id']:n for n in G['nodes']}
E={(e['source'],e['target']):e['id'] for e in G['edges'] if e['relation']=='derived_from'}
BASE='2971c0444929fdd96028a2a341fa81e3a8462f69'
def rows(name):
    with (HERE/name).open() as f: return list(csv.DictReader(f,delimiter='|'))
def split(s): return s.split(',') if s else []
def dump(path,d): path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def evidence(ids):
    out=[]
    for i in ids:
        n=N[i]; s=N[n['source_id']]
        out.append(dict(observation_id=i,source_id=s['id'],provenance_edge_id=E[i,s['id']],root_id=n['root_id'],review_state=n['review_state'],scope=n['scope'],locator=n['locator'],source_url=s['locator']['external_url'],time=n['time'],source_limit=n['limit'],relation='CONTEXT_ONLY' if i=='O-036' else 'DOCUMENT_DESCRIPTION_ONLY'))
    return out
def context(r):
    ev=evidence(split(r.get('obs','')))
    return dict(evidence=ev,claim_refs=[dict(id=i,status=N[i]['verification_status'],association='CONTEXT_ONLY') for i in split(r.get('claims',''))],unknown_refs=split(r.get('unknowns','')),source_snapshot_date='2026-12-27',historical_cutoff='2026-08-23',deployment_valid_from=None,deployment_valid_to=None,deployment_version=None,physical_topology='UNKNOWN',vendor_implementation_status='UNKNOWN',evidence_effect='NONE_AUTOMATIC')
groups=[]
for line in (HERE/'groups.tsv').read_text().splitlines():
    i,name,product,obs=line.split('|')
    groups.append(dict(id=i,level='L1',name=name,product_scope=product,epistemic_kind='RECONSTRUCTION',status='INFERRED_LOGICAL_GROUP_ONLY',origin='RESEARCH_SYNTHESIS',**context({'obs':obs})))
actors=[dict(id=i,level='L0',name=n,epistemic_kind='UNKNOWN' if i=='A04' else 'RECONSTRUCTION',status='ILLUSTRATIVE_ONLY',origin='ILLUSTRATIVE',**context({})) for i,n in [('A01','Fictional office inventory operator / external record provider'),('A02','Fictional software maintainer'),('A03','Illustrative managed environment'),('A04','Illustrative peer enrollment (actual configuration unknown)')]]
components=[]
for r in rows('catalog.tsv'):
    common=context(r)
    components.append(dict(id=r['id'],level='L2',group=r['group'],name=r['name'],epistemic_kind='FACT',status='DOCUMENT_DESCRIPTION_ONLY' if all(o['review_state']=='PUBLISHED_CONTRACT_OBSERVED' for o in common['evidence']) else 'PROPOSED_DESCRIPTION_ONLY',origin='VENDOR_PUBLIC',owner='Logical product capability; actual durable owner UNKNOWN',what=r['what'],why=r['why'],example='Fictional office-supply inventory or its software administration only; see scoped illustrative views.',inputs=r['inputs'],process=r['process'],outputs=r['outputs'],state=r['state'],failure=r['failure'],lifecycle=r['lifecycle'],alternatives=[r['alternative']],falsifier=r['falsifier'],unknown='Private implementation, physical placement and deployment-specific version/validity not established.',**common))
# Every inherited open question remains explicit, no new mechanism from historical claims.
unknown=[]
for i in sorted(n for n in N if re.fullmatch(r'U-\d\d',n)):
    n=N[i]
    unknown.append(dict(id='X'+i[2:],level='L2',group='OPAQUE',name=n['statement'],epistemic_kind='UNKNOWN',status='UNKNOWN',origin='RESEARCH_SYNTHESIS',owner='UNKNOWN',what='Unresolved boundary; not an identified service.',why='Prevent unsupported inference.',example='Not instantiated in the sample.',inputs='UNKNOWN',process='UNKNOWN',outputs='UNKNOWN',state='UNKNOWN',failure='UNKNOWN',lifecycle='UNKNOWN',alternatives=['See inherited open question; none asserted.'],falsifier=n['discriminator'],unknown=n['statement'],**context({'unknowns':i})))
unknown.append(dict(id='X13',level='L2',group='OPAQUE',name='Security audit completeness',epistemic_kind='UNKNOWN',status='UNKNOWN',origin='RESEARCH_SYNTHESIS',owner='UNKNOWN',what='Logging and workflow visibility do not prove security audit completeness or immutability.',why='Distinguish diagnostic observations from complete audit guarantees.',example='Fictional inventory log is not a full security audit.',inputs='UNKNOWN',process='UNKNOWN',outputs='UNKNOWN',state='UNKNOWN',failure='UNKNOWN',lifecycle='UNKNOWN',alternatives=['Partial diagnostics or wider separate audit coverage.'],falsifier='Version-specific public coverage and retention guarantees.',unknown='No admitted complete audit guarantee.',**context({'obs':'O-062,O-090,O-108','claims':'C-017,C-021'})))
# L0/L1 are analytical grouping, not a physical deployment claim.
interfaces=[]
for r in rows('interfaces.tsv'):
    kind={'DOCUMENTED_CONTRACT':'FACT','BOUNDED_RECONSTRUCTION':'RECONSTRUCTION','ILLUSTRATIVE':'RECONSTRUCTION','UNKNOWN':'UNKNOWN'}[r['type']]
    interfaces.append(dict(id=r['id'],source=r['from'],target=r['to'],type=r['type'],epistemic_kind=kind,origin={'DOCUMENTED_CONTRACT':'VENDOR_PUBLIC','BOUNDED_RECONSTRUCTION':'RESEARCH_SYNTHESIS','ILLUSTRATIVE':'ILLUSTRATIVE','UNKNOWN':'RESEARCH_SYNTHESIS'}[r['type']],status={'DOCUMENTED_CONTRACT':'DOCUMENT_DESCRIPTION_ONLY','BOUNDED_RECONSTRUCTION':'HYPOTHESIS','ILLUSTRATIVE':'ILLUSTRATIVE_ONLY','UNKNOWN':'UNKNOWN'}[r['type']],payload=r['payload'],scope=r['scope'],failure=r['failure'],transaction_boundary='UNKNOWN',**context(r)))
for c in components+unknown:
    c['relations']=[e['id'] for e in interfaces if c['id'] in (e['source'],e['target'])]
# Include all claim references as contextual, not new canonical supports.
links={i:sorted(n['id'] for n in components+unknown+interfaces if i in [x['id'] for x in n['claim_refs']]) for i in sorted(n for n in N if re.fullmatch('C-\\d{3}',n))}
data=dict(schema_version='1.0',baseline_sha=BASE,historical_cutoff='2026-08-23',source_snapshot_date='2026-12-27',scope='Public document descriptions and civilian logical capabilities; not production topology, implementations or deployment guarantees.',actors=actors,groups=groups,components=components,opaque_boundaries=unknown,claim_crosswalk=links,counts=dict(actors=len(actors),groups=len(groups),components=len(components),opaque_boundaries=len(unknown),interfaces=len(interfaces)))
dump(HERE/'system_map.json',data)
dump(HERE/'interface_matrix.json',dict(schema_version='1.0',baseline_sha=BASE,interfaces=interfaces))
def mdref(e): return f"[{e['observation_id']}]({e['source_url']}) / {e['source_id']} / {e['provenance_edge_id']} ({e['review_state']})"
lines=['# Logical component catalog / Каталог логических компонентов','', 'These are projections of public descriptions, not an internal service list. All private owner, version and deployment validity fields remain UNKNOWN. A proposed source observation remains proposed. See machine-readable [system map](system_map.json) and [interface matrix](interface_matrix.json).','']
for c in components+unknown:
    lines += [f"## {c['id']} — {c['name']}",'',f"**{c['epistemic_kind']} / {c['status']} / {c['origin']}.**",'']
    for k in ('what','why','example','owner','inputs','process','outputs','state','failure','lifecycle','unknown','falsifier'):
        lines.append(f"- **{k}:** {c[k]}")
    lines += ['- **Alternatives:** '+'; '.join(c['alternatives']),'- **Relationships:** '+(', '.join(c['relations']) or 'none asserted'),'- **Evidence:** '+('; '.join(mdref(e) for e in c['evidence']) or 'No admitted specific mechanism evidence.'),'- **Claim context only:** '+(', '.join(x['id'] for x in c['claim_refs']) or 'none'),'- **Unknown references:** '+(', '.join(c['unknown_refs']) or 'physical/private boundary remains UNKNOWN'), '']
(HERE/'component_catalog.md').write_text('\n'.join(lines)+'\n')
v=HERE/'architecture_views'
v.mkdir(exist_ok=True)
def mm(name,title,body):
    (v/name).write_text('# '+title+'\n\nLogical view, not physical topology. D = documented description, R = reconstruction, I = illustration, U = unknown. All arrows reference the interface matrix; dotted associations are not calls.\n\n```mermaid\nflowchart TB\n'+body+'\n```\n')
mm('L0_context.md','L0 — Civilian context','''    A01["A01 Office inventory operator [I]"] -. "I01 I" .-> V01["V01 Connectivity"]
    A02["A02 Software maintainer [I]"] -. "I21 I" .-> V18["Software release capabilities"]
    V18 -. "I22 U" .-> V19["Apollo logical delivery"]
    V19 -. "I23 I" .-> A03["A03 Illustrative environment"]
    V20["V20 Peering interface"] -. "I24/I25 D" .-> A04["A04 Peer context [U]"]
    A04 -. "I26 D" .-> V20''')
# explicit group containment (NOT edges)
l=['    subgraph logical["Analytical capability groups (no physical boundary)"]']
for g in groups:
    l.append(f'      subgraph {g["id"]}["{g["id"]} {g["name"]}"]')
    for c in components:
        if c['group']==g['id']: l.append(f'        {c["id"]}["{c["id"]} {c["name"]}"]')
    l.append('      end')
l+=['    end','    OPAQUE["X01–X13: Unknown internals; not physical nodes"]']
mm('L1_capabilities.md','L1 — Capability decomposition','\n'.join(l))
def view(name,title,ids):
    sel=[x for x in interfaces if x['id'] in ids]; alln={x['id']:x for x in actors+components}
    used=sorted({x[k] for x in sel for k in ('source','target')})
    l=[f'    {i}["{i} {alln[i]["name"]}"]' for i in used]
    for e in sel:
        tag={'DOCUMENTED_CONTRACT':'D','BOUNDED_RECONSTRUCTION':'R','ILLUSTRATIVE':'I','UNKNOWN':'U'}[e['type']]
        l.append(f'    {e["source"]} -. "{e["id"]} {tag}" .-> {e["target"]}')
    mm(name,title,'\n'.join(l))
view('L2_data.md','L2 — Data and object contracts', ['I01','I02','I03','I04','I05','I06','I07','I12','I13','I14','I19','I20','I28','I33'])
view('L2_operation.md','L2 — Illustrative civilian business-operation loop',['I08','I09','I10','I11','I15','I16','I17','I18','I29','I30','I31','I34','I36'])
view('L2_delivery.md','L2 — Separate software delivery loop',['I21','I22','I23','I35'])
view('L2_sharing.md','L2 — Peer and disconnected interfaces',['I24','I25','I26','I27','I32'])
matrix=['# Interface matrix — logical relations','', 'D = documented description; R = bounded reconstruction; I = illustrative sequence; U = unknown. Not internal network calls or a verified transaction domain. See [JSON](interface_matrix.json) for exact evidence and time fields.','', '| ID | From → to | Type | Payload | Scope / limit | Evidence |','|---|---|---|---|---|---|']
for e in interfaces:
    cells=[e['id'],f"{e['source']} → {e['target']}",e['type'],e['payload'],e['scope'],', '.join(o['observation_id']+' / '+o['source_id'] for o in e['evidence']) or 'UNKNOWN']
    matrix.append('| '+' | '.join(c.replace('|','/').replace('\n',' ') for c in cells)+' |')
(HERE/'interface_matrix.md').write_text('\n'.join(matrix)+'\n')
print(data['counts'])
