# PALPATINE Contract Standard

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт стандарта

| Поле | Норма |
|---|---|
| Роль | `N1` — universal implementation-contract shape |
| Semantic owner | Этот документ только для contract shape; domain semantics остаются у owners из Document Authority Model. |
| State owner | NONE; стандарт не хранит runtime state. |
| Thin-waist role | YES — общий envelope/version/failure/compatibility baseline. |
| Зачем | Не позволяет сериализации, SDK или service boundary потерять time, authority, provenance, uncertainty, failures и historical meaning. |
| Verification | `CON-01`, `DOC-01`, `EVT-01`; executable evidence pending. |

Status: **canonical technology-neutral implementation-contract baseline v1.0**.

Architecture authority remains in `../architecture/core/document-authority-model.md`. This file does not redefine architecture mathematics; it defines the minimum shape every contract in `specs/` must expose so an implementation team does not invent hidden semantics.

## 1. Contract purpose

A contract is a versioned semantic boundary between logical components. It defines observable meaning independent of programming language, serialization format, storage engine, transport or process boundary.

A contract is **not** an implementation class, database table or API payload by itself. One implementation may use several physical representations as long as they are observationally equivalent to the contract.

## 2. Required header for every contract

Every canonical contract declares:

- `status`: `CANONICAL | OPTIONAL_PROFILE | RESEARCH_GATED`;
- `semantic_owner`: architecture document owning the concept;
- `state_owner`: component owning durable canonical state, or `DERIVED/NONE`;
- `schema_version` semantics;
- `thin_waist_role`: `YES/NO` and registered boundary when applicable;
- `evidence_class`: architecture claim class for the contract itself;
- applicable verification references.

Canonical short-form header may use `Conforms to: ../contract-standard.md`, but inheritance never permits omission of the local normative passport. Every subject contract directly states status, semantic owner, state owner, thin-waist role, schema/version, applicable identity/time/provenance/authority/classification/uncertainty semantics, lifecycle/failures, idempotency/retry, trace/audit, compatibility/recovery and verification. The shared standard supplies common definitions, not hidden local decisions. Domain field lists are additions to the applicable common envelope, not replacements for it. A contract that claims a stronger FORMAL, STATISTICAL, EMPIRICAL or STANDARD guarantee declares that evidence class and its assumptions explicitly.

## 3. Common envelope

Where an object is durable, consequential or externally exchanged, implementations MUST support the applicable subset of:

`id, schema_version, object_version, created_at, updated_at, valid_time, system_time, actor_ref, authority_scope_ref, policy_decision_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, configuration_version_refs, content_hash, idempotency_scope, lifecycle_state, extensions`.

Fields may be represented through embedded values or stable references. Omitted fields are allowed only when semantically inapplicable, not because an implementation forgot the concern.

### Time

- `valid_time`: modeled-world validity interval/time.
- `system_time`: when the platform learned/committed/revised the object.
- `created_at/updated_at`: operational record timestamps; they do not replace bitemporal semantics.
- event `occurred_at`, observation/retrieval/acceptance/decision times remain typed and non-interchangeable.

### Identity/versioning

- stable logical ID is distinct from mutable version;
- historical versions remain addressable while retention policy allows;
- stale-version mutation must produce a typed conflict, not silent overwrite;
- schema evolution is explicit and compatibility-tested.

### Provenance

Derived objects retain stable references to source inputs and transformation/inference/configuration versions. A hash proves integrity only for retained/reconstructable content; it does not by itself guarantee replayability.

### Authority

Authority is never inferred from model output, contract possession or caller-supplied text. Consequential operations reference locally evaluated policy/authority state.

## 4. Typed epistemic fields

Contracts MUST NOT use an unqualified universal `confidence` scalar.

Where applicable, represent separately:

- `logical_support`: positive/negative/BOTH/UNKNOWN/NEITHER semantics;
- `probabilistic_state`: calibrated probability/distribution only under an explicit model;
- `credal_state`: lower/upper/set-valued uncertainty where applicable;
- `heuristic_scores[]`: named/versioned non-probabilistic scores;
- `causal_status`: `ASSOCIATIONAL_ONLY | PARTIALLY_IDENTIFIED | POINT_IDENTIFIED` where a causal estimand is involved;
- `calibration_support` / sample/coverage metadata;
- `assumption_refs[]`.

