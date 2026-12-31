# Канонический каталог событий

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Канонический каталог событий» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: implementation-blocking logical event grammar. Transport может быть owner-local outbox/job table, queue или broker; semantics не меняются.

## Envelope и ordering

Каждое событие использует EventEnvelope: event_id, event_type, producer_owner, aggregate_id, aggregate_version, producer_commit_sequence, occurred_at_or_valid_time, recorded_at, actor_or_workload_ref, tenant_and_zone, correlation_id, causation_id, trace_id, schema_version, classification, payload_digest, payload_or_ref.

Owner-local commit sequence определяет порядок aggregate transitions. Source timestamp является data и не определяет authorization freshness, lease, TTL, retry или deduplication. Delivery — at least once; consumer хранит inbox/dedup state. Mutation aggregate и append outbox атомарны. Event сообщает свершившийся canonical transition; command просит его выполнить. Один message type не используется в обеих ролях.

## Семантика имён

Формат: domain.aggregate.fact_in_past_tense. Published schema фиксирует required fields, owner, partition/order key, compatibility и data classification. Суффикс failed означает, что конкретная attempt завершилась без подтверждённого эффекта; uncertain external effect использует отдельный effect_unknown event.

**Review candidate UO-025:** separate attempt failure from a definitive external effect failure. In particular action.effect_failed requires the authoritative negative evidence defined by [Functions and Actions](functions-actions.md); missing confirmation or timeout alone yields action.effect_unknown. Do not infer no effect from a failed local attempt. The event envelope must identify the applicable attempt/effect class and receipt evidence.

## Resource, identity, policy и privacy

- resource.created, resource.version_published, resource.version_deprecated, resource.dependency_changed;
- identity.principal_registered, identity.credential_revoked, identity.grant_issued, identity.grant_revoked;
- policy.bundle_published, policy.decision_recorded, policy.obligation_failed;
- privacy.purpose_bound, privacy.data_use_decided, privacy.export_manifest_approved, privacy.export_delivered;
- privacy.deletion_requested, privacy.deletion_location_completed, privacy.deletion_completed, privacy.deletion_exception_recorded.

## Data, ingestion и evidence

- data.asset_registered, data.dataset_version_published, data.binding_activated, data.binding_degraded;
- source.registered, source.authorization_changed, source.quality_assessed;
- connector.run_started, connector.checkpoint_committed, connector.run_completed, connector.run_failed, connector.run_partial;
- artifact.committed, artifact.quarantined, artifact.retired;
- evidence.committed, evidence.revised, evidence.retracted;
- observation.recorded, observation.corrected, observation.invalidated;
- assurance.dependency_assessed, assurance.coverage_assessed, assurance.quality_assessed.

Evidence committed не означает, что содержимое источника истинно. Observation recorded означает только атрибутированное наблюдение/сообщение. Claim создаётся отдельным переходом.

## Epistemic, entity и Ontology

- claim.created, claim.support_changed, claim.contested, claim.retracted;
- belief.state_published, hypothesis.created, hypothesis.status_changed;
- prediction.issued, prediction.superseded, prediction.expired;
- event.occurrence_recorded, event.schedule_changed;
- entity.created, entity.assertion_changed;
- entity_resolution.proposed, entity_resolution.reviewed, entity_resolution.merged, entity_resolution.split, entity_resolution.reverted;
- ontology.schema_published, ontology.schema_deprecated;
- ontology.transaction_committed, ontology.change_committed.

## Projection и Query

- projection.build_started, projection.checkpoint_reached, projection.validation_completed, projection.ready, projection.cutover_completed, projection.retired;
- query.started, query.completed, query.denied, query.failed;
- query.snapshot_inconsistent, query.canonical_fallback_used;
- context.snapshot_created, context.snapshot_rejected, context.snapshot_expired.

Query result может храниться как receipt, но event payload не должен раскрывать data, запрещённые event consumer.

## Model, agent и planning

