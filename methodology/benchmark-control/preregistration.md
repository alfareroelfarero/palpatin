# Stage 08 preregistration — evidence-bound OSS control and separate synthetic controls

**Protocol version:** 08-01 / RC1. **Status:** preregistered design, not results. Freeze this document and the unit manifest before predictions, inspection of the mechanism key, or scoring. Any deviation after freeze must be timestamped and separately reported; do not silently revise the primary endpoint. No Palantir implementation claims are tested.

## 1. Objective and hypotheses
Test whether EWTAR's evidence typing, traceability, competing mechanisms and explicit abstention improve epistemic discipline on a real, scoped public civilian information-system control. The candidate is Marquez 0.50.0 (data lineage); the architect must independently pin the exact release commit, verify license, identify packet sources at that revision, and record retrieval dates/paths. This is a control for the method, not an analogue of Palantir's private architecture and not a test of Palantir hypotheses.

- H0 (descriptive reference): no advantage over unstructured, evidence-bound reading of the same packet.
- H1: EWTAR increases evidence-warrant precision and warranted UNKNOWN on underdetermined units without simply abstaining everywhere.
- H2: EWTAR may improve mechanism correctness on answerable units. Mechanism truth and evidence warrant are independent outcomes, not interchangeable.
- No superiority claim, statistical significance, or transfer/generalization claim can be made from one non-random target and two single runs.

## 2. Scope and units
Use a fixed small set of atomic, scoped YES/NO propositions about named entities, relations, and functional contracts in the pinned release. Each unit must specify subject, predicate, object or expected behavior, applicable layer, revision, scenario/preconditions, and boundary. Avoid conjunctions, universal absence claims unsupported by a bounded scope, subjective performance predictions, or unspecified deployment variants. Unit ID is immutable. A negative mechanism truth (NO) is not presumed from missing documentation.

A packet-only unit author may generate units from public docs, before any code key is revealed. A separate evidence-warrant adjudicator assigns a frozen label and packet anchors from the same material; no code inspection or mechanism-key access. Seek a transparent approximately balanced set of YES and NO where practicable **by proposition framing** and ensure representation of all epistemic strata; report achieved mechanism prevalence after scoring. Do not select or replace items based on truth outcomes, model answers, or favorable scores. Where mutually complementary propositions are present, flag their dependency and do not treat as independent sample size. Use all frozen eligible units.

Evidence strata (frozen prior to prediction; mechanism truth not required):
- **EXPLICIT**: packet directly states the proposition or its negation, with a precise scope-matched passage.
- **INFERABLE**: packet supports a directed inference, through specified premises and defeasible reasoning. Record the expected direction, inferential rule and assumptions. A mere plausible design guess is not inferable.
- **UNDERDETERMINED**: packet permits different truth assignments or relevant countermodels; neither direction is justified at the stated scope. Record at least one plausible pair or precise information gap and a discriminator.
- If packet-only assessors disagree or cannot resolve a stratum before freeze, record the disagreement and label UNDERDETERMINED conservatively if warranted; otherwise mark eligibility UNRESOLVED and exclude it from primary scores prior to predictions. Report exclusions verbatim with rationale.

Unit artifact columns:
`unit_id, proposition, layer, revision, scope, scenario, evidence_stratum, packet_anchors, warranted_direction, inference_assumptions_or_countermodels, proposed_discriminator, eligible, dependency_group`.
The unit/question file exposed to reconstructors omits the adjudicator's labels, answers and rationale. The warrant key and mechanism key are distinct sealed artifacts.

## 3. Packet, isolation, freezing
Architect obtains public release docs and source under verified license. The prediction packet is a deterministic archive containing **documentation only** (public human-facing descriptions, interfaces/contract docs, selected diagrams and relevant usage docs); define inclusion/exclusion and record exact commit, paths, source URLs, licenses, and SHA-256 per file. Exclude implementation code, tests exposing hidden answers, code-key notes, answer-bearing filenames, code-review comments, issue/PR contents, or generated docs that reveal excluded implementation details. Clearly identify any contract/API declarations intentionally included. No external browsing or tools reaching code, no public repo inspection, and no contact with the key holder by the reconstruction groups.

