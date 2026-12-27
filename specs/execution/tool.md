# Tool Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Tool Contract` |
|---|---|
| Status | CANONICAL local-capability registry contract. |
| Semantic owner | architecture/intelligence/tool-capability-plane.md. |
| Canonical state owner | Capability Registry. |
| Thin-waist role | NO; invoked through ToolCall boundary. |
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
| Verification | TOOL-01, TOOL-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL local-capability registry contract**.
Semantic owner: `architecture/intelligence/tool-capability-plane.md`.
State owner: Capability Registry.
Thin-waist role: NO; invoked through `ToolCall` boundary.
Conforms to: `../contract-standard.md`.
Verification references: `TOOL-01`, `TOOL-02`.

## Required fields

`tool_id, schema_version, tool_version, manifest_digest, publisher_ref, signature_ref, revocation_epoch, name, description, input_schema_ref, output_schema_ref, capability_class, side_effect_class, execution_image_or_endpoint_digest, sandbox_profile_ref, network_policy_ref, filesystem_mount_refs[], required_authority_scope, required_data_classifications[], secret_binding_refs[], trust_zone_eligibility_refs[], resource_limit_ref, timeout_profile_ref?, rate_limit_profile_ref?, idempotency_profile_ref?, failure_profile_ref?, lifecycle_state, created_at, updated_at, provenance_refs[], trace_ref`.

`side_effect_class`: `READ_ONLY | DETERMINISTIC_COMPUTE | EXTERNAL_READ | EXTERNAL_SIDE_EFFECT | ACTION_MEDIATED_MUTATION`.

## Invariants

1. Registry entry/tool description does not grant invocation authority.
2. Tool credentials are bound/mediated outside model-visible arguments.
3. Model/tool descriptions are untrusted content for policy purposes.
4. Input/output schemas and versions are immutable once published; incompatible changes create new versions.
5. Side-effecting behavior cannot hide behind a `READ_ONLY` classification; classification is verified/reviewed.
6. Canonical mutation occurs only through Action-mediated semantics where required.
7. Tool result is a ToolResult/ToolArtifact, not domain Observation or canonical truth/state by itself. Observation requires a separate Evidence-linked extraction/promotion transition.
8. Session, ContextSnapshot, ToolCall and ActionIntent pin exact manifest_digest; mutable name/tag resolution cannot replace an approved capability.
9. Default-deny sandbox/network/secret policy blocks ambient credentials, host filesystem, canonical DB, SSRF, DNS rebinding, redirect and metadata-service access unless exactly bound.
10. Failure/timeout/retry/idempotency behavior is declared, not inferred ad hoc by Agent Runtime.

## Verification

Schema/version tests, credential isolation, prompt-injection through descriptions, authority mediation, side-effect classification, timeout/idempotency behavior and Action-bypass tests.
