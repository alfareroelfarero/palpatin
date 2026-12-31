#!/usr/bin/env python3
"""Verify the frozen public-study inputs, outputs and append-only provenance supplement.

This is a local byte/record binding. It is not a signature, a source re-fetch,
a claim of historical availability, or validation of a source's assertions.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACKET = HERE / "packet.json"
RESULTS = HERE / "results.json"
RECEIPT = HERE / "provenance_receipt_v1.json"
OBSERVATIONS = ROOT / "evidence/observations.json"
SOURCES = ROOT / "evidence/source-index.json"

# Exact historical byte identities anchored in the published 2.7 snapshot.
FROZEN = {
    "packet.json": "d1f956da44c7087a460fd3317cb8b8027b99f4637a680c69bd3d500b08260b3e",
    "results.json": "afe6b7fa6542de7dc19b34e41f39b6ddbebb2ccdbcd121ef51a374698b550e16",
    "evidence/observations.json": "51e5c6fedb2f4c13a16b4a5438ccc7e2e4a41ddbf42dde663366221e5cc423d2",
    "evidence/source-index.json": "5fa672018d074c7a5cb9cea343a2c0117a9e86654f3d29d40a4739c9cc0327f6",
}

class BindingError(ValueError):
    """The supplied materials are not the exact recorded revision."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_bytes(data: object) -> bytes:
    # Applies only to structured records in this supplement; not to original
    # publisher HTML, normalized page text, or the legacy marker calculation.
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def record_digest(data: object) -> str:
    return digest(canonical_bytes(data))


def reject_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise BindingError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def parse(raw: bytes) -> object:
    def bad_constant(value):
        raise BindingError(f"non-JSON constant: {value}")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=reject_duplicates,
                      parse_constant=bad_constant)


def check_bytes(name: str, raw: bytes) -> None:
    if name not in FROZEN or digest(raw) != FROZEN[name]:
        raise BindingError(f"historical artifact digest mismatch: {name}")


def frozen_inputs(root: Path = ROOT):
    dr = root / "reconstruction/ewtar2-application"
    inputs = {
        "packet.json": (dr / "packet.json").read_bytes(),
        "results.json": (dr / "results.json").read_bytes(),
        "evidence/observations.json": (root / "evidence/observations.json").read_bytes(),
        "evidence/source-index.json": (root / "evidence/source-index.json").read_bytes(),
    }
    for name, raw in inputs.items():
        check_bytes(name, raw)
    return inputs


def expected_receipt(inputs: dict[str, bytes]):
    """Reconstruct the supplement's checkable record projection, never a new review."""
    for name, raw in inputs.items():
        check_bytes(name, raw)
    if inputs.keys() != FROZEN.keys():
        raise BindingError("wrong frozen input set")
    packet = parse(inputs["packet.json"])
    obs = parse(inputs["evidence/observations.json"])["observations"]
    sources = parse(inputs["evidence/source-index.json"])["sources"]
    index = {x["id"]: x for x in sources}
    overlay_sources = {x["id"]: x for x in packet["source_reads"]}
    canonical_reviews = [row for row in obs if row["status"] == "PUBLISHED_CONTRACT_OBSERVED"]
    if len(canonical_reviews) != 5 or len(packet["documentary_observations"]) != 13:
        raise BindingError("unexpected historic record count")

    records = []
    for row in canonical_reviews:
        src = index[row["source_id"]]
        records.append({
            "receipt_id": "PROV28-" + row["id"],
            "record_id": row["id"],
            "record_revision": "evidence/observations.json@" + FROZEN["evidence/observations.json"],
            "record_sha256": record_digest(row),
            "source_id": src["id"],
            "source_record_sha256": record_digest(src),
            "source_url": src["url"],
            "locator": row["section"],
            "capture_date": row["retrieved_date"],
            "capture_utc": src.get("retrieved_at"),
            "access_depth": src["access_depth"],
            "publisher_root": src["root_id"],
            "reported_raw_sha256": src.get("body_sha256"),
            "reported_normalized_text_sha256": None,
            "reported_marker_sha256": None,
            "reviewer_id": None,
            "review_event_id": None,
            "review_receipt_scope": "LEGACY_REPORTED_REVIEW_NOT_NEW_ATTESTATION",
            "source_bytes_reverified_by_this_receipt": False,
        })
    for row in packet["documentary_observations"]:
        src = overlay_sources[row["source"]]
        records.append({
            "receipt_id": "PROV28-" + row["id"],
            "record_id": row["id"],
            "record_revision": "packet.json@" + FROZEN["packet.json"],
            "record_sha256": record_digest(row),
            "source_id": src["id"],
            "source_record_sha256": record_digest(src),
            "source_url": src["url"],
            "locator": row["locator"],
            "capture_date": src["retrieved_at"][:10],
            "capture_utc": src["retrieved_at"],
            "access_depth": src["access"],
            "publisher_root": src["root"],
            "reported_raw_sha256": src.get("raw_sha256"),
            "reported_normalized_text_sha256": src.get("normalized_text_sha256"),
            "reported_marker_sha256": row.get("marker_sha256"),
            "reviewer_id": None,
            "review_event_id": None,
            "review_receipt_scope": "LEGACY_REPORTED_REVIEW_NOT_NEW_ATTESTATION",
            "source_bytes_reverified_by_this_receipt": False,
            "question_sha256": record_digest(row["question"]),
            "scope_sha256": record_digest(row["review_scope"]),
            "paraphrase_sha256": record_digest(row["paraphrase"]),
        })
    return {
        "schema_version": "PALPATINE-PUBLIC-STUDY-PROVENANCE-RECEIPT/1",
        "scope": "Append-only integrity projection of published 2.7 legacy artifacts; not a new reviewer attestation or source-byte verification.",
        "predecessor_public_commit": "75d4b4ae0b9a67fea6c4791dccd77b5a8a412f69",
        "frozen_file_sha256": FROZEN,
        "canonical_packet_sha256": record_digest(packet),
        "canonical_record_encoding": "UTF-8 JSON, sorted keys, compact separators, Unicode literal, no NaN or Infinity",
        "historical_source_normalization": "UNRECORDED_NOT_REPRODUCIBLE_FROM_PUBLIC_SNAPSHOT",
        "records": records,
    }


