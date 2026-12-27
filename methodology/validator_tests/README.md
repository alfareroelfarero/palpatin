# Reproduce the formal EWTAR guards

These tools verify the public 1.3 baseline projection and conservative semantic review guards. They do not access a vendor deployment, certify external truth, independently prove a witness's truthfulness or verify general inference engines.

Tested with Python 3.12 and jsonschema 4.26.0. Use a disposable virtual environment if the dependency is not already installed.

From the repository root:

```sh
python3 -m pip install -r methodology/validator_tests/requirements.txt
python3 methodology/validator_tests/check_rules_schema.py
python3 methodology/validator_tests/migrate.py . /tmp/ewtar-baseline.json
python3 methodology/validator_tests/validate.py /tmp/ewtar-baseline.json --baseline .
python3 methodology/validator_tests/test_guards.py . /tmp/ewtar-test-results.json
python3 scripts/test-investigation-guards.py
```

The migration is deterministic and materializes a typed sidecar on demand; the original registries are not overwritten. The original source and observation records are embedded as immutable legacy objects in this generated sidecar, not duplicated in the repository. New review events may append; prior scope/proposition records and events must not be edited or deleted. To check a review-history extension, also pass `--previous` pointing to the previously verified sidecar. Retain the prior hash and snapshot outside the mutable working data. A hash chain protects represented history only relative to such an independently retained previous snapshot; it is not authenticity or identity proof.

Synthetic fixtures appended by the test script are not actual source observations, and do not alter any persistent research status.

Local regression result for this candidate: 31/31 sidecar controls (9 accepted expected fixtures, 22 rejected invalid fixtures), cross-schema/rule consistency (3 axes, 49 transition pairs), 9/9 original-register negative controls. These are local bounded checks, not a measured research accuracy or vendor deployment test.