- model.profile_published, model.profile_revoked;
- model.run_started, model.run_completed, model.run_failed, model.egress_blocked;
- agent.version_published, agent.session_created, agent.session_state_changed, agent.session_completed;
- agent.plan_published, agent.task_state_changed, agent.cancellation_requested;
- acquisition.proposed, acquisition.authorized, acquisition.completed, acquisition.rejected.

## Budget, compute, tool и delegation

- budget.reservation_created, budget.reservation_committed, budget.reservation_released, budget.reconciled, budget.exhausted;
- compute.job_admitted, compute.job_placed, compute.job_started, compute.job_checkpointed, compute.job_completed, compute.job_failed, compute.effect_unknown;
- artifact.version_published, artifact.signature_revoked;
- tool.manifest_published, tool.manifest_revoked;
- tool.call_authorized, tool.call_started, tool.call_completed, tool.call_failed, tool.effect_unknown;
- delegation.issued, delegation.narrowed, delegation.revoked;
- remote_task.dispatched, remote_task.completed, remote_task.rejected, remote_task.effect_unknown.

## Workflow и Automation

- workflow.definition_published, workflow.instance_started, workflow.transition_committed;
- workflow.wait_entered, workflow.signal_accepted, workflow.signal_rejected, workflow.instance_completed, workflow.instance_failed;
- automation.definition_approved, automation.activated, automation.paused, automation.retired;
- automation.trigger_accepted, automation.trigger_deduplicated, automation.condition_evaluated;
- automation.effect_proposed, automation.run_completed, automation.run_skipped, automation.run_failed, automation.effect_unknown.

## Action

- action.proposed, action.validated, action.rejected;
- action.authorization_recorded, action.authorization_stale;
- action.intent_committed, action.dispatch_started;
- action.effect_confirmed, action.effect_failed, action.effect_unknown;
- action.reconciliation_started, action.reconciliation_observed;
- action.compensation_proposed, action.compensation_started, action.compensation_completed, action.compensation_failed;
- action.completed.

Ни action.dispatch_started, ни timeout не являются доказательством effect. Только EffectReceipt/independent reconciliation создаёт confirmed/failed transition.

## Branch, scenario, application и package

- branch.created, branch.change_committed, branch.validation_completed, branch.review_recorded;
- branch.approval_invalidated, branch.merge_started, branch.merged, branch.conflicted, branch.abandoned;
- scenario.created, scenario.started, scenario.simulated_effect_recorded, scenario.completed, scenario.invalidated;
- application.version_published, application.version_revoked;
- package.version_published, package.publisher_revoked;
- installation.planned, installation.completed, installation.failed;
- migration.started, migration.completed, migration.failed;

## Deployment, federation, assurance и recovery

- deployment.validated, deployment.staged, deployment.canary_started, deployment.activated, deployment.rolled_forward, deployment.retired;
- workload.attested, workload.attestation_rejected, workload.health_changed;
- transfer.package_sent, transfer.package_received, transfer.package_rejected, transfer.sequence_gap_detected;
- federation.resync_started, federation.resync_completed, federation.conflict_recorded;
- trace.completed, audit.record_appended, audit.checkpoint_witnessed, audit.integrity_failed;
- outcome.observed, outcome.eligibility_assessed, causal_assessment.published;
- evaluation.run_completed, evaluation.leakage_detected, calibration.result_published, calibration.drift_detected;
- procedure.candidate_created, procedure.promotion_decided, procedure.canary_started, procedure.published, procedure.revoked;
- evolution.candidate_created, evolution.promotion_decided, evolution.rollback_started;
- backup.generation_completed, restore.run_started, restore.validation_failed, restore.run_completed;
- security.event_recorded, incident.opened, incident.state_changed;
- emergency.mode_activated, emergency.mode_released.

## Compatibility и verification

Event consumer объявляет supported schema range и поведение для unknown field/type. Breaking semantic reinterpretation требует нового event type/version и migration. Contract tests проверяют aggregate order, duplicate/out-of-order delivery, crash between commit/publish, redaction, unknown event quarantine и replay from checkpoint. Канонические cases: EVT-01, DB-01, WF-01, ACT-01 и FED-01 в [Verification Matrix](../assurance/verification-matrix.md).
