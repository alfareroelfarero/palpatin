# DecisionRecord Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `DecisionRecord Contract` |
|---|---|
| Status | CANONICAL decision/audit contract. |
| Semantic owner | architecture/core/component-catalog.md for ownership and architecture/assurance/outcome-calibration.md for evaluation linkage. |
| Canonical state owner | Decision Ledger. |
| Thin-waist role | NO; references thin-waist context/policy/action contracts. |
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
| Verification | ACD-01, OUT-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL decision/audit contract**.
Semantic owner: `architecture/core/component-catalog.md` for ownership and `architecture/assurance/outcome-calibration.md` for evaluation linkage.
State owner: Decision Ledger.
Thin-waist role: NO; references thin-waist context/policy/action contracts.
Conforms to: `../contract-standard.md`.
Verification references: `ACD-01`, `OUT-01`.

## Purpose

Reconstructs what information, versions, assumptions and authority were available when a recommendation/decision was made, who/what proposed it, which route/review was used and what action/outcome followed.

## Required fields

`decision_record_id, schema_version, object_version, subject_or_task_ref, decision_type, requester_ref?, accountable_owner_ref, proposer_ref, agent_version_ref?, session_ref?, context_snapshot_refs[], belief_state_refs[], evidence_refs[], model_call_refs[], tool_call_refs[], policy_decision_refs[], delegation_decision_ref?, robust_decision_record_ref?, policy_evaluation_refs[], risk_guarantee_refs[], proposal, candidate_action_refs[], selected_option_ref?, human_review_refs[], action_refs[], outcome_refs[], assumption_refs[], decision_status, created_at, decided_at?, trace_ref, provenance_refs[]`.

## Decision status

`PROPOSED | DEFERRED | REVIEW_REQUIRED | DECIDED | ABSTAINED | SUPERSEDED | REVOKED`.

## Invariants

1. DecisionRecord is explanatory/accountability state, not authority to act.
2. Accountable owner is distinct from model/agent proposer.
3. Context/evidence versions are immutable references sufficient for declared replay level.
4. Decision route (`MODEL/HUMAN/JOINT/SPECIALIST/ABSTAIN`) and substantive decision remain separate records when delegation profile applies.
5. Causal/OPE/robust/risk artifacts retain their own evidence/assumption status; their inclusion does not upgrade them to observed Evidence.
6. New outcome/evaluation data appends linkage; it does not rewrite what was known at decision time.
7. Review/approval cannot erase contradictory evidence or create authority beyond policy.
8. DecisionRecord preserves abstention and unresolved uncertainty as legitimate terminal outcomes.

## Verification

As-known-at-time reconstruction, context/version integrity, accountable-owner/proposer separation, decision-vs-authority tests, outcome append-only linkage and route/review trace consistency.
