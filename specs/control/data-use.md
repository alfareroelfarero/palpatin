# Data-use contracts

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Data-use contracts` |
|---|---|
| Status | CANONICAL privacy/data-use boundary contracts. |
| Semantic owner | architecture/assurance/privacy-abuse-controls.md. |
| Canonical state owner | Privacy/Data-use Control; Export and Retention Controllers. |
| Thin-waist role | YES — PurposeBinding/DataUseDecision/ExportManifest. |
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
| Verification | PRIV-01..PRIV-04.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL privacy/data-use boundary contracts**.  
Semantic owner: `architecture/assurance/privacy-abuse-controls.md`.  
State owners: Privacy/Data-use Control; Export and Retention Controllers.  
Thin-waist role: YES — PurposeBinding/DataUseDecision/ExportManifest.  
Conforms to: `../contract-standard.md`.
Verification references: PRIV-01..PRIV-04.

## PurposeBinding

Поля: purpose_id, declared_use, actor_ref, tenant_ref, lawful_basis_or_consent_ref, allowed_data_classes, allowed_operations, recipient_scope, geographic_or_zone_constraints, valid_from, valid_until, revocation_ref, policy_version_ref.

## DataUseDecision

Поля: decision_id, request_digest, actor_context_ref, purpose_binding_ref, resource_and_field_refs, decision, obligations, minimization_plan, aggregation_thresholds, export_constraints, retention_effect, policy_version_ref, evaluated_at, expires_at, reason_codes, audit_ref.

Decision: ALLOW, ALLOW_WITH_OBLIGATIONS, DENY, UNKNOWN_REQUIRES_REVIEW.

## ExportManifest

Поля: export_id, requester_ref, recipient_ref, purpose_binding_ref, query_or_snapshot_ref, canonical_version_fence, field_manifest, row_and_group_counts, transformations, disclosure_risk_assessment_ref, format, encryption_and_key_recipient, expiry, watermark_ref, content_digest, policy_decision_ref, status, delivery_receipt_ref.

## DeletionRequest

Поля: deletion_id, scope_and_subject_refs, authority_ref, policy_basis_ref, canonical_targets, derived_target_classes, backup_handling, legal_hold_refs, deadline, status, evidence_refs, exceptions.

## DeletionEvidence

Поля: deletion_id, store_or_projection_ref, generation_or_checkpoint, action, result, completed_at, verifier_ref, residual_locations, exception_reason, signed_digest.

## PrivacyImpactAssessment

Поля: assessment_id, change_refs, data_categories, subjects, purposes, recipients, automated_decision_effects, threat_scenarios, minimization_controls, retention, human_review, residual_risk, approvers, validity_window, supersedes_ref.

## Инварианты

- Entitlement не заменяет DataUseDecision.
- Решение связано с точным request digest и становится stale при изменении payload, purpose, recipient, data version или policy.

**Review candidate UO-051:** at the last controlled release boundary enforce current purpose/use basis, recipient, exact field/row scope, applicable revocation and release obligations. A previously approved ExportManifest does not independently authorize later delivery. Any further release requires its own applicable authorization.
- Export выполняется только по manifest и не может расширить уже разрешённый scope.
- Deletion завершено только после учёта canonical, derived, cached, vector, audit-policy и backup semantics; исключения видимы.

**Review candidate UO-052:** recovery must reapply authoritative deletion/retention and revocation decisions before restored stores, projections or caches serve data. Unverified residual coverage is not completion. Preserve lawful holds and explicitly declared external-copy limitations; a revocation notice does not establish deletion at an uncontrolled recipient.
- UNKNOWN_REQUIRES_REVIEW не интерпретируется как ALLOW.
