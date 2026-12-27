# CapabilityCard Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `CapabilityCard Contract` |
|---|---|
| Status | CANONICAL capability-advertisement contract. |
| Semantic owner | architecture/execution/capability-delegation.md and architecture/intelligence/tool-capability-plane.md. |
| Canonical state owner | Capability Registry. |
| Thin-waist role | NO; advertisement referenced by local mediation/delegation. |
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
| Verification | TOOL-02, DEL-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL capability-advertisement contract**.
Semantic owner: `architecture/execution/capability-delegation.md` and `architecture/intelligence/tool-capability-plane.md`.
State owner: Capability Registry.
Thin-waist role: NO; advertisement referenced by local mediation/delegation.
Conforms to: `../contract-standard.md`.
Verification references: `TOOL-02`, `DEL-01`.

## Required fields

`capability_id, schema_version, capability_version, provider_ref, name, description, input_schema_ref, output_schema_ref, capability_class, side_effect_class, required_data_classes[], declared_resource_profile?, declared_latency_profile?, trust_or_attestation_refs[], supported_delegation_scope?, lifecycle_state, created_at, updated_at, provenance_refs[], trace_ref`.

`side_effect_class`: `READ_ONLY | DETERMINISTIC_COMPUTE | EXTERNAL_READ | EXTERNAL_SIDE_EFFECT | CANONICAL_MUTATION_VIA_ACTION_ONLY`.

## Invariants

1. CapabilityCard is an advertisement/schema, not authority or proof of trust.
2. Invocation always passes local policy/authority/tool mediation.
3. Provider-declared latency/quality/capabilities are claims until locally validated/attested where required.
4. Side-effect classification determines which additional Action/reconciliation controls apply.
5. Capability schema/version is immutable once published; incompatible changes create a new version.
6. Remote capability cannot declare itself exempt from local review/egress/classification rules.
7. Malicious descriptions are untrusted metadata and cannot become policy/instructions.

## Verification

Schema/version tests, malicious-description prompt injection, authority mediation, side-effect classification, forged/expired attestation and provider-claim validation.
