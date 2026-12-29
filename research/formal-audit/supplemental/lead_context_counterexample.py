"""Finite two-state decision example, exact rational arithmetic; not vendor evidence."""
from fractions import Fraction
import json
records=[]
for wrong_loss in [1,10]:
    stop=Fraction(wrong_loss,2)
    acquire=Fraction(1,1) # perfect observation, zero remaining terminal loss
    records.append(dict(wrong_loss=wrong_loss,prior=['1/2','1/2'],current_tied_optimal_actions=[0,1],acquisition_cost='1',acquisition_kernel='perfect observation',stop_loss=str(stop),acquire_loss=str(acquire),optimal='STOP' if stop<=acquire else 'ACQUIRE',optimal_loss=str(min(stop,acquire))))
assert records[0]['optimal']=='STOP' and records[1]['optimal']=='ACQUIRE'
print(json.dumps(dict(scope='OWN_DESIGN finite fair bit; differing terminal loss despite identical observation and current action set',cases=records),indent=2))
