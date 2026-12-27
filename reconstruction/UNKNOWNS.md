# Open questions — 12 unresolved architecture boundaries

Inherited research ordering; each item remains UNKNOWN. The proposed alternatives are analytical, not findings. The next evidence must be public, scope-matched and capable of discriminating mechanisms.

## U-01 — Highbury physical engine
- **Public research pointers:** [S-098](../evidence/source-index.json), [S-099](../evidence/source-index.json), [S-103](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Custom engine; packaged existing engine; heterogeneous service abstraction.
- **Discriminator / next evidence:** Publicly documented storage/replication/index format tied to a Highbury version; do not infer technology from its name.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-02 — Funnel crash consistency
- **Public research pointers:** [S-100](../evidence/source-index.json), [S-101](../evidence/source-index.json), [S-102](../evidence/source-index.json), [S-103](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Durable journal and ACK; checkpoint/replay; idempotent recomputation.
- **Discriminator / next evidence:** Documented failure/retry behavior, ACK persistence, replay version and crash boundary; distinguish effect-once from delivery-once.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-03 — Optimizer statistics and caches
- **Public research pointers:** [S-106](../evidence/source-index.json), [S-107](../evidence/source-index.json), [S-119](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Sample estimation; maintained statistics; rules; hybrids.
- **Discriminator / next evidence:** Versioned plan/diagnostic descriptions revealing cost inputs, cache behavior or plan selection; patent alone is insufficient.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-04 — Cross-store atomicity
- **Public research pointers:** [S-061](../evidence/source-index.json), [S-100](../evidence/source-index.json), [S-101](../evidence/source-index.json), [S-102](../evidence/source-index.json), [S-103](../evidence/source-index.json), [S-113](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Per-store atomicity with compensation; canonical authority with eventual secondary state; scoped distributed transaction.
- **Discriminator / next evidence:** Published consistency guarantees and failure recovery examples for a defined cross-store update.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-05 — Agent context compiler
- **Public research pointers:** [S-054](../evidence/source-index.json), [S-077](../evidence/source-index.json), [S-108](../evidence/source-index.json), [S-109](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Fixed context assembly; retrieval/reranking; dynamic budget policy.
- **Discriminator / next evidence:** Documented session/context, truncation and tool-visibility behavior for a defined agent interface.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-06 — Model router
- **Public research pointers:** [S-054](../evidence/source-index.json), [S-074](../evidence/source-index.json), [S-097](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Pinned model; configured fallback; policy-based dynamic routing.
- **Discriminator / next evidence:** Versioned model configuration and supported retry/fallback behavior.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-07 — Generic agent memory
- **Public research pointers:** [S-075](../evidence/source-index.json), [S-076](../evidence/source-index.json), [S-112](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Session state only; ontology-backed explicit memory; retrieval/external memory; hybrid.
- **Discriminator / next evidence:** Publicly described memory write/read lifecycle, scope, deletion and version semantics.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-08 — Internal event topology
- **Public research pointers:** [S-070](../evidence/source-index.json), [S-102](../evidence/source-index.json), [S-110](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Shared broker; federated transport; hybrid per-domain brokers.
- **Discriminator / next evidence:** Public service protocol and documented ordering, deduplication and recovery boundaries; do not infer global topology.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-09 — Edge/local merge
- **Public research pointers:** [S-004](../evidence/source-index.json), [S-087](../evidence/source-index.json), [S-113](../evidence/source-index.json), [S-114](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Server-authoritative merge; CRDT-like operations; version conflict + human review.
- **Discriminator / next evidence:** Public conflict states and reconciliation guarantees under disconnected concurrent edits.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-10 — Artifact store and rollback
- **Public research pointers:** [S-012](../evidence/source-index.json), [S-013](../evidence/source-index.json), [S-052](../evidence/source-index.json), [S-088](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Content-addressed OCI; separate catalog plus backing store; heterogeneous store.
- **Discriminator / next evidence:** Versioned manifest, artifact identity and rollback semantics; no inference of private keys or storage layout.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-11 — Entity resolution ensemble
- **Public research pointers:** [S-061](../evidence/source-index.json), [S-084](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Deterministic rules; learned scoring; customer-specific hybrid.
- **Discriminator / next evidence:** Public matching/configuration and evaluation methodology, without private domain data.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

## U-12 — Private organization/deployment map
- **Public research pointers:** [S-055](../evidence/source-index.json), [S-096](../evidence/source-index.json) (related, not proof).
- **Competing hypotheses:** Product teams; capability teams; mixed topology.
- **Discriminator / next evidence:** Public professional documentation and published technical ownership; private customer schemas and internal personal data remain out of scope.
- **Resolution:** accept only a scoped verified observation that supports a mechanism and distinguishes it from live alternatives; contradictory evidence rejects the relevant candidate, otherwise retain UNKNOWN.

