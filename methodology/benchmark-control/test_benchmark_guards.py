from validate_benchmark import validate,inputs
from copy import deepcopy
base=inputs()
def test(name,mutate):
 a=list(deepcopy(base));mutate(a)
 try:validate(*a)
 except (AssertionError,KeyError):print(name,'rejected');return
 raise AssertionError('Guard failed '+name)
test('exaggerated blinding',lambda a:a[0].update(blindness='BLIND'))
test('invented equal budgets',lambda a:a[0].update(equal_token_time_budget_verified=True))
test('wrong revision',lambda a:a[4].update(commit='other'))
test('prediction freeze drift',lambda a:a[2].update(packet_sha256='wrong'))
test('key removed',lambda a:a[4]['units'].pop())
test('unresolved forced',lambda a:next(x for x in a[4]['units'] if x['id']=='P18').update(answer='NO'))
test('drop prediction',lambda a:a[8].pop())
test('changed prediction',lambda a:a[8][0].update(prediction='YES'))
test('changed frozen warrant',lambda a:a[10][0].update(warrant_status='UNSUPPORTED'))
test('changed scored row',lambda a:a[11][0].update(truth='YES' if a[11][0]['truth']=='NO' else 'NO'))
test('synthetic opaque truth conflated',lambda a:a[5]['records'][1].update(truth=a[5]['records'][0]['truth']))
test('synthetic merged by wrong unit',lambda a:a[11][-1].update(unit_id='P01'))
print('12/12 negative integrity/scope guards pass.')
