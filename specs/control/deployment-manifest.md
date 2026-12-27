# DeploymentManifest Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `DeploymentManifest Contract` |
|---|---|
| Status | CANONICAL thin-waist deployment contract. |
| Semantic owner | architecture/control/deployment-lifecycle.md. |
| Canonical state owner | Deployment Controller. |
| Thin-waist role | YES — deployment/version boundary. |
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
| Verification | DEP-01, DEP-02, SUP-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL thin-waist deployment contract**.
Semantic owner: `architecture/control/deployment-lifecycle.md`.
State owner: Deployment Controller.
Thin-waist role: YES — deployment/version boundary.
Conforms to: `../contract-standard.md`.
Verification references: `DEP-01`, `DEP-02`, `SUP-01`.

## Purpose

Describes one immutable, reproducible deployment configuration and all semantically relevant versions needed to understand runtime behavior.

## Required fields

`deployment_id, schema_version, manifest_version, environment, deployment_profile_ref, owner_ref, application_artifact_ref, application_artifact_digest, ontology_version, policy_bundle_version, agent_versions[], model_profiles[], tool_versions[], source_connector_versions[], inference_profile_versions[], schema_read_versions[], schema_write_versions[], migration_refs[], trust_zone_refs[], runtime_assurance_policy_refs[], feature_flag_snapshot, config_digest, artifact_attestation_refs[], created_by_ref, approved_by_refs[], rollout_strategy_ref, rollback_target_ref?, lifecycle_state, created_at, activated_at?, retired_at?, trace_ref`.

## Lifecycle

`DRAFT | VALIDATED | STAGED | PILOT | CANARY | ACTIVE | DEPRECATED | RETIRED | FAILED_ROLLOUT`.

Rollback is a new governed deployment decision targeting a known-good immutable manifest/version; it does not erase the failed deployment history.

## Invariants

1. An activated manifest is immutable.
2. Runtime state reports the effective `deployment_id/manifest_version`.
3. Deployment is reproducible to the declared level from retained immutable artifacts/configuration and external-provider references.
4. Trust, authority, egress, Action, runtime-assurance and scientific-profile changes appear as reviewable manifest diffs.
5. Canary/pilot promotion requires the declared evaluation design; repeated observation cannot silently reuse fixed-sample statistics under optional stopping.
6. Missing artifact/attestation/config dependency prevents a deployment from claiming reproducibility/qualification.
7. Feature flags cannot bypass semantic-owner contracts or activate `RESEARCH_GATED` production dependencies without promotion evidence.
8. Rollback preserves schema/state compatibility rules and effect/recovery obligations.

## Verification

Manifest reproducibility, immutable activation, version/digest resolution, rollback tests, profile-diff review, canary evidence linkage, missing-artifact failure and research-gate isolation.
