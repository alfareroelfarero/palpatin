# RemoteTask Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `RemoteTask Contract` |
|---|---|
| Status | CANONICAL remote-execution contract. |
| Semantic owner | architecture/execution/capability-delegation.md. |
| Canonical state owner | Capability Trust Gateway. |
| Thin-waist role | YES — RemoteTask / RemoteArtifact boundary. |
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
| Verification | DEL-01, ACT-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL remote-execution contract**.
Semantic owner: `architecture/execution/capability-delegation.md`.
State owner: Capability Trust Gateway.
Thin-waist role: YES — `RemoteTask / RemoteArtifact` boundary.
Conforms to: `../contract-standard.md`.
Verification references: `DEL-01`, `ACT-02`.

## Required fields

`remote_task_id, schema_version, delegation_ref, capability_ref, requesting_session_ref, requester_ref, context_snapshot_ref?, input_artifact_refs[], resource_budget_ref?, submitted_at, updated_at, lifecycle_state, remote_attempt_ref?, result_artifact_refs[], result_attestation_refs[], failure_code?, cancellation_ref?, local_validation_state, local_validation_refs[], trace_ref`.

## Lifecycle

`SUBMITTED | ACCEPTED | WORKING | INPUT_REQUIRED | AUTH_REQUIRED | COMPLETED_REMOTE | VALIDATING_LOCAL | COMPLETED_LOCAL | FAILED | CANCELLED | EXPIRED`.

**Review candidate UO-065:** represent uncertain external effect/usage and reconciliation explicitly (state or lossless orthogonal ledger reference), aligned with canonical ownership and effect contracts. Local cancellation/expiry/failure does not establish remote cessation or cost closure. Preserve attempt and budget references until authoritative resolution.

## Invariants

1. Remote completion is not local acceptance; canonical consumption requires local validation.
2. Returned artifacts/claims are untrusted observations until validated and typed locally.
3. Delegation expiry/revocation and local policy remain enforceable independently of remote status.
4. Remote system cannot expand local authority, satisfy local review obligations or directly mutate canonical state.
5. Cancellation/failure leaves bounded reconstructable state and preserves remote attempt/result lineage.
6. Remote task budget/scope cannot exceed its Delegation envelope.
7. Remote artifact provenance/attestation does not become Evidence truth automatically.
8. Duplicate/replayed remote results are deduplicated/reconciled by stable task/artifact identity.

## Verification

Excess-scope remote attempts, expired/revoked delegation, malicious result artifacts, duplicate result delivery, cancellation races, local-validation rejection and trace/attestation replay.
