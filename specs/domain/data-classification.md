# DataClassification Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `DataClassification Contract` |
|---|---|
| Status | CANONICAL information-flow classification contract. |
| Semantic owner | architecture/control/security-policy.md and architecture/core/trust-boundaries.md. |
| Canonical state owner | Classification Registry. |
| Thin-waist role | NO; referenced by data, context, transfer and egress contracts. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | valid_time и system_time применяются к world/data semantics; source/observation/retrieval time не подменяют commit order. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | Только typed logical support, probability/distribution, credal set, heuristic score, calibration support, causal status или measurement uncertainty; universal confidence запрещён. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | AUTH-02, PRIV-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL information-flow classification contract**.
Semantic owner: `architecture/control/security-policy.md` and `architecture/core/trust-boundaries.md`.
State owner: Classification Registry.
Thin-waist role: NO; referenced by data, context, transfer and egress contracts.
Conforms to: `../contract-standard.md`.
Verification references: `AUTH-02`, `PRIV-01`.

## Required fields

`classification_id, schema_version, name, sensitivity_level, compartment_or_domain_refs[], handling_requirements[], allowed_trust_zone_refs[], external_egress_policy_ref?, retention_policy_ref?, declassification_policy_ref?, purpose_constraints[], created_at, updated_at, trace_ref`.

## Invariants

1. Classification labels constrain information flow; they do not grant authority.
2. Ordering/lattice semantics are declared by the policy profile and are not assumed to be a universal total order.
3. Declassification/cross-zone transfer requires an explicit governed transition.
4. Derived artifacts inherit/compute classification conservatively according to policy.
5. Model/provider egress is evaluated against the effective classification and trust zone.
6. Classification changes are versioned and auditable; relabeling cannot erase prior handling history.

## Verification

Policy/lattice tests, derived-label propagation, cross-zone denial/declassification, model-egress checks and historical label replay.
