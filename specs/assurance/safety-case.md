# SafetyCase Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `SafetyCase Contract` |
|---|---|
| Status | CANONICAL high-impact assurance contract. |
| Semantic owner | architecture/assurance/system-safety-case.md. |
| Canonical state owner | Safety Case Registry. |
| Thin-waist role | NO. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | evaluation/observation window и system_time фиксируются; изменение population, assumptions или evidence invalidates result where declared. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | Только typed logical support, probability/distribution, credal set, heuristic score, calibration support, causal status или measurement uncertainty; universal confidence запрещён. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | SAFE-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL high-impact assurance contract**.
Semantic owner: `architecture/assurance/system-safety-case.md`.
State owner: Safety Case Registry.
Thin-waist role: NO.
Conforms to: `../contract-standard.md`.
Verification references: `SAFE-01`.

## Purpose

Represents a versioned, defeasible safety argument linking unacceptable losses and hazards to constraints and verification evidence.

## Node fields

`node_id, node_type, statement, scope_refs[], assumption_refs[], owner_ref, status, evidence_refs[], defeater_refs[], dependency_refs[], version_refs[], created_at, updated_at`.

`node_type`: `LOSS | HAZARD | UNSAFE_CONTROL_ACTION | CAUSAL_SCENARIO | SAFETY_CONSTRAINT | CLAIM | ASSUMPTION | EVIDENCE | DEFEATER`.

`status`: `SUPPORTED | PARTIALLY_SUPPORTED | UNRESOLVED | DEFEATED | INVALIDATED`.

## Case fields

`safety_case_id, schema_version, deployment_profile_ref, top_claim_refs[], node_refs[], open_gap_refs[], last_evaluated_at, evaluation_version, trace_ref`.

## Invariants

1. Every high-impact top-level safety claim has a path to explicit evidence and assumptions.
2. Invalidated evidence/version/assumption reopens dependent claims.
3. Circular self-justification is rejected.
4. An unresolved defeater cannot be hidden by aggregate readiness.
5. Security threats and non-adversarial hazards may cross-link but retain their own semantics.
6. SafetyCase is assurance state; it grants no runtime authority.

## Verification

Graph reachability/completeness checks, dependency invalidation tests, change-impact tests, defeater handling, independent review and evidence-version replay.