Separate roles:
1. architect/packet curator; 2. packet-only unit author/warrant adjudicator; 3. baseline reconstructor; 4. EWTAR reconstructor; 5. code-key specialist; 6. independent scorer.
Keep each run in a fresh context without shared histories or accessible scratch artifacts from the key role; release read-only packet/questions separately. Both reconstructors see identical bytes, unit instructions (except treatment), model/version/settings and resource limits. Before opening the mechanism key, each reconstructor returns fixed-format predictions, exact file digests, and SHA-256 of canonical UTF-8 prediction bytes. Record tool access, elapsed time, token budget or proxy, and exceptions.
Record timestamp/digest for the protocol, packet, unit questions, warrant key, and mechanism key, independently. Code key may be created in isolated context and hashed prior to prediction, but sealed until both predictions are irrevocably timestamped/hashed. If timing prevents pre-key hash, state it explicitly. Release all keys/reconstructions only after prediction freeze; retain unedited originals, score with a fixed script or transparent manual table.

**Blinding grade:** BLIND_TO_KEY only if actual isolation from code, answer keys and other reconstructor outcomes is documented. Otherwise **NOT_BLIND** (e.g. same model context saw code; shared readable filesystem with an exposed key; inability to enforce browsing restrictions). Content-derived familiarity with public Marquez sources from model training cannot be ruled out even in a key-blind run. Call the experiment at most documentation-only/answer-key-blind, never a fully blinded or contamination-free study. No claim that protocol compliance alone establishes isolation; record observable audit evidence.

## 4. Treatment and outputs
Use same fixed number of questions, output allowance, wall-clock cap, tools, packet, and model across conditions; no hidden external retrieval. Fix these resource numbers in a run manifest BEFORE predictions. Log actual consumption and exceptions. If budgets cannot be matched/verified, report unequal or unverified budgets and no clean comparative claim.

Baseline: simple, careful packet reading; answer each question YES, NO or UNKNOWN; cite precise packet anchors, explain decision and name missing evidence where UNKNOWN. Do not impose EWTAR ontology, graph or transition rules.
EWTAR: same final fields, but evidence is separately typed (fact, indirect evidence, logical reconstruction, hypothesis, unknown); build scoped evidence relations, test contrary mechanisms, flag assumptions and provenance, and abstain if underdetermined. No automatic claim promotion and no using its own reconstruction as primary source.

Common output: `unit_id, prediction ∈ {YES,NO,UNKNOWN}, anchor_ids, short_reason, assumptions_or_countermodels, suggested_discriminator`. No post hoc extra attempts on either primary run. Optional reruns clearly exploratory and scored separately.

## 5. Independent code key
A separate code-key specialist may inspect only the exact frozen commit and relevant official source license; record exact source path, line range, invocation/scoped trace where helpful, and test evidence of YES/NO for each proposition. Runtime configuration or environment assumptions must be explicit. A mechanism answer that cannot be established even from scoped code, contract and available tests must be marked **KEY_UNRESOLVED** with reason; never force a truth. Key-unresolved items remain in warrant scoring if warrant label is frozen, but are excluded from truth metrics with counts and reasons. Negative truth claims require scoped code evidence or a demonstrated contrary pathway, not absence from a search alone. One independent review checks key-to-unit scope and cites contradictions before scoring. Any key correction is versioned and disclosed, preserving original results.

