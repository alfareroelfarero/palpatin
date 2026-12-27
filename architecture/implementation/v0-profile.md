# Palpatine — experimental V0 profile

**Role I1: proposed implementation profile. REVIEW_REQUIRED / NOT IMPLEMENTED.** The profile constrains an initial synthetic advisory implementation. Existing semantic owners, [build order](build-order.md), [contract phase map](contract-phase-map.md) and [verification matrix](../assurance/verification-matrix.md) remain authoritative. No normative promotion or production release is implied.

## Decision and scope
Retain accepted ADR 0004 and the existing Compact Runtime Profile: single-node-first modular monolith, one primary transactional store, optional content-addressed artifact storage, DB-backed durable queue. Physical co-location does not collapse logical state owners or authorize cross-owner writes. No new graph/vector cluster, broker, microservice mesh, scheduler or external model dependency for the initial slice. PostgreSQL-class store is the existing reference profile; exact engine/version, driver and language remain implementation choices subject to tests. Select a single-tenant synthetic advisory slice for the first implementation, not a commercial pilot or production/high-assurance certification. No external actions, sensitive data, internet connectors, federation, or autonomous evolution enabled.

## Concrete vertical slice V0
The first example uses a synthetic source reporting whether asset A is available, with positive and negative attributed observations and a late correction. A fixed rule profile derives signed Claim support; the user queries current and historical support without an LLM. No automatic inference from absence, no probabilistic inference required, no business mutation endpoint.
- Stage 0: exact versioned operation/record envelopes, typed rejection and owner mapping, migration manifest, source/test IDs. Define allowed operations and no unsupported optional profiles.
- Stage 1: resource registry, synthetic principal and grant/purpose/expiry, deterministic policy, fixed budget, independent audit, atomic owner commit+outbox. Demonstrate one governed registration and a denied operation with audit evidence. Synthetic identities are not an authentication product.
- Stage 2: one admitted source and fixed bounded synthetic input parser under isolated identity; validate artifact digest/lineage, commit Evidence and attributed Observation through their owners. Deduplicate source identity, preserve trace.
- Stage 3: immutable versioned signed Claim support and bitemporal committed visibility; contradiction and unknown remain distinct, retraction creates a new version, historical read excludes late commits.
- Stage 4: minimal asset identity/ontology mapping, exact query from canonical snapshot and independently rebuilt derived view, policy and current release checks; expose typed freshness, lineage and replay eligibility. A degraded exact query can use canonical fallback only if still authorized.
This is a narrow path through existing stages, not satisfaction of all their exit gates. Stage 5 product/SDK/UI, Stage 6 agents/LLMs, Stage 8 external Action and later capabilities remain disabled.

## Physical placement proposal
Primary store with per-owner schema/roles; module-local transactions use no privileged shared write identity. Query service has governed read access and cannot bypass PEP. Core modules for resource/source/epistemic/ontology writes use narrow owner credentials. Isolated parser has no canonical write role, no secrets and no default network; outputs untrusted staged artifact only. Independent audit writer has distinct append identity and application cannot modify records. Policy enforcement deterministic, never prompt-based; distinct PDP workload identity as required by chosen profile. Secret management and recovery remain independent controls; if a capability is absent from the synthetic profile, it must be disabled and not exposed as a stub. A shared physical host is not an independent security or failure domain. No production external dispatcher. For action-capable extension retain existing topology constraints, including separate PDP and Action identities, rather than treating four process boundaries as sufficient.

