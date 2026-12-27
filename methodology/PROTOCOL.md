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
5. Admit a primary source only after retrieval and reading relevant passages. A pointer is not admission. Store the archive's original status separately from current assessment. Indexed extracts and restricted materials do not receive new admitted observations; record exact access depth and limitations. A current unversioned document may establish what is stated at retrieval, but its unknown publication date or applicability interval must not be backdated. Proposed observations are reviewed separately from hypothesis status.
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
[O-002/S-103](../docs/EVIDENCE_MAP.md#o-002) describes a public indexing interface, not hidden cutover mechanics. H0: one visible index with a maintenance window; H1: independently versioned representations with a scoped serving change; H2: phased or dual representation. These are illustrative and can overlap across deployment scopes. Predicted distinctions must be preregistered with assumptions, exact scope and a necessary falsifier. C-009 is a feasibility hypothesis, not a deployment claim. A direct applicable counterexample could refute a particular bounded candidate, not all forms of index replacement. No production experiment or access is implied.

## Operational rules

See [EWTAR specification](EWTAR_SPEC.md), [source admission and search runs](source_admission.md), [typed schema](epistemic_schema.json) and [guarded transitions](claim_transition_rules.json). Recompute from eligible grounded evidence after withdrawal; append reviews rather than overwrite history.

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
