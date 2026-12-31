# Логическая API-поверхность

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Логическая API-поверхность» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: implementation-blocking, protocol-neutral. HTTP/RPC/event transport и language bindings могут меняться; ownership, request binding, failure semantics и authorization не меняются.

## Общий command contract

Command содержит command_id, expected aggregate version, actor/workload identity, tenant/zone, purpose, normalized payload digest, policy context, budget/idempotency scope, correlation/causation/trace, deadline и schema version. Успех возвращает canonical ID/version, commit sequence и event references. Rejection возвращает typed reason без state mutation.

## Общий query contract

Query содержит actor, purpose, tenant/zone, resource/property scope, temporal selector, projection/freshness constraints, consistency/fallback policy, bounds и output classification. QueryResult возвращает items, provenance, WorldReadFence, projection versions, coverage/quality/UNKNOWN reasons, policy obligations и cursor.

## Control APIs

- Resource API: create identity, publish/deprecate immutable version, resolve dependencies.
- IAM API: principals, credentials, grants, delegation, revocation and break-glass lifecycle.
- Policy API: evaluate exact operation/payload; return allow/deny/review/obligations and expiry.
- Privacy API: bind purpose, decide data use, approve export manifest, request/verify deletion.
- Budget API: reserve, commit, release, extend under ceiling, reconcile actual usage.
- Emergency API: inspect/activate/release independently authorized operating mode.

## Data APIs

- Data Catalog API: assets, datasets, schemas, bindings, streams and virtual capabilities.
- Source API: authorization, coverage, quality, refresh and retirement.
- Connector API: plan/start/cancel/resume run and commit monotonic checkpoint.
- Artifact API: content-addressed put/read/quarantine/retire under classification policy.
- Evidence API: immutable commit, revision/retraction and provenance traversal.
- Observation API: record/correct/invalidate attributed observation.
- Assurance API: dependency, coverage, quality and uncertainty assessments.

## Semantic и epistemic APIs

- Epistemic API: create/status/retract Claims, Hypotheses and Predictions; publish BeliefState.
- Identity Mastering API: propose/review merge/split, cannot-link and revert.
- Ontology Schema API: types, properties, relationships, interfaces, compatibility and migration.
- Ontology Transaction API: typed read/mutate/batch with version preconditions and atomic owner outbox.
- Ontology CDC/History API: subscriptions, snapshots, historical versions and change stream.
- Query API: policy-aware bitemporal query with coherent projection fence and canonical fallback.
- Materialization API: build/validate/publish/cut over/rebuild search, graph, state and vector views.

## Intelligence APIs

- Context API: compile/inspect policy-filtered immutable ContextSnapshot.
- Model API: publish/revoke ModelProfile and invoke normalized ModelRun through egress controls.
- Agent API: publish AgentVersion; create/resume/cancel Session; submit turn/trigger; inspect plan/tasks/trace.
- Active Intelligence API: propose information acquisition, estimate value/cost/risk and request authorization.
- Memory API: checkpoint execution branch, propose durable memory, expire/revoke MemoryItem.
- Procedure API: submit candidate, run isolated evaluation, approve/canary/publish/revoke.

## Capability и Compute APIs

- Capability Registry API: discover authorized metadata and publish/revoke digest-pinned ToolManifest.
- Tool API: validate/authorize/invoke/cancel/reconcile typed ToolCall.
- Delegation API: issue/narrow/revoke capability and submit/inspect RemoteTask.
- Compute API: declare capability/runtime, submit/admit/place/cancel/reconcile ComputeJob, publish artifact.

## Execution APIs

- Workflow API: publish definition; start/signal/resume/cancel/migrate instance; inspect state/history.
- Automation API: validate/approve/activate/pause definition; accept trigger; inspect/cancel/reconcile run.
- Action API: validate/preview proposal; review exact diff; authorize; commit intent; dispatch; reconcile; propose compensation; inspect receipt/history.
- Branch API: create/read/diff/rebase/validate/review/merge/abandon WorldBranch.
- Scenario API: create/run/pause/compare/invalidate ScenarioState using simulation-only adapters.

## Platform и product APIs

- Schema Compiler API: validate canonical type system and generate signed schemas/clients/tests.
- Application API: publish/revoke ApplicationDefinition and resolve runtime scopes.
- Package API: publish/resolve/install/upgrade/rollback SolutionPackage with digest and semantic diff.
- Offering API: offerings, entitlements, quotas and SLO profiles; never an authorization API.
- Metering API: append/reconcile usage against trace/resource/price snapshot without epistemic mutation.
- Export/Portability API: produce purpose-bound neutral versioned package and delivery receipt.

## Deployment, federation и assurance APIs

- Deployment API: validate/stage/canary/activate/deprecate and execute rollback/forward-recovery plan.
- Runtime Inventory API: report lease, health and verifiable attestation.
- Federation API: propose/approve/send/receive/deduplicate/revoke/resync bilateral TransferPackage.
- Trace/Lineage API: retrieve authorized end-to-end execution and source-to-outcome lineage.
- Independent Audit API: append only; verify sequence/hash/witness checkpoints; no update/delete endpoint.
- Outcome API: record eligible observation; preserve ascertainment and temporal semantics.
- Evaluation/Calibration API: register immutable datasets/splits/protocols, run, publish validity/result/drift.
- Incident API: record SecurityEvent; open/transition/close Incident under independent authorization.
- Recovery API: create/verify BackupSet; start/validate/cut over RestoreRun.

## API invariants

- Прямой untyped database mutation API не публикуется.
- Agent/model/tool/application вызывает те же owner APIs и не получает скрытого privileged path.
- Entitlement, human review и prompt не заменяют PolicyDecision/DataUseDecision.
- Approval связан с exact normalized digest и становится stale при изменении target, payload, versions, purpose, branch head или policy.
- Pagination, timeouts, cancellation, quotas и response bounds обязательны для collection/stream APIs.
- Idempotency не предполагается: она доказана endpoint contract или retry запрещён.
- Typed errors различают deny, invalid, conflict, stale, budget exhausted, unavailable, inconsistent snapshot и `EFFECT_UNKNOWN`.
- Consequential response ссылается на audit/trace; sensitive payload не обязан дублироваться в audit.
- Version negotiation и compatibility manifest обязательны; silent semantic downgrade запрещён.

State transitions определены в [State Machines](../execution/state-machines.md), события — в [Event Catalog](../execution/event-catalog.md), owner boundaries — в [Canonical State Ownership](../core/canonical-state-ownership.md).
