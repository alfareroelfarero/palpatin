# Action Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Action Contract` |
|---|---|
| Status | CANONICAL thin-waist mutation/effect contract. |
| Semantic owner | architecture/execution/functions-actions.md. |
| Canonical state owner | Action Coordinator. |
| Thin-waist role | YES — ActionRequest / ActionResult / EffectStatus. |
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
| Verification | ACT-01, ACT-02, ACT-03, ACT-04, AUTH-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist mutation/effect contract**.
Semantic owner: `architecture/execution/functions-actions.md`.
State owner: Action Coordinator.
Thin-waist role: YES — `ActionRequest / ActionResult / EffectStatus`.
Conforms to: `../contract-standard.md`.
Verification references: `ACT-01`, `ACT-02`, `ACT-03`, `ACT-04`, `AUTH-01`.

## ActionRequest

`action_request_id, schema_version, action_type, action_schema_version, actor_ref, agent_version_ref?, application_or_automation_ref?, delegation_chain_ref?, decision_record_ref?, parameters, target_refs[], expected_target_versions[], requested_at, precondition_ref_or_snapshot, policy_decision_ref, purpose_ref, classification_ref, review_requirement, idempotency_key, pinned_tool_or_endpoint_digest, world_branch_head_ref, world_read_fence_ref, budget_reservation_ref, effect_profile_ref, runtime_assurance_policy_refs[], normalized_action_hash, trace_ref`.

## ActionResult

`action_result_id, request_ref, authorization_snapshot_ref, action_intent_ref?, lifecycle_state, canonical_commit_ref?, committed_versions[], external_effect_status, effect_attempt_refs[], effect_receipt_refs[], reconciliation_ref?, compensation_action_ref?, policy_obligation_results[], review_refs[], failure_code?, failure_detail_ref?, started_at?, completed_at?, trace_ref, resulting_event_refs[]`.

## Lifecycle

`PROPOSED | VALIDATED | AUTH_PENDING | REVIEW_PENDING | AUTHORIZED | INTENT_COMMITTED | DISPATCHING | EFFECT_CONFIRMED | EFFECT_FAILED | EFFECT_UNKNOWN | RECONCILING | COMPENSATING | COMPLETED | COMPENSATION_FAILED | REJECTED | CONFLICT | CANCELLED`.

`external_effect_status`: `NOT_APPLICABLE | NOT_STARTED | REQUESTED | CONFIRMED | FAILED_WITH_AUTHORITATIVE_RECEIPT | UNKNOWN | RECONCILING`.

Нормативный путь авторизации:

`PROPOSED -> VALIDATED -> AUTH_PENDING -> AUTHORIZED`, если independent review не требуется;

`PROPOSED -> VALIDATED -> AUTH_PENDING -> REVIEW_PENDING -> AUTHORIZED`, если review является policy obligation.

Переход в `AUTHORIZED` всегда выполняет fresh revalidation actor authentication, delegation/revocation epochs, purpose, policy, targets/versions, normalized payload, tool/endpoint digest, branch head, WorldReadFence, budget reservation, review digest и expiry. Неуказанный переход запрещён.

`COMPENSATING` является состоянием исходного Action, ожидающего terminal receipt отдельного связанного compensation Action. Компенсация никогда не выполняется скрытым локальным undo и не переписывает историю исходного effect.

## Invariants

1. Model proposal is not an executed Action.
2. Commit requires valid schema, authority/policy, preconditions, required review and version checks.
3. Failed mandatory guard leaves target canonical state unchanged except permitted audit/attempt metadata.
4. Repeated idempotency key within declared scope yields one logical mutation/effect intent.

**Review candidate UO-017 (not yet normative):** distinguish stable caller operation key and its namespace from the immutable semantic request fingerprint (definition, normalized payload, target and business-effect identity). Reusing the same scoped caller key with a different fingerprint returns typed CONFLICT; it does not mint another intent or return unrelated success. Exact retry references the prior intent; release of its result is independently authorized. A different intended operation requires explicit new identity and admission. Align namespace/version rules with Functions and Actions; no new external exactly-once claim.
5. Canonical commit and external-world effect are separate facts.
6. Timeout/retry cannot convert an uncertain external effect to success; reconcile before unsafe replay.
7. Compensation is a governed operation with a declared recovery predicate, not assumed mathematical inverse.
8. Runtime-assurance denial overrides an otherwise locally admissible sequence-dependent transition where that profile applies.
9. Model confidence/utility cannot expand admissible action set.
10. Every consequential outcome has trace/causal/event linkage.
11. AuthorizationSnapshot binds exact actor/delegation/purpose/policy, normalized payload and target versions, tool/endpoint digest, branch head, data fence, budget, approvals and expiry; any change requires reauthorization.
12. Intent plus owner outbox commit atomically before external dispatch. Timeout is EFFECT_UNKNOWN, never proof of failure.
13. Retry requires proven endpoint idempotency, reconciled proof of no effect, or a new explicitly risk-approved Action.
14. `AUTH_PENDING` и `REVIEW_PENDING` не дают dispatch authority; expiry или material change возвращают typed `CONFLICT`, `REJECTED` или новый validation cycle, но не сохраняют старое approval.
15. `COMPENSATING` допускается только после подтверждённого исходного effect и созданного child Action; `COMPENSATION_FAILED` сохраняет оба trace и требует явного operational resolution.

## Verification

Hoare-style pre/postcondition tests, authorization/review/version conflicts, idempotency/crash tests, external-effect uncertainty/reconciliation, compensation failures, runtime-shield enforcement and lineage replay.
