from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
import unittest

from temporal import Evidence, Scope, Query, Mode, assess, parse_utc, utc_day


def timestamp(year, month=1, day=1, hour=0):
    return datetime(year, month, day, hour, tzinfo=timezone.utc)


class TemporalTests(unittest.TestCase):
    def setUp(self):
        self.scope = Scope("catalog", "v2", "public", "retention-contract", "documented")
        self.base = Evidence(
            "DOC-A", "sha256:example-complete-revision", "section-4", self.scope,
            publication_at=timestamp(2020), publicly_available_at=timestamp(2020),
            acquired_at=timestamp(2021), reviewed_at=timestamp(2021, 2),
            valid_from=timestamp(2020), valid_to=timestamp(2023),
            immutable_verified=True, public_availability_verified=True,
            validity_verified=True, admitted=True,
        )
        self.q = Query(self.scope, timestamp(2022), timestamp(2024), at=timestamp(2021))

    def test_exact_timestamp_and_day(self):
        self.assertEqual(parse_utc("2024-02-29T00:00:00Z"),
                         parse_utc("2024-02-29T00:00:00+00:00"))
        self.assertEqual(parse_utc("2024-02-29T00:00:00.123456Z").microsecond, 123456)
        self.assertEqual(utc_day("2024-02-29"), (timestamp(2024, 2, 29), timestamp(2024, 3, 1)))
        for malformed in ("2024-02-29", "2024-02-29T00:00:00",
                          "2024-02-29T00:00:00+01:00", "2024-02-29T00:00:00.1234567Z",
                          "2024-02-30T00:00:00Z", "2024-02-29T00:00:60Z", "UNKNOWN"):
            with self.subTest(malformed=malformed), self.assertRaises(ValueError):
                parse_utc(malformed)
        for malformed in ("2024-02-30", "20240229", "UNKNOWN"):
            with self.subTest(malformed=malformed), self.assertRaises(ValueError):
                utc_day(malformed)

    def test_point_half_open(self):
        self.assertTrue(assess(self.base, replace(self.q, at=timestamp(2020))).eligible)
        self.assertFalse(assess(self.base, replace(self.q, at=timestamp(2019))).eligible)
        self.assertFalse(assess(self.base, replace(self.q, at=timestamp(2023))).eligible)

    def test_interval_requires_containment(self):
        query = replace(self.q, at=None, interval_start=timestamp(2020), interval_end=timestamp(2023))
        self.assertTrue(assess(self.base, query).eligible)
        self.assertEqual(assess(self.base, replace(query, interval_end=timestamp(2024))).reason,
                         "VALID_TIME_NOT_COVERED")
        self.assertFalse(assess(self.base, replace(query, interval_start=timestamp(2019))).eligible)

    def test_opaque_validity_fails_closed(self):
        for changed in ({"valid_from": None}, {"valid_to": None}, {"validity_verified": False}):
            with self.subTest(changed=changed):
                self.assertEqual(assess(replace(self.base, **changed), self.q).reason, "VALIDITY_UNVERIFIED")

    def test_known_vs_retrospective(self):
        late = replace(self.base, acquired_at=timestamp(2023), reviewed_at=timestamp(2023, 2))
        self.assertEqual(assess(late, self.q).reason, "AFTER_REVIEW_HORIZON")
        self.assertTrue(assess(late, replace(self.q, mode=Mode.RETROSPECTIVE)).eligible)

    def test_later_publication_cannot_leak_even_retrospectively(self):
        late = replace(self.base, publication_at=timestamp(2023),
                       publicly_available_at=timestamp(2023), acquired_at=timestamp(2023),
                       reviewed_at=timestamp(2023, 2))
        self.assertEqual(assess(late, replace(self.q, mode=Mode.RETROSPECTIVE)).reason,
                         "AFTER_PUBLIC_CUTOFF")

    def test_backdated_publication_not_public_availability(self):
        late = replace(self.base, publicly_available_at=timestamp(2023),
                       acquired_at=timestamp(2023), reviewed_at=timestamp(2023, 2))
        self.assertEqual(assess(late, replace(self.q, mode=Mode.RETROSPECTIVE)).reason,
                         "AFTER_PUBLIC_CUTOFF")

    def test_unknown_or_unverified_public_information(self):
        for changed in ({"publication_at": None}, {"publicly_available_at": None},
                        {"public_availability_verified": False}, {"immutable_verified": False},
                        {"acquired_at": None}, {"reviewed_at": None}, {"admitted": False}):
            with self.subTest(changed=changed):
                self.assertFalse(assess(replace(self.base, **changed), self.q).eligible)

    def test_public_cutoff_inclusive_and_review_cutoff_inclusive(self):
        t = timestamp(2022)
        e = replace(self.base, publication_at=t, publicly_available_at=t,
                    acquired_at=t, reviewed_at=t)
        self.assertTrue(assess(e, self.q).eligible)

    def test_withdrawal_half_open_knowledge_time(self):
        e = replace(self.base, withdrawn_at=timestamp(2023))
        self.assertTrue(assess(e, self.q).eligible)
        self.assertEqual(assess(e, replace(self.q, mode=Mode.RETROSPECTIVE)).reason, "WITHDRAWN")
        boundary = replace(self.q, mode=Mode.RETROSPECTIVE, knowledge_at=timestamp(2023))
        self.assertEqual(assess(e, boundary).reason, "WITHDRAWN")
        self.assertTrue(assess(e, replace(boundary, knowledge_at=timestamp(2022))).eligible)

    def test_scope_and_revision_are_not_floating(self):
        self.assertEqual(assess(self.base, replace(self.q, scope=replace(self.scope, version="v1"))).reason,
                         "SCOPE_MISMATCH")
        self.assertEqual(assess(self.base, replace(self.q, scope=replace(self.scope, modality="deployed"))).reason,
                         "SCOPE_MISMATCH")
        for label in ("latest", "UNKNOWN", "*", "?", "current", ""):
            with self.subTest(label=label), self.assertRaises(ValueError):
                replace(self.base, revision=label)
        with self.assertRaises(FrozenInstanceError):
            self.base.revision = "new"

    def test_invalid_queries_and_chronology(self):
        for changed in ({"at": None}, {"interval_start": timestamp(2020)},
                        {"at": None, "interval_start": timestamp(2021), "interval_end": timestamp(2020)},
                        {"public_cutoff": timestamp(2025)}, {"mode": "bad"},
                        {"at": datetime(2021, 1, 1)}):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                replace(self.q, **changed)
        for changed in ({"reviewed_at": timestamp(2019)}, {"withdrawn_at": timestamp(2020)},
                        {"publication_at": timestamp(2023)}, {"valid_from": timestamp(2023)},
                        {"admitted": "true"}):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                replace(self.base, **changed)


if __name__ == "__main__":
    unittest.main()