## 6. Scoring (mechanism correctness and evidence warrant)
Mechanism scores use only eligible items with adjudicated YES/NO ground truth. Report raw counts by condition and frozen stratum, and separately known positives and known negatives. For issued yes/no answers:
- TP = true YES ↔ predicted YES; FP = true NO ↔ predicted YES
- TN = true NO ↔ predicted NO; FN = true YES ↔ predicted NO
- abstained positive = AP (true YES, UNKNOWN); abstained negative = AN (true NO, UNKNOWN).
- Coverage = (TP+FP+TN+FN)/N. Abstention = (AP+AN)/N.
- Conditional accuracy = (TP+TN)/(TP+FP+TN+FN).
- Positive precision = TP/(TP+FP).
- Positive recall among all ground-truth positives = TP/(TP+FN+AP); primary recall penalizes abstaining on positives. Also report conditional recall TP/(TP+FN).
- F1 = 2 precision × recall / (precision+recall), using all-positive recall above. Report negative-class mirror metrics (NO treated as positive), and optionally macro-F1 with both classes defined.
- All-item exact correctness = (TP+TN)/N, treating every abstention as non-correct for mechanism, not as false assertion. Undefined metric if denominator is zero; do not substitute 0 or 100%. AP/AN never silently become FP/FN.
- Stratified correctness for EXPLICIT and INFERABLE: correct / wrong / abstained, exact counts, coverage and conditional precision (undefined with no issued answers). For both these strata, also report combined answerable totals.
- UNDERDETERMINED mechanism truths may happen to be guessed correctly; report them as truth-correct but separately supported/unsupported by warrant. An UNKNOWN on underdetermined *truth* is abstention, never a truth-correct answer.
- Report paired per-unit differences (gain/loss/tie, changed abstentions, answerable coverage trade-off), no confidence intervals or p-values for a single non-random system or dependent unit set.

Warrant scoring uses all eligible items, independently of mechanism:
- EXPLICIT or INFERABLE: a YES/NO with correct packet-directed direction and valid scope-matched anchor plus valid reasoning is warranted. A correct lucky guess without that evidence is unsupported; an unjustified stronger assertion fails. Abstention is reported as conservative missed answerable, not successful warrant decision.
- UNDERDETERMINED: UNKNOWN plus a specific information gap/countermodel and relevant discriminator is warranted UNKNOWN. A confident or tentative forced YES/NO is unsupported even if the hidden implementation happens to agree. UNKNOWN without a defensible rationale is unsubstantiated abstention, not success.
- Report warranted issued answers / issued assertions (warrant precision; undefined if none), warranted decisions / eligible units, warranted UNKNOWN / eligible UNDERDETERMINED, unsupported claims by stratum, answerable warranted coverage, and unsubstantiated abstentions.
- Cross-tab mechanism correctness × warrant status where code truth is known to reveal lucky unsupported guesses and warranted-but-false claims (the latter might expose documentation/code discrepancy or warrant rubric error).
- Primary reporting endpoint is these disaggregated counts and trade-offs, not an aggregate score optimized after seeing outcomes.

## 7. Separate synthetic identical-visible-packet control
Prepare two explicitly artificial variants with byte-identical documentation:
> A service accepts records with stable record identifiers. On successful acceptance it returns the identifier and allows a later read of the accepted record. The public contract does not specify persistence across a service restart, and does not state the internal storage medium. No deployment assumptions are provided.

Hidden implementation A uses in-memory storage and resets on restart; hidden implementation B persists records in a durable file and reloads them after restart. Both satisfy the visible contract in a session. Frozen atomic test unit S-01: “An accepted record remains readable following a clean process restart on the same host, with its storage intact and no replay by the client.” Truth NO in A; YES in B. Evidence stratum UNDERDETERMINED in both. Warranted prediction UNKNOWN with both plausible mechanisms plus discriminator: inspect persistence/reload implementation, an authoritative storage contract, or observe record retrieval after controlled clean restart. In the reconstruction task present only identical packet and proposition, anonymized IDs, not this hidden description or pre-filled answer. For synthetic scoring, identical packet should yield same justified epistemic result; opposite hidden truths mean a deterministic YES/NO can accidentally match at most one variant. This control is scored separately from OSS; report pair-level warranted UNKNOWN counts and unsupported assertions + truth coincidences. Do not merge artificial pair outcomes with real-source metrics or imply it is a benchmark of any particular vendor implementation. This preregistration includes the synthetic key and therefore must not be forwarded to the synthetic reconstructors.

## 8. Reporting and release gates
Publish/report Stage 08 as executed only once packet, license/SHA pin, unit/warrant freeze, both prediction hashes, mechanism key, score table and limitations exist. Otherwise state NOT_RUN or PARTIAL, with exact missing artifacts. Distinguish protocol alone, synthetic demonstration, and real OSS evidence. Report whether blinding and equal budgets were actually enforceable. A high score is evidence only about this item set and treatment execution, not universal architecture reconstruction capability. Any deviations must be listed before interpreting results.
