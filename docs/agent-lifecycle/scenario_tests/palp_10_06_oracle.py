#!/usr/bin/env python3
"""Independent closed-scope CARTON-DEMO accounting oracle. No simulator imports, no writes."""
from pathlib import Path
import argparse
import hashlib
import json

def expect(fixture):
    assert fixture['scenario_id'] == 'CARTON-DEMO'
    assert fixture['simulation_only'] is True
    assert fixture['production_side_effect_authority'] is False
    q0, demand, horizon = (fixture[k] for k in ('t0_stock','demand_sheets_per_hour','comparison_horizon_hours'))
    assert (q0,demand,horizon) == (720,10,96)
    out = {}
    for branch in fixture['alternative_schedules']:
        arrivals = sorted((r['hour'],r['quantity']) for r in branch['receipts'])
        assert sum(q for _,q in arrivals) == 960
        # Independently express cumulative lost demand as the running positive
        # maximum of shortage before each receipt (demand never backfilled).
        # For arbitrary h, the maximum since the preceding receipt is at h.
        rows = []
        for h in range(horizon+1):
            received_before_h = sum(q for t,q in arrivals if t<h)
            received_at_h = sum(q for t,q in arrivals if t==h)
            preceding_boundaries = sorted({0,h} | {t for t,q in arrivals if t<=h})
            unmet = max(0,*(t*demand-q0-sum(q for a,q in arrivals if a<t) for t in preceding_boundaries))
            before = q0+received_before_h-h*demand+unmet
            assert before >= 0
            rows.append(dict(hour=h,stock_before_receipt=before,receipt=received_at_h,
                             stock_after_receipt=before+received_at_h,unmet_demand_cumulative=unmet))
        out[branch['id']]=rows
    assert out['WAIT'][72]['stock_after_receipt'] == 0
    assert out['WAIT'][96]['stock_after_receipt'] == 960
    assert out['WAIT'][96]['unmet_demand_cumulative'] == 240
    assert out['SIMULATED_SPLIT'][72]['stock_after_receipt'] == 480
    assert out['SIMULATED_SPLIT'][96]['stock_before_receipt'] == 240
    assert out['SIMULATED_SPLIT'][96]['stock_after_receipt'] == 720
    assert out['SIMULATED_SPLIT'][96]['unmet_demand_cumulative'] == 0
    return out

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('fixture',type=Path)
    parser.add_argument('--all-hours',action='store_true')
    a=parser.parse_args()
    raw=a.fixture.read_bytes(); f=json.loads(raw); out=expect(f)
    checkpoints={k:[rows[h] for h in (0,24,48,72,96)] for k,rows in out.items()}
    assert checkpoints==f['checkpoint_results']
    print(json.dumps(dict(status='PASS',scope='independent arithmetic only',fixture_sha256=hashlib.sha256(raw).hexdigest(),
                          hourly_states=len(out)*97,checkpoint_field_values=50,checkpoint_results=checkpoints,
                          **({'hourly_results':out} if a.all_hours else {})),indent=2))
