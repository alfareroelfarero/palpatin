# ModelProfile Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `ModelProfile Contract` |
|---|---|
| Status | CANONICAL provider/model configuration contract. |
| Semantic owner | architecture/intelligence/model-gateway.md and architecture/intelligence/model-routing-degraded-mode.md. |
| Canonical state owner | Agent/Model Registry. |
| Thin-waist role | NO; consumed through Model Gateway. |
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
| Verification | AGT-01, SUP-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL provider/model configuration contract**.
Semantic owner: `architecture/intelligence/model-gateway.md` and `architecture/intelligence/model-routing-degraded-mode.md`.
State owner: Agent/Model Registry.
Thin-waist role: NO; consumed through Model Gateway.
Conforms to: `../contract-standard.md`.
Verification references: `AGT-01`, `SUP-02`.

## Required fields

`model_profile_id, schema_version, object_version, provider_ref, model_identifier, model_version_or_alias, endpoint_or_runtime_class, capability_flags[], context_limit_profile, tokenization_or_unit_profile?, tool_call_support?, data_handling_policy_ref, trust_zone_eligibility_refs[], allowed_classification_refs[], availability_profile_ref?, latency_cost_profile_ref?, rate_limit_profile_ref?, determinism_profile, routing_constraints[], fallback_profile_refs[], lifecycle_state, created_at, updated_at, provenance_refs[], trace_ref`.

`determinism_profile`: `DETERMINISTIC_DECLARED | STOCHASTIC_CONFIGURED | PROVIDER_NONDETERMINISTIC | UNKNOWN`.

## Invariants

1. Model/provider is replaceable and does not own canonical platform state.
2. Model output/logprobs/scores are not Evidence reliability or authority.
3. Provider hidden memory is not required for continuity/replay.
4. Data egress obeys trust-zone/classification/purpose policy independent of model capability.
5. Alias/provider changes that can affect behavior are versioned/replay-attributable.
6. Model availability/rate/cost are operational properties, not correctness guarantees.
7. Fallback/degraded routing cannot widen authority or data exposure.
8. Claimed deterministic behavior must match the provider/runtime envelope; otherwise nondeterminism is explicit.

## Verification

Provider substitution, egress restrictions, alias/version drift, failover/degraded mode, nondeterminism labeling, rate/availability behavior and no-state-ownership tests.
