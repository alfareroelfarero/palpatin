# Public record schema

`evidence/manifest.json`: public release boundaries, historical evidence cutoff, model and replay digests. Private source records are not included.

`evidence/source-index.json`: unique public source ID, URL, source kind and verification status. The legacy verification label is retained for compatibility; the audit adds status, depth, scope, UTC retrieval, publisher, artifact and independence roots, locator, digest and limitations. READ_RELEVANT does not imply full original retrieval: INDEXED_EXCERPT is distinguished from direct or connector source reads. A publication date/revision is separate from retrieval date. Restricted pointers are retained but are not evidence.

`evidence/observations.json`: bounded observation ID, public source ID, section locator, date of retrieval, paraphrased public contract and limit. The original five PUBLISHED_CONTRACT_OBSERVED records are preserved; PROPOSED_SOURCE_OBSERVATION marks bounded candidates. A documented public interface, patent disclosure or public code does not establish private implementation.

`reconstruction/CLAIMS.json`: claim ID, domain, scoped hypothesis/status, time scope, provenance category, public source IDs, related observation IDs, alternatives, prediction, falsification and next step. Contextual source IDs and typed source relationships distinguish direct disclosure, historical/source context and research leads. Related observations may constrain a hypothesis without confirming it. No status is promoted automatically.

`reconstruction/UNKNOWNS.md`: competing mechanisms, discriminators and related public source pointers. Ordering is a research priority, not a measured risk score.

Future evidence records should add immutable ID, kind, URL or lawful artifact, owner/author (public professional attribution only), publication/retrieval times, version and deployment context, locator, digest, parent/source-root IDs, access status, observed statement, related claim IDs and relation, reviewer, supersession chain. A new review changes claim status, not the original observation.
