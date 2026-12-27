# EmergencyControl Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `EmergencyControl Contract` |
|---|---|
| Status | CANONICAL thin-waist operational-control contract. |
| Semantic owner | architecture/control/configuration-secrets.md with transition semantics from architecture/core/formal-system-model.md. |
| Canonical state owner | Independent Emergency Control. |
| Thin-waist role | YES — emergency control boundary. |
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
| Verification | DR-01, REC-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist operational-control contract**.
Semantic owner: `architecture/control/configuration-secrets.md` with transition semantics from `architecture/core/formal-system-model.md`.
State owner: Independent Emergency Control.
Thin-waist role: YES — emergency control boundary.
Conforms to: `../contract-standard.md`.
Verification references: `DR-01`, `REC-02`.

## Required fields

`emergency_control_id, schema_version, control_type, scope_refs[], activated_by_ref, authorization_ref, policy_decision_ref, activated_at, reason_code, incident_ref?, expires_at?, lifecycle_state, released_by_ref?, release_authorization_ref?, released_at?, safe_recovery_refs[], trace_ref`.

## Control types

`STOP_MODEL_EGRESS | STOP_EXTERNAL_ACTIONS | ISOLATE_CONNECTOR | DISABLE_TOOL | REVOKE_AGENT_VERSION | FREEZE_POLICY_VERSION | FREEZE_WRITES | ENTER_DEGRADED_MODE | ENTER_READ_ONLY_MODE | ENTER_RECOVERY_MODE`.

## Lifecycle

`PROPOSED | ACTIVE | EXPIRED_PENDING_REVIEW | RELEASED | SUPERSEDED`.

## Invariants

1. Emergency controls are enforced below Agent Runtime and remain effective if model/agent execution is unavailable or compromised.
2. Activation narrows ordinary reachable capabilities; it never grants broader business authority.
3. Release requires explicit governed authorization; timeout alone does not silently restore capabilities when profile requires review.
4. Conflicting controls compose conservatively according to policy; a weaker control cannot cancel a stronger active restriction by ordering accident.
5. `RECOVERY_MODE` permits only declared restore/reconcile/verification operations plus policy-authorized emergency actions.
6. Every activation/release is causally traceable and reconstructable.
7. The system can determine the effective control set for a scope at a given system time.

## Verification

Authority-bypass tests, model-unavailable enforcement, control-composition properties, restart persistence, release authorization, emergency transition-subset checks and effective-state replay.
