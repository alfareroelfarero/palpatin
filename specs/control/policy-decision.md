# PolicyDecision Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `PolicyDecision Contract` |
|---|---|
| Status | CANONICAL thin-waist contract. |
| Semantic owner | architecture/control/security-policy.md. |
| Canonical state owner | Policy Decision Point. |
| Thin-waist role | YES — authorization/purpose boundary. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time, issued/expiry/revocation и decision time обязательны; source clock не управляет authority, TTL или deduplication. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | AUTH-01, AUTH-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist contract**.
Semantic owner: `architecture/control/security-policy.md`.
State owner: Policy Decision Point.
Thin-waist role: YES — authorization/purpose boundary.
Conforms to: `../contract-standard.md`.
Verification references: `AUTH-01`, `AUTH-02`.

## Request

`policy_request_id, schema_version, actor_ref, actor_type, operation, resource_ref, resource_version?, requested_authority_scope, purpose_ref, application_scope_ref, trust_zone_ref, data_classification_refs[], context_refs[], requested_at, correlation_ref?, trace_ref`.

## Decision

`policy_decision_id, schema_version, request_ref, decision, effective_authority_scope, obligations[], rationale_codes[], policy_bundle_version, policy_input_hash, decided_at, expires_at?, lifecycle_state, trace_ref`.

`decision`: `ALLOW | DENY | REVIEW_REQUIRED`.

Obligations may include redaction, step-up authentication, human review, purpose capture, rate limit, minimization, no-external-egress, output filtering, approval quorum or safe-degraded restriction.

## Invariants

1. Decision is evaluated server-side from attributable inputs and a versioned policy bundle.
2. Consequential operations persist the exact `PolicyDecision` reference used.
3. Lack/expiry/mismatch of a required decision fails closed.
4. `effective_authority_scope <= requested/caller authority` under the architecture authority order; policy evaluation cannot manufacture rights.
5. Model output, urgency, utility or confidence cannot create/override a PolicyDecision.
6. Obligations are mandatory postconditions/enforcement requirements, not advisory text.

**Review candidate UO-049:** obligations declare an enforcement owner, phase (before effect/release, atomic with commit, or durable post-effect follow-up), required evidence and typed failure behavior. Preconditions must be satisfied before the protected effect; a later audit or review cannot retroactively substitute for them. Post-effect failures require explicit recovery/escalation, not a fictional reversal.
7. Changing a material policy input after evaluation invalidates reuse unless the policy explicitly declares equivalence/caching semantics.

**Review candidate UO-048:** cached decisions bind the normalized request and all applicable authoritative versions and freshness constraints. Restoration of a cached decision cannot restore revoked authority. At the last enforceable release/dispatch boundary validate the current applicable versions, revocation epochs, and required pre-effect obligations, or deny/degrade according to the existing profile. This is not a claim of atomic enforcement at an uncontrolled remote endpoint.
8. `REVIEW_REQUIRED` is not `ALLOW`; completion requires the governed review transition.

## Verification

Determinism for identical policy/input versions where the chosen policy engine is deterministic, attenuation/property tests, expiry/cache invalidation, obligation enforcement, fail-closed behavior and prompt/tool injection attempts.
