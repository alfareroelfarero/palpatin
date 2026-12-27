# Контракты безопасности памяти и learning

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты безопасности памяти и learning` |
|---|---|
| Status | CANONICAL memory/learning assurance contracts. |
| Semantic owner | architecture/assurance/memory-learning-security.md. |
| Canonical state owner | Memory Write Gate; Procedure Registry. |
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
| Verification | MEM-01..MEM-02, LEARN-01, EVO-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL memory/learning assurance contracts**.  
Semantic owner: `architecture/assurance/memory-learning-security.md`.  
State owners: Memory Write Gate; Procedure Registry.  
Thin-waist role: NO.  
Conforms to: `../contract-standard.md`.
Verification references: MEM-01..MEM-02, LEARN-01, EVO-01.

## `ContentEnvelope`

Поля: `content_envelope_id`, `content_artifact_ref`, `provenance_ref`, `source_ref`, `derivation_refs`, `classification`, `purpose_scope`, `trust_class`, `taint_labels`, `instruction_eligibility`, `allowed_transformations`, `integrity_digest`, `parser_model_tool_versions`, `tenant_zone_scope`, `expires_at?`, `revocation_ref?`.

## `MemoryItem`

Поля: `memory_item_id`, `version`, `memory_class`, `content_envelope_ref`, `subject_scope`, `tenant_zone_scope`, `provenance_ref`, `trust_class`, `taint_labels`, `validation_status`, `retrieval_eligibility`, `valid_time?`, `system_from`, `system_to?`, `ttl`, `dependency_refs`, `conflict_refs`, `state`.

## `MemoryWriteDecision`

Поля: `memory_write_decision_id`, `proposal_ref`, `normalized_content_digest`, `memory_class`, `provenance_ref`, `trust_taint_assessment`, `scope`, `ttl`, `retrieval_eligibility`, `dedup_dependency_decision`, `policy_decision_ref`, `review_ref?`, `decision`, `decided_at`, `trace_id`.

`decision`: `REJECT | SESSION_ONLY | QUARANTINE | DURABLE_RESTRICTED | DURABLE_RETRIEVABLE`.

## `ProcedurePromotionBundle`

Поля: `promotion_bundle_id`, `procedure_candidate_ref`, `train_trace_manifest_digest`, `replay_manifest_digest`, `held_out_manifest_digest`, `adversarial_manifest_digest`, `non_overlap_proof_ref`, `baseline_refs`, `evaluator_ref_and_digest`, `metric_definitions`, `acceptance_thresholds`, `security_review_ref`, `approval_refs`, `canary_plan_ref`, `rollback_ref`, `state`.

**Review candidate UO-077:** bind evaluation evidence, independent approval and canary results to immutable candidate, evaluator, manifest, policy, gate and metric versions. Material changes invalidate the affected admission evidence unless independently justified equivalence is established. The candidate cannot choose its own replacement evaluator or acceptance threshold; reuse of a promotion bundle is not automatic authority.

## `OutcomeEligibilityDecision`

Поля: `outcome_eligibility_id`, `outcome_observation_ref`, `prediction_decision_action_refs`, `provenance_trust`, `coverage`, `censoring`, `selection_policy_ref`, `duplicate_dependency_refs`, `eligible_metrics`, `decision`, `review_ref?`.

## `EvaluationFirewall`

Поля: `evaluation_firewall_id`, `version`, `protected_evaluator_refs`, `protected_dataset_refs`, `protected_metric_refs`, `candidate_read_scopes`, `mutation_exclusions`, `independent_owner_refs`, `attestation_ref`, `effective_from`.

## Инварианты

- Untrusted content не повышает собственную instruction eligibility.
- Memory proposal не равен committed memory.
- Revoked/expired/quarantined item не участвует в retrieval.
- Procedure candidate не оценивает себя на собственных train traces.
- Candidate mutation не меняет gate, который её оценивает.
- Outcome eligibility предшествует calibration update.
- Learning никогда не расширяет authority напрямую.
