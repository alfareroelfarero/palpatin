# Контракты audit, incident и recovery

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты audit, incident и recovery` |
|---|---|
| Status | CANONICAL assurance contracts. |
| Semantic owner | architecture/assurance/audit-recovery-integrity.md. |
| Canonical state owner | Independent Audit Ledger; Security Control Plane; Recovery Controller. |
| Thin-waist role | NO — composite assurance family. |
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
| Verification | AUD-01..AUD-02, IR-01, REC-01..REC-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL assurance contracts**.  
Semantic owner: `architecture/assurance/audit-recovery-integrity.md`.  
State owners: Independent Audit Ledger; Security Control Plane; Recovery Controller.  
Thin-waist role: NO — composite assurance family.  
Conforms to: `../contract-standard.md`.
Verification references: AUD-01..AUD-02, IR-01, REC-01..REC-02.

## AuditRecord

Поля: audit_record_id, audit_stream_ref, owner_sequence, record_type, actor_runtime_refs, subject_refs, action_policy_effect_refs, payload_digest_or_minimized_fields, classification, occurred_at, recorded_at, clock_quality, previous_record_hash, signer_ref, signature_ref, trace_ref.

## AuditCheckpoint

Поля: checkpoint_id, stream_range, first_last_sequence, merkle_or_segment_digest, signer_and_key_version, witness_ref?, created_at, verification_status.

## SecurityEvent

Поля: security_event_id, event_type, severity, detection_source_ref, affected_assets, actor_runtime_refs, indicators, evidence_refs, observed_at, recorded_at, containment_recommendation, audit_refs, state.

## Incident

Поля: incident_id, severity, security_event_refs, affected_scope, accountable_owner, timeline_refs, preservation_hold_refs, containment_action_refs, operating_mode_changes, recovery_run_refs, root_cause_status, postmortem_ref?, state.

## BackupSet

Поля: backup_set_id, generation, canonical_owner_high_water_marks, component_manifests, blob_manifest, ontology_schema_refs, policy_config_refs, audit_checkpoint_refs, encryption_key_domain_ref, created_at, integrity_digest, signer_ref, signature_ref, retention_class, state.

## RecoveryPoint

Поля: recovery_point_id, backup_set_ref, point_in_time, owner_rpo_rto, compatibility_manifest_ref, known_gaps, verification_status.

## RestoreRun

Поля: restore_run_id, recovery_point_ref, isolated_environment_ref, verifier_refs, step_results, restored_high_water_marks, integrity_results, pending_reconciliation_refs, active_grants_policy_packages_review, operating_mode, approval_refs, state, started_at, completed_at?.

## ReconciliationItem

Поля: reconciliation_item_id, item_type, source_ref, pre_failure_state, restored_state, external_observation_refs, required_revalidation, decision, owner_ref, state.

## OperatingMode

Values: NORMAL | NO_MODEL | NO_EGRESS | IDENTITY_DEGRADED | POLICY_STALE | READ_ONLY | ISOLATED | QUARANTINE | RECOVERY.

Инварианты:

- Audit is append-only, sequenced, integrity-verifiable and independently writable.
- Backup generation cannot silently roll back active authority.
- External actions/delegations revalidate after restore.
- External action enablement is the last recovery step.
- Agent Runtime cannot clear Incident or Emergency OperatingMode.
