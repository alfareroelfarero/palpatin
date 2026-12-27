# DelegationDecision Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `DelegationDecision Contract` |
|---|---|
| Status | CANONICAL profile contract for human–AI defer/centaur routing. |
| Semantic owner | architecture/interface/human-ai-delegation.md. |
| Canonical state owner | Decision Ledger. |
| Thin-waist role | NO; routes an existing decision task without granting authority. |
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
| Verification | HAI-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL profile contract** for human–AI defer/centaur routing.
Semantic owner: `architecture/interface/human-ai-delegation.md`.
State owner: Decision Ledger.
Thin-waist role: NO; routes an existing decision task without granting authority.
Conforms to: `../contract-standard.md`.
Verification references: `HAI-01`.

## Purpose

Represents the governed choice of whether a case is handled by model, human, joint review, specialist, or abstention/escalation.

## Required fields

`delegation_decision_id, schema_version, task_ref, actor_or_requester_ref, candidate_routes[], route_policy_ref, route_policy_version, information_available_ref, workload_state_ref?, expertise_state_ref?, uncertainty_refs[], selected_route, expected_team_loss_or_utility?, high_severity_risk_estimate?, escalation_reason?, accountable_decision_owner_ref, decided_at, policy_decision_ref, trace_ref`.

`selected_route`: `MODEL | HUMAN | JOINT | SPECIALIST | ABSTAIN_ESCALATE`.

## Invariants

1. Routing authority is distinct from substantive decision authority.
2. Human/model agreement is not automatically evidence of correctness.
3. Route selection is evaluated on team outcome/utility and severe errors, not model-alone accuracy.
4. Reviewer expertise/load/fatigue assumptions are measured or explicitly bounded when material.
5. Adversarial content cannot silently route scrutiny-sensitive cases to a weaker path outside policy.
6. Route selection cannot expand the admissible action set.

## Verification

Comparative human/model/joint benchmarks, reviewer heterogeneity and latency studies, adversarial routing tests, workload/fairness analysis and trace/accountability checks.
