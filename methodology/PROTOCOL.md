# Investigation protocol

## Source admission
| Type | May establish | Cannot alone establish |
|---|---|---|
| Official versioned API/documentation | Published contract, supported behavior for scope | Hidden implementation, universal deployment |
| Public source, commits, dependency manifests | Public code at revision, dependencies of that project | Private production topology |
| Patent/family | Disclosed design or IP direction | Deployment or performance |
| Public errors/troubleshooting | Observed boundary and reported state in context | Global topology or undisclosed data |
| Security advisory | Affected component/version as stated | Other unrelated component internals |
| Audit/procurement/technical report | Described deployed capability at scope | All customers, exact algorithms |
| Job posting, talk, integration, acquisition | Discovery lead, dated technical signal | Definitive stack or causality |
| Research transcript/almanac | What investigators previously asserted | Independent primary corroboration |

1. Capture exact source URL/version/publication date/retrieval date, excerpt or description and hash of lawful copy where available.
2. Separate observed interface fact from explanation. Mark missing metadata unknown; never fabricate dates.
3. Deduplicate roots. Preserve dependent-source edges and contradictions; independent means independently generated evidence, not different domains.
4. Bound every claim by product, deployment scope and time. A patent can predate or postdate a feature without establishing adoption.
5. Admit a primary source only after retrieval and reading relevant passages. A pointer is not admission. Store the archive's original status separately from current assessment. Indexed extracts, restricted materials, and unfixed publication dates do not receive new admitted observations; record exact access depth and limitations. Proposed observations are reviewed separately from hypothesis status.
6. Build a claim graph: supports, contradicts, requires, supersedes, derived-from. Track joint assumptions; avoid circular support or using one's own reconstruction as primary evidence.

## Claim lifecycle
- UNKNOWN: no discriminating observation.
- HYPOTHESIS: candidate mechanism with a test.
- INFERRED: boundary-level explanation, constrained by identified evidence, with live alternatives.
- CORROBORATED: independent verified observations support the bounded statement.
- CONFIRMED: verified direct evidence establishes the exact bounded statement, not an extrapolation.
- CONTESTED: material verified or reported conflict not reconciled.
- REFUTED: a documented contradiction under the specified scope/deductions.

For this edition, public claims are hypotheses or unknowns. Public pointers are marked separately from retrieved documentation observations; neither imports private findings nor promotes hidden mechanisms to CONFIRMED or CORROBORATED. The four-graph abstraction is our own model; the physical mechanisms are hypotheses. Confidence is qualitative and scoped, not a numerically invented probability.

## Example: index replacement
Observation in V9: active and replacement pipelines and versions are reported (lines 97–101, 156–157). Hypothesis A: immutable versioned index with atomic serving pointer; B: service-level dual routing during migration; C: phased scoped cutover without one global pointer. Predicted distinctions: documented simultaneous read versions, per-scope vs global ACK, which state becomes visible after interruption. Revisit versioned public troubleshooting and API contracts. A direct, applicable contradiction to A's atomic pointer would refute A, not the general existence of replacement pipelines. No production experiment or access is implied.

## Review and stop
For each claim: source locator resolves; time/product scope exists; independence evaluated; alternative tested or honestly untested; negative findings logged; conflicts retained; no certainty inflation. Stop when the declared search coverage is exhausted, additional observations cease to discriminate, or access would exceed permission. Mark unresolved rather than declaring completeness. Reopen when new admissible evidence can discriminate alternatives.

## Research diary template
- Question / claim ID:
- Search terms, sources checked, cutoff:
- Observation with locator and provenance:
- Hypotheses before search, predicted differences:
- Supporting / opposing / inconclusive outcomes:
- Independent roots and shared dependencies:
- Prior and updated status, reason, remaining alternatives:
- Next test or stopping reason:
