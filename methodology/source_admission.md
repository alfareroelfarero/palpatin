# EWTAR source admission and research-run protocol

**Protocol extension, not a reconstruction result.** This document complements methodology/README.md (Evidence-Weighted Temporal Architectural Reconstruction), PROTOCOL.md and SCHEMA.md. It defines what should be recorded and checked; it does not certify external truth. Applicability: passive research on generic civilian software systems, authorized local artifacts, public documentation and lawful open-source code. Do not infer access to, or test, a vendor's private production environment.

## 1. Three different admissions

1. **Pointer**: stable identifier and an address/public locator, retrieval attempt, outcome and limitation. A pointer can remain useful even when unavailable. Pointer status does not establish a claim. Retain the original S-ID and the original address; append an alternative or supersession edge rather than rewriting the prior record.
2. **Source observation**: a bounded description of what an admitted source actually says or exposes, on the identified version/scope. A new observation can initially be proposed. A reviewed observation requires an independent reading/review of the relevant locator, record integrity and exact wording/scope. A source may be direct about a patent disclosure or documented public interface but indirect with respect to a hypothesized deployment mechanism. Reviewing a source observation is distinct from establishing the mechanism.
3. **Claim evidence relationship**: manually reviewed relationship between a source observation and a particular claim revision in a matching product/domain/version/time/assumption scope. Possible roles include SUPPORTS, CONTRADICTS, CONTEXT_ONLY, REQUIRES, DERIVED_FROM and SUPERSEDES. A relationship may be direct only for the precise bounded statement it establishes. No automatic claim promotion follows from successful retrieval, recording an observation, copying a source, or a proposed link. Explicitly record unresolved assumptions and alternate mechanisms.

## 2. Source preflight and minimum record

Before fetching a URL, check that the source is openly and lawfully accessible, relevant to the stated research scope and can be retrieved without defeating authorization, confidentiality restrictions, paywalls, robots/rate limits or security measures. Do not use leaked or restricted content, personal data or operationally sensitive material. If access or use constraints are encountered, stop, preserve only safe metadata and reason, and do not infer the contents. A successful response does not itself establish permission. A lawful private artifact, if separately authorized, remains outside the public source register and cannot be exported or quoted merely because it was analyzed; use independently verified public alternatives when available.

Record:

- Stable source ID, original URL, final URL if resolved, kind, author/publisher, version/revision if observable, publication date if verified, retrieval UTC, method (e.g. direct HTTPS GET or public connector), HTTP status when available (null otherwise), and exact section/line/page/fragment locator. Record reviewer and retrieval log reference.
- Digest of the actual lawful copy when available, algorithm and byte domain; distinguish raw-body SHA-256 from any normalized text digest. A missing digest or publication date is null with a limitation, never fabricated. A digest identifies bytes, not their truth. Store redistributable excerpts only within applicable rights; prefer short original paraphrase and exact locator.
- Access depth, read status, claim scope and limitations; artifact root, conservative independence root and known source-dependency edges. Root grouping expresses authorship/dependency, not a quantified truth score.
- Product, component/function, version, context and temporal interval the statement actually covers. Distinguish publication date/revision, retrieval date, applicability interval, and investigation cutoff. Current unversioned text may be evidence about what was displayed when retrieved; it cannot be backdated by an old URL, footer, search index date or an undetermined historical period. Unknown validity endpoints remain null, not an assertion of all-time applicability.

| access_depth from revision 1.3 | What may be recorded | Source-observation eligibility |
|---|---|---|
| SOURCE_READ | Direct reading of the relevant substantive passage from lawful source; preserve protocol result | Proposed, then reviewed if locator and scope verified |
| PUBLIC_CONNECTOR | Public code/commit content at exact revision; connector provenance; raw response status may be null | Proposed, then reviewed if exact artifact and passage verified |
| SOURCE_READ_RENDERED | Read actual relevant page as rendered (not merely search snippets), with locator and no invented body digest | Proposed, then reviewed within current observed scope; historical scope requires pin |
| INDEXED_EXCERPT | Relevant or irrelevant indexed excerpt, exact excerpt locator if exposed, full source not acquired | Lead only; no new observation admission; no claim support from this excerpt |
| RESTRICTED | Access/use restriction reason, safe metadata only | No substantive observation or admission, even HTTP 200 |
| UNAVAILABLE / NOT_READ (future depth or absence) | Failure/no-read reason, request budget consumed | No observation admission |

Only READ_RELEVANT plus a substantive source read at eligible depth can advance to an observation candidate. READ_NOT_RELEVANT, DUPLICATE, SUPERSEDED, UNAVAILABLE, ACCESS_RESTRICTED and other non-admitted status records remain traceable but do not become new observations solely by classification. For a redirected source, verify the resolved artifact and preserve both addresses; redirection alone is not substantive reading. A lawful alternative source gets an independent identifier/review and does not erase the failed attempt. Pin a commit/version or a publication when historical scope is claimed, and check applicability beyond mere age of publication.

## 3. Distinct scopes and relation ceilings

| Source type | May directly support | Does not establish by itself |
|---|---|---|
| Official documentation | Statement of a documented interface, its declared availability/behavior for the specified revision if stated | Actual internal topology/deployment for all customers; guarantees not in contract |
| Public source and exact Git revision | Code/library behavior at that revision, with relevant entry point/verification | Use by a proprietary service or deployment equivalence |
| Patent | Existence/content of the identified disclosure; publication metadata if verified | Implementation/adoption, benchmark, ownership beyond precise record |
| Community report, troubleshooting | Specific reported behavior, context, date, limits | General or universal architecture |
| Public audit/procurement/technical report | Explicit documented statement, relevant observed environment and date where given | Universal deployment, omitted internals |
| Local mathematical/model result | Property of encoded assumptions, run, finite test domain and oracle | Property of a vendor implementation |
| Own design/reconstruction | A proposed model and its consequences | Independent primary corroboration; no evidence by self-reference |

Separate epistemic kind (FACT / INDIRECT_TRACE / RECONSTRUCTION / HYPOTHESIS / UNKNOWN), origin (vendor/public source, own design, model result) and verification status. A fact is exact and bounded, not “high confidence” in a different claim. A context-only relation cannot become direct support by accumulating copies. If a reviewed record refutes a precise claim, do not automatically refute an entire broader architecture.

## 4. Preregister a search before seeing results

Create an append-only, revisioned run record, hash the canonical frozen preregistration before retrieval; reviewed amendment gets new ID/revision, parent digest, reason and timestamp. Record enough detail for a later reader to reconstruct what was *planned*, what was *executed*, and the search limits. A local digest detects later content mismatch; by itself it cannot certify when a preregistration was frozen. Use independent timestamp/reviewer or versioned publication if a stronger chronology claim is made.

Required fields:

- run_id, claim_id/revision, prior_status, protocol version, author, preregistered_at_utc, preregistration_sha256, baseline commit, historical cutoff, target product/version/function, and search window; all unknown scope terms explicitly null.
- Question, H0 (simpler/null/no extra mechanism), H1 (candidate), H2 (credible alternate), H_more when needed; never force mutually exclusive alternatives where concurrent mechanisms are possible. Separate “insufficient data” as a conclusion state, not a competing physical mechanism.
- Before searching, state each prediction as an observation at an interface with exact boundary/time, shared assumptions A, potential falsifier and **discriminator matrix** of mutually distinguishable outcomes. A test that all hypotheses predict is context only. For unspecified behavior, use NOT_DISCRIMINATING or UNDEFINED, not a guessed prediction.
- Preregister primary source families and legal access routes, query terms (including opposing hypotheses and contradictions), exact planned retrieval cap/date or time budget, duplicate/dependency policy, required negative logs and stop criteria. Set explicit numeric operational budgets (not epistemic probabilities).
- Specify the unit of analysis (claim revision and scope, not application-wide truth) and expected output artifacts.

A concrete **proposed, unexecuted** run for C-009 uses a generic indexing-service boundary in a declared version and a civilian dataset with fabricated records, never production probing. H0 = one active representation with in-place migration; H1 = separately versioned active/replacement representations with atomic serving pointer; H2 = staggered/per-scope dual representation/routing; alternatives can overlap if boundaries differ. Shared assumptions: “active” denotes serving visibility, “replacement” a distinguishable version in same migration scope, and evidence must distinguish transitions rather than mere names. A description explicitly distinguishing two simultaneously valid scoped representations would discriminate H0 from the two alternatives only if migration visibility is defined. A documented, version-specific global serving atomicity contract would distinguish H1 from H2 only at that scope; absence of such a contract is not a contrary result. A description of batching or pipeline orchestration alone fits all three. Log UNKNOWN when the observable interface cannot distinguish. Hypotheses, assumptions and discriminators must be frozen before the search; this is a protocol example and was not a new experiment or source retrieval.

Example prospective search plan (NOT_RUN):

| Planned query family | Max attempts | Desired discriminating record |
|---|---:|---|
| Official versioned index-migration documentation: “index replacement serving version”, “single active index migration” | 4 | Same-scope visibility and explicit version semantics |
| Official versioned interface/release notes: “index migration atomic cutover”, “per-scope index switch” | 4 | Exact scoped transition/atomicity contract |
| Publicly archived versioned docs or public-code history: “replacement representation visibility”, “migration compatibility limitations” | 4 | Dated revision and contradictory/limiting descriptions |

Budget: at most 12 legal source retrieval attempts or 20 minutes, whichever first; one bounded retry if transient failure; access restrictions stop the affected path immediately, not a bypass. Scope: a declared civilian indexing product/version; no active external system interaction. Preregistered stopping target: a versioned direct contract discriminates at least one pair, OR budget/permission boundary reached. If the iteration limit yields no discriminator, report remaining alternatives and UNKNOWN at the disputed boundary. The published baseline is only starting context, not a previously completed run. The actual-attempt log is empty (0/12 executed); named queries are proposed, not searched. Date ranges and exact product version require determination before admitting any historical claim.

## 5. Append-only attempts, negative findings and review

For every planned query and attempted source record run_id, attempt_id, sequence, UTC start/end, query and access method, legal decision, original and resolved public locator if permitted, status, scope and retrieval depth, evidence IDs (only if admitted), root IDs, result category, limitation, and budget accounting. Use an outcome vocabulary: SUPPORTING, CONTRARY, INCONCLUSIVE_SCOPE, NOT_DISCRIMINATING, NO_RESULT_IN_SEARCH_WINDOW, ACCESS_RESTRICTED, SOURCE_UNAVAILABLE, DUPLICATE_ROOT, NOT_RELEVANT, NOT_RUN. Preserve exclusions and results showing the opposite of the candidate. A search with no documents must be reported with actual query terms, engines or repositories, date and coverage, not as evidence of absent internal mechanism. NOT_RUN is not a negative result. Do not substitute opaque AI summaries for a precise source read.

Post-search review: freeze actual outcome log (digest), map each admitted observation to tested predicates and hypotheses, mark scope/assumptions and independent roots, record contradictions and remaining alternatives. A contradiction applies only when the preregistered scope and deductions match; reconcile conflicting sources transparently or mark CONTESTED. Independent reviewer checks a sample and all consequential promotions. Every review decision records actor/time, claim revision, previous/new status, cited O/S IDs and root rationale, qualifying scope, alternatives, counterevidence, reason and supersession. Version new reviews; retain old O and C records. Retraction or source invalidation requires recomputation from admitted grounded roots rather than warm continuation of previous status; if support is lost, status may regress without erasing history. Circular explanations, own design and duplicate origins cannot create new independent support.

## 6. Stopping and reopening

Stop as soon as any of: (a) preregistered search cap / deadline / lawful scope exhausted, (b) preregistered stopping target met with documented discriminating evidence, (c) no new independent or discriminating evidence after the explicitly planned iterations, (d) retrieval becomes restricted or disallowed, or (e) remaining hypotheses are observationally equivalent at the available boundary. Record which condition, actual counts, unrun queries and why; “stop” does not mean “confirmed,” and a lawful alternative can be an identified future lead. A reviewer's disagreement or a contradiction should be logged even if discovery stops.

Reopen with a new run ID, previous digest and trigger: a new lawful primary artifact, better immutable version scope, new independent evidence, documented contradiction, source correction/retraction, newly feasible discriminator or explicit revised research scope. Keep original cutoff, results, excluded attempts and historical decisions; separate current from historical evaluation. No silent retroactive edits. Do not reopen merely to seek confirmation after a failed discriminator unless a new test/assumption and scope are preregistered.

Suggested run summary fields: status (DONE/PARTIAL/BLOCKED/NOT_RUN), actual attempts and negatives by reason, unique independence roots plus dependency rationale, observed predictions covered, scope, tested/untested alternatives, current verification state, remaining unknowns, stopping reason, triggers, output digests and next decision. Avoid numeric confidence unless independently calibrated with labeled same-scope cases and declared loss/holdout methodology; search counts are only operational counts.

## 7. Concrete 1.3 boundary checks

- S-103 / O-002: current source reading establishes what the documentation states about indexing and orchestration. Its unknown publication validity interval and current retrieval do not establish August 2026 availability or any C-009 internal cutover mechanism. C-009 remains HYPOTHESIS, relation CONTEXT_ONLY.
- S-036 / O-026: dated patent disclosure before historical cutoff is directly relevant to the *candidate* cost mechanism; it is not direct production-adoption evidence for C-011. The proposed observation remains proposed; publication/retrieval dates do not establish use.
- S-129 / O-112: actual rendered current public page, no raw body hash and no historical publication date. Its documented session/context semantics do not establish C-016 generic memory. Preserve UNKNOWN and CONTEXT_ONLY.
- S-002: relevant indexed excerpt, direct retrieval HTTP 403; preserve pointer, no new O-ID. S-051: HTTP 200 but explicit use restriction, safe metadata only; no observation. A successful HTTP status must not override restricted status.

These are checks against the pinned published record, not another external retrieval. See the executable methodologist test and source-admission report for exact denominators.
