"""Generate a non-promoting, scoped research sidecar from frozen alternatives."""
from pathlib import Path
import csv,json,hashlib,re
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
BASE='4fbf34e29739aecafc4c31fa670382c6473aecf7'
CUT='2026-08-23'; DATE='2026-12-29'
def read(p):return json.loads(p.read_text())
def rows(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='|'))
def dump(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def h(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
SOURCE=read(ROOT/'evidence/source-index.json'); OBS=read(ROOT/'evidence/observations.json')
G=read(ROOT/'reconstruction/provenance/evidence_graph.json'); N={n['id']:n for n in G['nodes']}; E={(e['source'],e['target']):e['id'] for e in G['edges'] if e['relation']=='derived_from'}
C={x['id']:x for x in read(ROOT/'reconstruction/CLAIMS.json')['claims']}
S={x['id']:x for x in SOURCE['sources']}; O={x['id']:x for x in OBS['observations']}
M=read(ROOT/'reconstruction/system/system_map.json'); I=read(ROOT/'reconstruction/system/interface_matrix.json')['interfaces']
PREG_SHA='f52d81d19939dd5b4f2db7b0f1cc01ffc09459a3724319304eb4fa4a9ce7930a'
assert hashlib.sha256((HERE/'pre_registration.tsv').read_bytes()).hexdigest()==PREG_SHA
def evidence(o):
    n=N[o]; s=n['source_id']
    return dict(observation_id=o,source_id=s,provenance_edge_id=E[o,s],source_url=S[s]['url'],locator=n['locator'],root_id=n['root_id'],review_state=n['review_state'],scope=n['scope'],time=n['time'],relation='CONTEXT_ONLY')
leads=[]
for r in rows(HERE/'leads.tsv'):
    leads.append(dict(id=r['id'],url=r['url'],locator=r['locator'],related_ids=r['targets'].split(','),access_depth=r['access'],description=r['description'],limit=r['limit'],root_id='ROOT-PALANTIR',status='PROPOSED_UNADMITTED',retrieved_date=DATE,historical_cutoff=CUT,publication_date=None,valid_from=None,valid_to=None,scope='Document description only; no verified deployed behavior',historic_deployment_verified=False,claim_status_effect='NONE_AUTOMATIC'))
L={l['id']:l for l in leads}
checks=[]
for r in rows(HERE/'checks.tsv'):
    e=evidence(r['obs']) if r['obs'] else None
    if e: assert e['source_id']==r['source']
    else: assert r['source'] in L
    checks.append(dict(id=r['id'],targets=r['targets'].split(','),test_type='DOCUMENTARY_COUNTEREXAMPLE_TO_STRONGER_PROPOSITION',proposition=r['proposition'],counterevidence=r['counter'],outcome='REFUTED_SCOPED_DOCUMENTARY_ONLY',scope=r['limit'],retrieved_date=DATE,source_id=r['source'] if e else None,observation_id=r['obs'] or None,lead_id=r['source'] if not e else None,source_url=e['source_url'] if e else L[r['source']]['url'],locator=r['locator'],root_id=e['root_id'] if e else L[r['source']]['root_id'],provenance_edge_id=e['provenance_edge_id'] if e else None,admission='EXISTING_CONTEXT' if e else 'PROVISIONAL_NOT_ADMITTED',canonical_claim_effect='NONE_AUTOMATIC',deployment_validity=None,verification='PUBLIC_DOCUMENT_EXCERPT_NOT_RUNTIME'))
# Report observations that can constrain public description, but not settle hidden mechanism.
notes={
'C-001':'Analytical representation; ordinary analysis need not imply a closed action loop. L06-06 proposed.',
'C-002':'Four graphs are conceptual; complementary named views do not identify store topology.',
'C-003':'Loop boundaries are analytical; shared coordinator and exhaustive partition not established.',
'C-004':'Schema and serving concepts documented, separate implementation not established.',
'C-005':'Key mapping is not real-world identity matching; patent context only.',
'C-006':'Documented coordination and backend-specific jobs, private mechanism not established.',
'C-007':'Object backend and query concerns publicly distinguished, physical layout remains unknown.',
'C-008':'S031 p41 and L06-05 p11 transcription hint at a historical cost label; original image verification incomplete, possible common artifact.',
'C-009':'Live and replacement coexistence documented; atomic vs phased visibility orthogonal to coexistence.',
'C-010':'Public queue and query contracts differ; not proof of distinct processes.',
'C-011':'Patent sampling disclosure and query-size estimate do not identify deployed optimizer.',
'C-012':'Different guarantees do not establish physical transports.',
'C-013':'Per-key ordering and checkpoint scope do not imply global transaction or universal replay.',
'C-014':'Pinned libraries documented; concrete internal usage unknown.',
'C-015':'Configured pro-code and session surfaces documented; actor representation not universal internal implementation.',
'C-016':'Session and retrieval descriptions do not establish a generic cross-session read/write lifecycle.',
'C-017':'Published roles and tool scope do not locate enforcement or prove audit completeness.',
'C-018':'Resource versions may vary; lattice axioms not empirically demonstrated.',
'C-019':'Admissible plan set, not unique target; controller mechanism and artifact store unknown.',
'C-020':'Full and diff sync modes documented; peer contracts are distinct from offline app reconciliation.',
'C-021':'Lineage retention policy and managed backup scopes do not establish completed deletion acknowledgements.',
'C-022':'Packaging/release pathways do not identify organizational causal origin.',
'C-023':'Scoped eventual peer visibility excludes a universal immediate-visibility claim, but not every possible scoped transaction.',
'C-024':'L06-01 describes developer-configured choices, L06-04 retirement limitations; default generic routing remains unknown.',
'U-01':'Historical name lead S031 and L06-05; no implementation identified.',
'U-02':'Replacement coexistence not a crash or atomicity guarantee.',
'U-03':'Sampling patent and size estimation are no runtime algorithm witness.',
'U-04':'Eventual peering and branch isolation are scope-specific, cross-store guarantee unknown.',
'U-05':'Retrieval and typed context available; L06-02 overflow limits universal compaction, hidden assembly unresolved.',
'U-06':'Developer configured selection available in L06-01; generic route/fallback unverified.',
'U-07':'Task session state and retrieval do not establish generic durable memory.',
'U-08':'Different documented delivery semantics do not identify internal transport topology.',
'U-09':'Embedded app sync and action peer sync distinct. No concurrent local merge outcome established.',
'U-10':'Release and rollback concepts no exact artifact identity or joint effect reversal.',
'U-11':'Key translation and entity matching distinct; matching mechanism not identified.',
'U-12':'No dated causal or ownership evidence establishing organizational implementation boundary.',
'X13':'Public audit description lead exists; organization export attribution limits scope; completeness/immutability unknown.'}
conceptual={'C-002','C-003','C-010','C-018'}
domain_reviewers={
'palp_06_02': {'C-004','C-005','C-006','C-007','C-008','C-009','C-010','C-011','C-012','C-013','C-014','U-01','U-02','U-03','U-08','U-11'},
'palp_06_03': {'C-015','C-016','C-017','C-024','U-05','U-06','U-07'},
'palp_06_04': {'C-003','C-012','C-018','C-019','C-020','C-021','C-022','C-023','U-04','U-09','U-10','U-12'},
'palp_06_05': {'C-001','C-002','C-021','C-022'},
'palp_06_07': {'X13'}}
cases=[]
for r in rows(HERE/'pre_registration.tsv'):
    i=r['id']; is_c=i in C; canonical=i in N; n=N.get(i)
    inherited=[{'id':e['source'],'statement':N[e['source']]['statement'] if 'statement' in N[e['source']] else N[e['source']].get('label',N[e['source']].get('text','')),'status':'INSUFFICIENT','relation':'INHERITED_ALTERNATIVE_NOT_ADJUDICATED'} for e in G['edges'] if e['target']==i and e['relation']=='alternative_to']
    if is_c:
        orig=C[i]['claim']; base_status=C[i]['status']; ps=C[i]['public_source_ids']; original_alts=C[i]['alternatives']
    elif canonical:
        orig=n['statement'];base_status='UNKNOWN';ps=[e['source'] for e in G['edges'] if e['target']==i and e['relation']=='public_lead']; original_alts=[a['statement'] for a in inherited]
    else:
        orig='Security audit completeness';base_status='UNKNOWN';ps=[];original_alts=[]
    related=[x for x in M['components']+M['opaque_boundaries']+I if i in x.get('unknown_refs',[]) or i in [h['id'] for h in x.get('claim_refs',[])] or x['id']==i]
    obs=sorted({e['observation_id'] for x in related for e in x['evidence']})
    negative=[n['id'] for n in checks if i in n['targets']]
    lead_ids=[l['id'] for l in leads if i in l['related_ids']]
    cases.append(dict(id=i,canonical_status=base_status,canonical_record_hash=h(C[i]) if is_c else h(n) if canonical else None,original_statement=orig,original_alternatives=original_alts,inherited_alternative_nodes=inherited,priority=int(r['priority']),priority_basis='Uncertainty and dependency impact; not a confidence score',axis=r['axis'],epistemic_role='ANALYTICAL_DECOMPOSITION' if i in conceptual else 'EPISTEMIC_LIMIT' if base_status=='UNKNOWN' else 'HISTORICAL_HYPOTHESIS',scope='Public civilian descriptions only; hypothetical mechanism never confirmed by this sidecar',historical_cutoff=CUT,checked_date=DATE,valid_from=None,valid_to=None,version=None,H0=dict(statement='Evidence insufficient to uniquely identify an applicable mechanism; no assertion of its absence.',outcome='INSUFFICIENT'),alternatives=[dict(id=i+'-A',statement=r['a'],prediction=r['a_prediction'],disconfirmation='Scope-matched documented observation incompatible with this prediction; '+r['discriminator'],status='LIVE',qualification='Compatible candidate not confirmed; search cannot establish hidden mechanism.'),dict(id=i+'-B',statement=r['b'],prediction=r['b_prediction'],disconfirmation='Scope-matched documented observation incompatible with this prediction; '+r['discriminator'],status='LIVE',qualification='Compatible candidate not confirmed; search cannot establish hidden mechanism.')],nonexclusive=True,nonexhaustive=True,discriminator=r['discriminator'],method='Frozen registry and graph/context joins; targeted public document reads within specialist reports; only passive future evidence. No per-case vendor experiment.',reviewer_ids=['palp_06_01','palp_06_06','palp_06_07']+sorted(k for k,v in domain_reviewers.items() if i in v and k!='palp_06_07'),outcome='INSUFFICIENT',observed_scope_note=notes[i],canonical_source_context=ps,context_evidence=[evidence(o) for o in obs],system_refs=[x['id'] for x in related],negative_check_ids=negative,provisional_lead_ids=lead_ids,claim_status_effect='NONE_AUTOMATIC',runtime_test='NOT_RUN',confidence=None))
# preserve statuses and writes as sidecar entries rather than a canonical review event.
rowslog=[]
previous=None
for i in sorted(C):
    rowslog.append(dict(id='SR06-'+i,claim_id=i,record_hash=h(C[i]),prior_status=C[i]['status'],after_status=C[i]['status'],prior_statement=C[i]['claim'],after_statement=C[i]['claim'],scope='Supplemental falsification review only, no canonical review or evidence admission',checked_date=DATE,canonical_review_event=False,previous_entry_hash=previous))
    rowslog[-1]['entry_hash']=h(rowslog[-1]); previous=rowslog[-1]['entry_hash']
workbook=dict(baseline_sha=BASE,historical_cutoff=CUT,checked_date=DATE,protocol='No canonical promotions; provisional sources separated; negative checks target stronger scoped statements only.',pre_registration_sha256=PREG_SHA,preregistration_scope='Lead consolidation fixed before lead fresh external reads; independent specialists registered alternatives before their own searches; not a blinded trial. Some specialist findings were already available to lead.',claim_cases=[x for x in cases if x['id'].startswith('C-')],unknown_cases=[x for x in cases if not x['id'].startswith('C-')],provisional_leads=leads,negative_checks=checks,counts=dict(claims=24,legacy_unknowns=12,additional_unknowns=1,alternatives=74,h0=37,documentary_counterexamples=len(checks),provisional_leads=len(leads),canonical_changes=0))
dump(HERE/'unknowns_workbook.json',workbook)
dump(HERE/'claim_revision_log.json',dict(schema_version='1.0',stage='06',baseline_sha=BASE,entry_semantics='Non-promoting supplementary stage log; not EWTAR canonical events',records=rowslog,canonical_review_events_added=0,previous_history_preserved=True))
with (HERE/'falsification_matrix.csv').open('w',newline='') as f:
    fields=['subject','canonical_status','priority','alternative_id','alternative','prediction','disconfirmation','outcome','scope','source_ids','context_observations','provisional_leads','negative_check_ids','runtime_test']
    wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
    for c in cases:
        for a in [dict(id=c['id']+'-H0',statement=c['H0']['statement'],prediction='Available packet leaves compatible rivals',disconfirmation=c['discriminator'],status='INSUFFICIENT')]+c['alternatives']:
            wr.writerow(dict(subject=c['id'],canonical_status=c['canonical_status'],priority=c['priority'],alternative_id=a['id'],alternative=a['statement'],prediction=a['prediction'],disconfirmation=a['disconfirmation'],outcome=a['status'],scope=c['scope'],source_ids=';'.join(c['canonical_source_context']),context_observations=';'.join(e['observation_id'] for e in c['context_evidence']),provisional_leads=';'.join(c['provisional_lead_ids']),negative_check_ids=';'.join(c['negative_check_ids']),runtime_test='NOT_RUN'))
for c in cases:
    p=HERE/'hypothesis_cards'/f"{c['id']}.md"
    content=[f"# {c['id']} — {c['axis']}",'',f"**Inherited status: {c['canonical_status']}.** Sidecar outcome: {c['outcome']}. Priority {c['priority']} (dependency impact, not confidence).",'',c['original_statement'],'',f"H0: {c['H0']['statement']}",'']
    for a in c['alternatives']:content += [f"## {a['id']} — {a['statement']}",f"- Prediction: {a['prediction']}",f"- Disconfirmation: {a['disconfirmation']}",f"- Result: {a['status']} — {a['qualification']}",'']
    content+=['## Scope and next observation',c['observed_scope_note'],c['discriminator'],'', 'Inherited alternatives retained: '+('; '.join(c['original_alternatives']) or 'see stage-05 X13 gap'), 'Canonical contextual sources: '+(', '.join(c['canonical_source_context']) or 'none'), 'Existing observation context: '+(', '.join(e['observation_id']+'/'+e['source_id']+'/'+e['provenance_edge_id'] for e in c['context_evidence']) or 'none'), 'Scoped negative checks: '+(', '.join(c['negative_check_ids']) or 'none'), 'Provisional lead IDs: '+(', '.join(c['provisional_lead_ids']) or 'none'), '', 'Alternatives may overlap and are not exhaustive. A scoped negative is not a canonical claim refutation. Historical applicability, real implementation and deployment interval UNKNOWN. No runtime test.']
    p.write_text('\n'.join(content)+'\n')
lines=['# Negative findings — documentary scope only','', 'A stronger interpretation can be contradicted by a public document without refuting the actual registered hypothesis. No vendor runtime was exercised and none of these implies the opposite mechanism is deployed. Proposed leads remain unadmitted. All sources share a conservative vendor root.','']
for n in checks:
    lines += [f"## {n['id']} — {n['outcome']}",f"- **Stronger proposition:** {n['proposition']}",f"- **Counterevidence:** {n['counterevidence']}",f"- **Limit:** {n['scope']}",f"- **Source:** [{n['source_id'] or n['lead_id']}]({n['source_url']}) · {n['locator']} · {DATE}; {n['admission']}",f"- **Related subjects, not refuted claims:** {', '.join(n['targets'])}",'']
lines += ['## Null results','No visual verification of the Highbury screenshot: root tool returned inaccessible S031, specialist had indexed transcription only and Q2 screenshot failed. Name lead remains provisional. On all 37 subjects mechanism identification remains insufficient. No result is not proof of absence.']
(HERE/'negative_findings.md').write_text('\n'.join(lines)+'\n')
print(workbook['counts'])
