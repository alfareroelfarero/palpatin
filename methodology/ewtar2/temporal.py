"""Conservative bitemporal admission guard for a declared civilian evidence packet.

This module evaluates time and scope compatibility, not evidentiary truth.
Source revision immutability, public availability, validity, and review must
be independently witnessed by the caller. Their flags default to False.
An excluded record does not support a negative claim.

Knowledge time (review/withdrawal) is distinct from domain valid time.
AS_KNOWN uses the earlier of public_cutoff and knowledge_at as the review
horizon. RETROSPECTIVE uses knowledge_at as that horizon, but still requires
the exact revision to have been publicly available by public_cutoff.
Withdrawals take effect at their recorded instant, never retroactively.
Both modes require publication and independently witnessed public availability
by public_cutoff. No inferred publication date, validity interval, revision
mapping, or deployment evidence is created.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from enum import Enum
import re


UTC = timezone.utc
_INSTANT = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?(?:Z|\+00:00)")
_DAY = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def parse_utc(value: str) -> datetime:
    """Parse an exact UTC instant, with up to microsecond precision.

    Naive timestamps, date-only values, nonzero offsets, leap-second labels
    and excess precision are rejected rather than rounded or guessed.
    Use utc_day for a date-level query interval.
    """
    if not isinstance(value, str) or not _INSTANT.fullmatch(value):
        raise ValueError("a concrete UTC timestamp is required")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("invalid UTC timestamp") from exc


def utc_day(value: str) -> tuple[datetime, datetime]:
    """A date denotes a whole half-open UTC day, not one exact instant."""
    if not isinstance(value, str) or not _DAY.fullmatch(value):
        raise ValueError("an ISO calendar date is required")
    try:
        day = date.fromisoformat(value)
        start = datetime.combine(day, time.min, tzinfo=UTC)
        return start, start + timedelta(days=1)
    except (ValueError, OverflowError) as exc:
        raise ValueError("invalid UTC day") from exc


def _instant(value: datetime | None, name: str, *, optional: bool = True) -> None:
    if value is None and optional:
        return
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() != timedelta(0):
        raise ValueError(f"{name} must be an exact UTC datetime")


def validate_concrete_key(value: str, name: str) -> None:
    if (not isinstance(value, str) or not value.strip()
            or value.strip().upper() in {"UNKNOWN", "UNSPECIFIED", "?", "LATEST", "CURRENT", "*"}):
        raise ValueError(f"{name} requires a concrete identifier")


def _flag(value: bool, name: str) -> None:
    if type(value) is not bool:
        raise ValueError(f"{name} must be Boolean")


@dataclass(frozen=True)
class Scope:
    product: str
    version: str
    profile: str
    target: str
    modality: str

    def __post_init__(self) -> None:
        for name in ("product", "version", "profile", "target", "modality"):
            validate_concrete_key(getattr(self, name), name)


@dataclass(frozen=True)
class Evidence:
    artifact: str
    revision: str
    locator: str
    scope: Scope
    publication_at: datetime | None = None
    publicly_available_at: datetime | None = None
    acquired_at: datetime | None = None
    reviewed_at: datetime | None = None
    withdrawn_at: datetime | None = None
    valid_from: datetime | None = None
    valid_to: datetime | None = None
    immutable_verified: bool = False
    public_availability_verified: bool = False
    validity_verified: bool = False
    admitted: bool = False

    def __post_init__(self) -> None:
        for name in ("artifact", "revision", "locator"):
            validate_concrete_key(getattr(self, name), name)
        if not isinstance(self.scope, Scope):
            raise ValueError("scope must be Scope")
        for name in ("publication_at", "publicly_available_at", "acquired_at",
                     "reviewed_at", "withdrawn_at", "valid_from", "valid_to"):
            _instant(getattr(self, name), name)
        for name in ("immutable_verified", "public_availability_verified",
                     "validity_verified", "admitted"):
            _flag(getattr(self, name), name)
        # Publication and first demonstrated public availability are not
        # assumed equal. This specific packet model admits public acquisitions
        # only; both known instants must precede that acquisition.
        pairs = (("publication_at", "acquired_at"),
                 ("publicly_available_at", "acquired_at"),
                 ("acquired_at", "reviewed_at"),
                 ("reviewed_at", "withdrawn_at"))
        for left, right in pairs:
            a, b = getattr(self, left), getattr(self, right)
            if a is not None and b is not None and a > b:
                raise ValueError(f"{left} cannot follow {right}")
        if (self.valid_from is not None and self.valid_to is not None
                and self.valid_from >= self.valid_to):
            raise ValueError("validity must be a nonempty half-open interval")


class Mode(str, Enum):
    AS_KNOWN = "AS_KNOWN"
    RETROSPECTIVE = "RETROSPECTIVE"


@dataclass(frozen=True)
class Query:
    scope: Scope
    public_cutoff: datetime
    knowledge_at: datetime
    at: datetime | None = None
    interval_start: datetime | None = None
    interval_end: datetime | None = None
    mode: Mode = Mode.AS_KNOWN

    def __post_init__(self) -> None:
        if not isinstance(self.scope, Scope):
            raise ValueError("scope must be Scope")
        if not isinstance(self.mode, Mode):
            raise ValueError("mode must be a Mode")
        for name in ("public_cutoff", "knowledge_at"):
            _instant(getattr(self, name), name, optional=False)
        if self.public_cutoff > self.knowledge_at:
            raise ValueError("public cutoff cannot exceed evaluation knowledge time")
        for name in ("at", "interval_start", "interval_end"):
            _instant(getattr(self, name), name)
        if self.at is not None:
            if self.interval_start is not None or self.interval_end is not None:
                raise ValueError("point and interval are mutually exclusive")
        elif (self.interval_start is None or self.interval_end is None
              or self.interval_start >= self.interval_end):
            raise ValueError("provide a point or a nonempty half-open interval")

    @property
    def review_horizon(self) -> datetime:
        if self.mode is Mode.AS_KNOWN:
            return min(self.public_cutoff, self.knowledge_at)
        return self.knowledge_at


@dataclass(frozen=True)
class Decision:
    eligible: bool
    reason: str


def assess(evidence: Evidence, query: Query) -> Decision:
    """Return a deterministic admissibility verdict and reason code.

    Exact context equality and complete witnessed validity are required;
    mere overlap is insufficient. Neither matching timestamps nor passing
    this guard proves a proposition about a real hidden mechanism.
    """
    if not isinstance(evidence, Evidence) or not isinstance(query, Query):
        raise ValueError("assess expects Evidence and Query")
    if evidence.scope != query.scope:
        return Decision(False, "SCOPE_MISMATCH")
    if not evidence.immutable_verified:
        return Decision(False, "IMMUTABLE_REVISION_UNVERIFIED")
    if not evidence.admitted:
        return Decision(False, "NOT_ADMITTED")
    if evidence.publication_at is None:
        return Decision(False, "PUBLICATION_UNKNOWN")
    if not evidence.public_availability_verified or evidence.publicly_available_at is None:
        return Decision(False, "PUBLIC_AVAILABILITY_UNVERIFIED")
    if (evidence.publication_at > query.public_cutoff
            or evidence.publicly_available_at > query.public_cutoff):
        return Decision(False, "AFTER_PUBLIC_CUTOFF")
    if evidence.acquired_at is None or evidence.reviewed_at is None:
        return Decision(False, "ACQUISITION_OR_REVIEW_UNKNOWN")
    horizon = query.review_horizon
    if evidence.acquired_at > horizon or evidence.reviewed_at > horizon:
        return Decision(False, "AFTER_REVIEW_HORIZON")
    if evidence.withdrawn_at is not None and evidence.withdrawn_at <= horizon:
        return Decision(False, "WITHDRAWN")
    if (not evidence.validity_verified or evidence.valid_from is None
            or evidence.valid_to is None):
        return Decision(False, "VALIDITY_UNVERIFIED")
    if query.at is not None:
        covered = evidence.valid_from <= query.at < evidence.valid_to
    else:
        covered = evidence.valid_from <= query.interval_start and query.interval_end <= evidence.valid_to
    if not covered:
        return Decision(False, "VALID_TIME_NOT_COVERED")
    return Decision(True, "TEMPORALLY_ELIGIBLE")