A score may not silently change type across transport or persistence.

## 5. Quality and uncertainty

Quality is structured, not a magic scalar. Contracts may reference `WorldStateQuality` or declare task-specific typed dimensions. A scalar projection is allowed only with a versioned scoring policy, domain, units and validation evidence.

Missing information remains explicit. `missing != false`, `unknown != low probability`, and `contradiction != uncertainty`.

## 6. Commands, events and effects

- request/command/proposal is distinct from completed event;
- canonical mutation is distinct from external-world effect;
- delivery may be at-least-once; logical exactly-once requires idempotency/reconciliation evidence;
- uncertain external effects are represented as `EFFECT_UNKNOWN`/reconciliation states, never coerced to success by timeout/retry;
- events preserve causal references/happens-before information where known.

## 7. Failure semantics

Every consequential contract defines typed failure states or references the owning state machine. At minimum distinguish where relevant:

`INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, EFFECT_UNKNOWN, DEGRADED, RESEARCH_ONLY`.

Failure is part of the contract, not an exception left to implementation preference.

## 8. Extensibility

`extensions` may carry implementation/profile-specific metadata only when:

1. unknown extension fields are safe to ignore or rejection behavior is declared;
2. extensions cannot grant authority or weaken mandatory validation;
3. canonical semantics do not depend on an undocumented extension;
4. promotion of an extension into canonical meaning requires architecture/spec versioning.

## 9. Serialization-neutral scalar rules

Every numeric field declares or references:

- unit/domain;
- admissible range where meaningful;
- whether exact, estimated or heuristic;
- uncertainty when estimated;
- threshold provenance: derived, normative, calibrated or explicitly heuristic.

Do not add latency, money, risk and utility as dimensionless values unless a declared decision model maps them to one utility/loss scale.

## 10. Verification obligations

Every contract must be testable for:

- schema/required-field validity;
- ID/version consistency;
- lifecycle transition validity;
- temporal non-leakage where applicable;
- authority/policy preservation;
- epistemic type preservation;
- provenance continuity;
- idempotency/retry semantics;
- serialization round-trip/evolution compatibility;
- declared invariants and failure states.

Statistical, causal, privacy, reliability and human-factors guarantees additionally use their owning assurance profiles; schema validation alone is never proof of those claims.

## 11. Implementation admission

Before code for a contract-owning component is declared canonical, its verification sheet instantiates:

`semantic_owner -> state_owner -> thin_waist boundary -> variables -> assumptions -> invariants -> state machine -> algorithms/estimators -> complexity -> parameters/units -> uncertainty -> failure states -> tests/model checks -> acceptance rules -> evidence artifacts`.

A running implementation that cannot populate this sheet remains experimental.

## 12. Proposed dependency-closed transition envelope — review draft

Status: PROPOSED / RESEARCH_GATED. Not a new state owner, canonical schema version or replacement for §§1–11 until admission.

Each consequential operation contract should declare: stable operation/owner identity; target and schema versions; relevant causal/read fence; complete semantic read footprint (including predicates, range/absence reads, policy/authority epochs and budget dependencies); write footprint; effect class and observed boundary; provenance and immutable payload identity; replay/reconciliation class; relevant state/transition/trace obligations; enforceable atomicity boundary and typed stale/conflict/denied/unknown behavior. A pure read can have an empty business-write footprint; audit has its own governed transition.

A footprint is a semantic dependency contract, not simply a set of storage keys. No hidden reads may support a claim of exact reuse, safe parallelism or incremental recomputation. A field declared not applicable must have a reason. Separate a query's historical observation fence from the current validation dependencies of any consequential mutation. External dispatch is not equivalent to an owner-local commit.

Reusable pure artifacts must specify complete identity/equivalence conditions, disclosure and invalidation semantics; every caller remains independently authorized and auditable. Context decision sufficiency, privacy hyperproperties, and stochastic replay claims need separate qualified evidence. Mandatory gates cannot be optimized away.

Admit the change only after mapping all affected existing specs, versioning/compatibility, threat and migration review, and linking exact verification cases. The [source-anchored registry](../research/unified-core-obligations-009.json) is a selected review subset, not an exhaustive normative obligation list or proof.

