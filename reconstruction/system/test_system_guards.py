from validate_system import validate,read,HERE,ROOT
from copy import deepcopy
m=read(HERE/'system_map.json'); im=read(HERE/'interface_matrix.json'); g=read(ROOT/'reconstruction/provenance/evidence_graph.json')
def run(name,fn):
    a,b,c=deepcopy((m,im,g)); fn(a,b,c)
    try: validate(a,b,c)
    except (AssertionError,KeyError): print(name,'rejected'); return
    raise AssertionError('guard failed '+name)
run('physical guess',lambda a,b,c:a['components'][0].update(physical_topology='confirmed cluster'))
run('backdated deployment',lambda a,b,c:a['components'][0].update(deployment_valid_from='2026-08-23'))
run('missing evidence',lambda a,b,c:b['interfaces'][2].update(evidence=[]))
run('wrong provenance edge',lambda a,b,c:a['components'][0]['evidence'][0].update(provenance_edge_id='E-0001'))
run('wrong source',lambda a,b,c:a['components'][0]['evidence'][0].update(source_id='S-001'))
run('promoted claim',lambda a,b,c:a['components'][0]['claim_refs'][0].update(status='CONFIRMED'))
run('promoted observation',lambda a,b,c:a['components'][0]['evidence'][0].update(review_state='PUBLISHED_CONTRACT_OBSERVED'))
run('global transaction',lambda a,b,c:b['interfaces'][0].update(transaction_boundary='GLOBAL_ACID'))
run('unknown bridge becomes fact',lambda a,b,c:b['interfaces'][21].update(epistemic_kind='FACT'))
run('fake endpoint',lambda a,b,c:b['interfaces'][0].update(target='V99'))
run('erase inherited unknown',lambda a,b,c:a['opaque_boundaries'][0].update(unknown_refs=[]))
run('erase claim crosswalk',lambda a,b,c:a['claim_crosswalk'].update({'C-001':[]}))
run('duplicate id',lambda a,b,c:a['components'][1].update(id=a['components'][0]['id']))
run('scope erased',lambda a,b,c:a['components'][0]['evidence'][0].update(scope=''))
run('new private facts',lambda a,b,c:a['components'][0].update(vendor_implementation_status='CONFIRMED'))
print('15/15 negative controls pass; these tests check representation, not external architecture.')
