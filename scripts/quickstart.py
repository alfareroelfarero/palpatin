#!/usr/bin/env python3
"""Run the active, deterministic CARTON-DEMO simulator and print its human-readable result."""
from pathlib import Path
import argparse, json, os, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lang', choices=('en','ru'), default='en')
    parser.add_argument('--json', action='store_true',help='show active v2 simulator output')
    a=parser.parse_args()
    raw=subprocess.check_output([sys.executable,'-X','utf8',str(ROOT/'docs/agent-lifecycle/scenario_simulator/simulate_v2.py')],cwd=ROOT,env={**os.environ,'PYTHONIOENCODING':'utf-8'})
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    d=json.loads(raw)
    assert d['scope']=='ILLUSTRATIVE_SYNTHETIC_ONLY' and d['state']=='COMPLETED'
    assert [e['transition'] for e in d['events']]==[f'T{i:02}' for i in range(1,19)]
    assert d['production_writes']==d['canonical_registry_writes']==0 and not d['vendor_runtime_tested']
    wait=d['comparison']['WAIT'];split=d['comparison']['SIMULATED_SPLIT']
    if a.json: print(raw.decode('utf-8').rstrip()); return
    ru=a.lang=='ru'
    print('PALPATINE / CARTON-DEMO')
    print('18 шагов; условные данные, локальная симуляция' if ru else '18 steps; synthetic inputs, local simulation')
    for key,row in [('WAIT',wait),('SPLIT',split)]:
        print(f"{key:5} | h72: {row['h72']['stock_after_receipt']:>3} | h96: {row['h96']['stock_after_receipt']:>3} | "+('дефицит: ' if ru else 'unmet: ')+str(row['h96']['unmet_demand_cumulative']))
    print('Реальные записи: 0. Закрытая система не тестировалась.' if ru else 'Real writes: 0. No closed-system test.')
if __name__=='__main__':main()
