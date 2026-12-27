# Evidence Contract

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Evidence Contract` |
|---|---|
| Status | CANONICAL. |
| Semantic owner | architecture/data/evidence-ingestion-versioning.md with epistemic semantics from architecture/data/formal-mathematical-foundations.md. |
| Canonical state owner | Evidence Ledger. |
| Thin-waist role | YES — epistemic boundary. |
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
| Verification | EPI-01, EVD-01.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL**.
Semantic owner: `architecture/data/evidence-ingestion-versioning.md` with epistemic semantics from `architecture/data/formal-mathematical-foundations.md`.
State owner: Evidence Ledger.
Thin-waist role: YES — epistemic boundary.
Conforms to: `../contract-standard.md`.
Verification references: `EPI-01`, `EVD-01`.

## Purpose

`Evidence` records a retained/versioned source artifact or observation payload plus provenance. Possessing Evidence does not imply that its content is true.

## Required fields

`evidence_id, schema_version, object_version, source_ref, source_record_ref?, provenance_identity, content_ref, content_hash, media_type, event_at?, observed_at?, retrieved_at, accepted_at?, valid_time?, system_time, parser_or_extractor_ref?, extraction_metadata?, classification_ref, retention_policy_ref, authorization_basis_ref, provenance_ref, lifecycle_state, created_at, trace_ref`.

## Lifecycle

`CANDIDATE | ACCEPTED | QUARANTINED | SUPERSEDED | RETENTION_TOMBSTONED`.

`QUARANTINED` Evidence is retained for audit/forensics under policy but excluded from ordinary inference unless explicitly allowed.

## Invariants

1. `Evidence != Truth(content)`.
2. Source updates create new Evidence/version/provenance identities rather than silently rewriting history.
3. `event_at`, `observed_at`, `retrieved_at`, `accepted_at` and system time are not interchangeable.
4. Historical belief reconstruction cannot consume Evidence retrieved after the requested system-time cut.

**Review candidate UO-031:** specialize the shared historical admission rule UO-002/UO-031/UO-041/UO-042 in [Temporal Consistency](../../architecture/data/temporal-consistency.md) for eligible Evidence versions; retrieval time alone is insufficient.
5. Duplicate provenance identity does not create new independent support.
6. Evidence itself is not a Claim; normalization/extraction creates typed Observations/Claims through explicit versioned transforms.
7. Retention/deletion may remove protected content while preserving only lawful minimal tombstone/audit metadata.
8. Parser/model-generated extraction never changes the original Evidence payload in place.

## Verification

Append/version history tests, bitemporal non-leakage, content/hash consistency, duplicate-provenance tests, quarantine behavior, retention/tombstone handling and Evidence→Claim lineage integrity.