## Explicit acceptance checklist for V0 (proposed, unexecuted)
| Scenario | Expected | Existing case candidates |
|---|---|---|
| Owner write/denial | allowed owner commits; unauthorized and direct worker writes rejected; audit attributable | OWN-01, AUTH-01, DB-01, AUD-01 |
| Crash before/after commit | state+outbox both absent or both committed; consumer duplicate no extra mutation | EVT-01, DB-01, REC-02 |
| Source duplicate / hostile input | no privilege elevation, no additional independent support for copy | DATA-02, EVD-01, SEC-02 |
| Positive + negative support | BOTH, no unrelated inference; missing source remains UNKNOWN | EPI-01, EPI-03, MAT-01 |
| Late correction | as-known-at query excludes uncommitted/future version, current version updated | TMP-01, TMP-02, QRY-01 |
| Derived view lag/failure | exact authorized canonical fallback or explicit denial/degradation; no unlabelled stale result | PROJ-01, DB-02, QRY-01 |
| Revoked grant before release | deny; prior context or cache cannot authorize result | AUTH-02, PRIV-01 |
| Audit unavailable | selected exact-read disclosure profile blocks release; durable intent distinct from independent receipt | AUD-01, AUD-02 |
| Restore and rebuild | restore quarantined, validate policy/deletion/revocation, compare canonical and projection; no external effects | REC-01, REC-02, PRIV-04 |
Each test needs actual owner/contract/version/trace, real DB transaction/fault injection, process/role negative tests and evidence artifacts. A successful demonstration without these is experimental. Benchmark hardware/latency/throughput/cost only after implementation; no performance promise. The initial stricter audit release gate is a proposed selected profile, not a universal requirement that all read requests in every deployment synchronously contact an audit service.

## Implementation admission checklist
The next work is code and executable evidence, starting Stage 0; each row is scoped to the synthetic slice, not a full canonical stage exit.
| Step | Concrete deliverable | Falsifiable acceptance |
|---|---|---|
| V0.0 | Versioned schemas, stable IDs, owner map, contract envelope, exact typed failure schema, migration plan, evidence manifest | Round-trip, unknown version rejection, missing fields, owner mapping and schema compatibility tests. |
| V0.1 | Resource/source registry, local policy/grant versions, fixed budget ledger, transactional state/outbox, independent audit writer | Real transaction rollback and restart, duplicate command conflict, denied cross-owner and worker write, revocation-before-release, concurrent budget reservation. |
| V0.2 | Isolated bounded parser, staged artifacts, Evidence/Observation owners, root provenance | No direct parser write/network/secrets, duplicate-source invariance, malformed input typed rejection, accepted version and causal event recorded. |
| V0.3 | Claim support and bitemporal projection, exact current/as-of query, least fixed point for declared finite unary positive rules | Four support states, contradiction nonexplosion, cyclic support removed on root withdrawal, late commit excluded from earlier historical query. |
| V0.4 | Minimal ontology asset mapping and rebuildable projection, current policy release gate, per-request independent audit receipt | Canonical/projection differential test, stale fallback or explicit denial, audit outage fail closed, revoke/delete before serving restored fixture. |
Each step needs actual test output, versioned schema/owner/verification trace, reproducible environment and declared assumptions. The abstract audit-watermark model is NOT proof of per-request receipt; this must be implemented and tested. Require a defined controlled release linearization point or deny, not a race-prone check then unchecked release. Real backup/restore and process/DB roles require execution evidence. No stage is accepted by research-model PASS alone.

## Stop conditions and status
- Experimental implementation may be proposed next without waiting for exhaustive semantics of deliberately disabled future capabilities. Do not rely on an unresolved contradiction in an enabled boundary; stop that step and resolve it through the documented owner/ADR process.
- Scope admission requires explicit reviewed version of the chosen V0 contract and threat model, with synthetic-only fixtures and no production credentials. Review the 28 selected refinements and all applicable base contracts before relying on them; 53 retained records and unenumerated requirements are not waived.
- Canonical promotion, main merge, external Actions, customer pilot, high-assurance and any superiority claim remain BLOCKED pending distinct evidence and independent review.
- Do not add more abstract subsystems for V0. If a concrete implementation-blocking ambiguity is found, make the smallest owner change and test it. Future capabilities reopen their 17 deferred refinements before enablement.

All applicable original requirements bind V0; scope classification of the 45 proposed refinements is in the [obligation registry](../../research/unified-core-obligations-009.json). Model results are in [Research results](../../docs/RESEARCH_RESULTS.md). The experimental slice does not establish full implementation readiness.
