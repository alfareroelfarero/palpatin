# Delegation Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Delegation Contract` |
|---|---|
| Status | CANONICAL remote-capability authority contract. |
| Semantic owner | architecture/execution/capability-delegation.md. |
| Canonical state owner | Capability Trust Gateway. |
| Thin-waist role | YES through RemoteTask / RemoteArtifact authority boundary. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | system_time, causation/correlation и owner commit sequence обязательны; WorldReadFence/effect time применяются по типу операции. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | По умолчанию NOT_EPISTEMIC; любые quality/risk/model scores остаются typed, versioned и не расширяют authority. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | DEL-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL remote-capability authority contract**.
Semantic owner: `architecture/execution/capability-delegation.md`.
State owner: Capability Trust Gateway.
Thin-waist role: YES through `RemoteTask / RemoteArtifact` authority boundary.
Conforms to: `../contract-standard.md`.
Verification references: `DEL-01`.

## Required fields

`delegation_id, schema_version, delegator_ref, delegatee_ref, purpose_ref, capability_refs[], resource_scope, data_scope, trust_zone_ref, side_effect_ceiling, onward_delegation_policy, resource_budget_ref, parent_delegation_ref?, attestation_refs[], policy_decision_ref, issued_at, expires_at, revoked_at?, lifecycle_state, trace_ref`.

## Lifecycle

`PROPOSED | ACTIVE | EXPIRED | REVOKED | SUPERSEDED`.

## Invariants

1. Effective delegate authority satisfies `A_child <= A_parent` and local policy restrictions.
2. Delegation cannot manufacture capabilities, data access or hard budget absent from the delegator envelope.
3. Onward delegation is non-transitive/default-deny unless explicitly permitted and attenuated.
4. Expiry/revocation prevents future use beyond separately valid grants; already-started work follows explicit cancellation/reconciliation policy.

**Review candidate UO-046 (not yet normative):** validate every applicable ancestor grant, its version, revocation epoch, expiry and onward-delegation rule at the last enforceable boundary. A separately valid grant requires separate admission and cannot silently replace a revoked delegation chain. A prior dispatch cannot be assumed cancelled or reversed; reconcile its outcome under the existing Action protocol.
5. `CapabilityCard`/remote advertisement is not proof of authority or trust; local attestation/policy controls admission.
6. Remote result cannot satisfy a local human-review requirement or mutate canonical state directly.
7. Delegation context is purpose-bound and auditable; context/data exposure obeys information-flow policy.
8. Remote compromise cannot enlarge local authority because enforcement remains local.

## Verification

Partial-order attenuation, nested-delegation/budget conservation, expiry/revocation races, forged/expired attestation, excess-scope attempts, no-onward-delegation and remote-result mediation.
