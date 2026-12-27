# Public record schema

`evidence/manifest.json`: public release boundaries, historical evidence cutoff, model and replay digests. Private source records are not included.

`evidence/source-index.json`: unique public source ID, URL, source kind and verification status. The legacy verification label is retained for compatibility; the audit adds status, depth, scope, UTC retrieval, publisher, artifact and independence roots, locator, digest and limitations. READ_RELEVANT does not imply full original retrieval: INDEXED_EXCERPT is distinguished from direct or connector source reads. A publication date/revision is separate from retrieval date. Restricted pointers are retained but are not evidence.

`evidence/observations.json`: bounded observation ID, public source ID, section locator, date of retrieval, paraphrased public contract and limit. The original five PUBLISHED_CONTRACT_OBSERVED records are preserved; PROPOSED_SOURCE_OBSERVATION marks bounded candidates. A documented public interface, patent disclosure or public code does not establish private implementation.

`reconstruction/CLAIMS.json`: claim ID, domain, scoped hypothesis/status, time scope, provenance category, public source IDs, related observation IDs, alternatives, prediction, falsification and next step. Contextual source IDs and typed source relationships distinguish direct disclosure, historical/source context and research leads. Related observations may constrain a hypothesis without confirming it. No status is promoted automatically.

`reconstruction/UNKNOWNS.md`: competing mechanisms, discriminators and related public source pointers. Ordering is a research priority, not a measured risk score.

Future evidence records should add immutable ID, kind, URL or lawful artifact, owner/author (public professional attribution only), publication/retrieval times, version and deployment context, locator, digest, parent/source-root IDs, access status, observed statement, related claim IDs and relation, reviewer, supersession chain. A new review changes claim status, not the original observation.


## Formal sidecar schema

[epistemic_schema.json](epistemic_schema.json) specifies a typed projection of the original public records and append-only reviews; [claim_transition_rules.json](claim_transition_rules.json) specifies conditional transitions. Existing record IDs, original review states and old source metadata survive migration as exact legacy records with digests. The semantic validator checks represented invariants and rejects promotion from an excerpt, a proposed observation, a falsely counted dependent root, a scope/time mismatch or an ungrounded support cycle. Reviewer-attested entailment and independent generation still need empirical/source verification. See [EWTAR specification](EWTAR_SPEC.md) and [validator instructions](validator_tests/README.md).

The [version timeline](../reconstruction/provenance/version_timeline.json) and [artifact date projection](../reconstruction/provenance/timeline.json) separate Git revision dates from publication dates. The frozen EWTAR-0.1 sidecar remains conservative: its null historical Git publication-derived scope date is not an assertion of missing revision metadata. The separate projection supplies the exact artifact date, never deployment validity, and does not mutate prior reviews.
