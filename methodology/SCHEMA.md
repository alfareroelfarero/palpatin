# Public record schema

`evidence/manifest.json`: public release boundaries, historical evidence cutoff, model and replay digests. Private source records are not included.

`evidence/source-index.json`: unique public source ID, URL, source kind and verification status. NOT_REVERIFIED is a discovery pointer, not authenticated evidence. RETRIEVED_2026-12-27 indicates that the page was read during publication.

`evidence/observations.json`: bounded observation ID, public source ID, section locator, date of retrieval, paraphrased public contract and limit. A documented public interface does not establish its private implementation.

`reconstruction/CLAIMS.json`: claim ID, domain, scoped hypothesis/status, time scope, provenance category, public source IDs, related observation IDs, alternatives, prediction, falsification and next step. Related observations may constrain a hypothesis without confirming it.

`reconstruction/UNKNOWNS.md`: competing mechanisms, discriminators and related public source pointers. Ordering is a research priority, not a measured risk score.

Future evidence records should add immutable ID, kind, URL or lawful artifact, owner/author (public professional attribution only), publication/retrieval times, version and deployment context, locator, digest, parent/source-root IDs, access status, observed statement, related claim IDs and relation, reviewer, supersession chain. A new review changes claim status, not the original observation.
