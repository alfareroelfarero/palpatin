from validate_formal_audit import validate,inputs
from copy import deepcopy
base=inputs()
def test(name,mutate):
 a=list(deepcopy(base));mutate(a)
 try:validate(*a)
 except (AssertionError,KeyError):print(name,'rejected');return
 raise AssertionError('Guard failed: '+name)
test('missing model',lambda a:a[0]['models'].pop())
test('wrong model ID',lambda a:a[0]['models'][0].update(id='M-999'))
test('invented proof',lambda a:a[0]['models'][0].update(proof_status='GENERAL_PROOF'))
test('vendor attribution',lambda a:a[0]['models'][0].update(origin='VENDOR_PUBLIC'))
test('deployment inference',lambda a:a[0]['models'][0].update(historical_deployment_verified=True))
test('wrong source hash',lambda a:a[0]['models'][0].update(source_sha256='0'*64))
test('wrong output hash',lambda a:a[0]['models'][0].update(stdout_sha256='0'*64))
test('wrong runtime',lambda a:a[1]['actual_runtime'].update(node='v99'))
test('fake result status',lambda a:a[1]['models'][0].update(status='FAIL'))
test('supplemental source tamper',lambda a:a[-1][0].update(source_sha256='0'*64))
test('supplemental production scope',lambda a:a[-1][0].update(scope='PRODUCTION'))
test('supplemental missing',lambda a:a[-1].pop())
print('12/12 negative integrity/scope guards pass.')