def verify(root: Path = ROOT, supplied_packet: object | None = None):
    inputs = frozen_inputs(root)
    expected = expected_receipt(inputs)
    receipt = parse((root / "reconstruction/ewtar2-application/provenance_receipt_v1.json").read_bytes())
    # Canonical encoding avoids Python bool == integer coercion.
    if canonical_bytes(receipt) != canonical_bytes(expected):
        raise BindingError("receipt schema, lineage or record binding mismatch")
    if supplied_packet is not None and record_digest(supplied_packet) != expected["canonical_packet_sha256"]:
        raise BindingError("in-memory packet digest mismatch")
    return {"schema": expected["schema_version"], "historical_artifacts": len(inputs),
            "legacy_records": len(expected["records"]), "source_truth_verified": False}


def selftest():
    inputs = frozen_inputs()
    packet = parse(inputs["packet.json"])
    verify(supplied_packet=packet)
    negatives = 0

    def rejects(fn):
        nonlocal negatives
        try:
            fn()
        except BindingError:
            negatives += 1
        else:
            raise AssertionError("altered record accepted")

    # Exact artifact bytes remain locked, including line endings/formatting.
    for name, raw in inputs.items():
        rejects(lambda n=name, b=raw: check_bytes(n, b + b"\n"))
    # Reproduce the independent audit's mutation even for the callable entry.
    mutations = [
        ("source_reads", 0, "raw_sha256", "0" * 64),
        ("source_reads", 0, "normalized_text_sha256", "0" * 64),
        ("source_reads", 0, "url", "https://example.invalid/"),
        ("documentary_observations", 0, "marker_sha256", "0" * 64),
        ("documentary_observations", 0, "question", "unrelated question"),
        ("documentary_observations", 0, "paraphrase", "unrelated proposition"),
        ("documentary_observations", 0, "review_scope", "unrelated scope"),
        ("documentary_observations", 0, "doc_answer", True),
        ("documentary_observations", 0, "invented_field", "unreviewed"),
    ]
    for collection, i, field, value in mutations:
        changed = copy.deepcopy(packet)
        changed[collection][i][field] = value
        rejects(lambda p=changed: verify(supplied_packet=p))
    rejects(lambda: parse(b'{"question":1,"question":2}'))
    rejects(lambda: parse(b'{"question":NaN}'))

    # The receipt is schema-by-exact-projection: any added, deleted or altered
    # field is rejected, including a fabricated reviewer. Exercise actual
    # verification through a temporary complete input projection.
    import tempfile
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        dr = root / "reconstruction/ewtar2-application"
        dr.mkdir(parents=True)
        (root / "evidence").mkdir()
        for name, raw in inputs.items():
            dest = dr / name if "/" not in name else root / name
            dest.write_bytes(raw)
        receipt_path = dr / RECEIPT.name
        original = expected_receipt(inputs)
        receipt_path.write_bytes(canonical_bytes(original))
        verify(root, packet)
        for field, value in [("reviewer_id","invented"), ("record_sha256","0"*64),
                             ("source_record_sha256","0"*64), ("scope_sha256","0"*64),
                             ("source_bytes_reverified_by_this_receipt",True)]:
            changed = copy.deepcopy(original)
            changed["records"][-1][field] = value
            receipt_path.write_bytes(canonical_bytes(changed))
            rejects(lambda: verify(root, packet))
        changed = copy.deepcopy(original)
        del changed["records"][-1]["review_event_id"]
        receipt_path.write_bytes(canonical_bytes(changed))
        rejects(lambda: verify(root,packet))
    return {"negative_controls_rejected": negatives}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    result = verify()
    if args.selftest:
        result.update(selftest())
    print(json.dumps({"status": "PASS", **result}, sort_keys=True))


if __name__ == "__main__":
    main()
