#!/usr/bin/env python3
import json,itertools
from pathlib import Path
from jsonschema import Draft202012Validator
r=Path(__file__).resolve().parents[1];s=json.load(open(r/'epistemic_schema.json'));rules=json.load(open(r/'claim_transition_rules.json'));Draft202012Validator.check_schema(s);defs=s['$defs'];axes=rules['kind_origin_rules']['axes'];
for k in ('epistemic_kind','origin','verification_status'):assert set(axes[k])==set(defs[k]['enum']),k
assert set(rules['events'])==set(defs['claim_review_event']['properties']['event_type']['enum'])
assert set(rules['evidence_relation_classes'])==set(defs['edge']['properties']['relation']['enum'])
statuses=set(rules['statuses']);edges=rules['allowed_transitions'];assert len(edges)==49 and {(r['from'],r['to']) for r in edges}==set(itertools.product(statuses,repeat=2));w=set(rules['witness_semantics'])
for x in edges:
 assert set(x['required_target_witnesses'])==set(rules['statuses'][x['to']]['required_witnesses'])
 assert set(x['required_target_witnesses'])<=w and set(x['allowed_events'])<=set(rules['events'])
print(json.dumps({'status':'PASS','axes':3,'events':len(rules['events']),'relation_classes':len(rules['evidence_relation_classes']),'transition_edges':len(edges),'witness_defs':len(w)}))
