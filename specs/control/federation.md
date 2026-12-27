# Контракты федерации

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты федерации` |
|---|---|
| Status | CANONICAL federated-profile contracts. |
| Semantic owner | architecture/high-assurance/authority-federation.md и architecture/high-assurance/data-transfer-gateway.md |
| Canonical state owner | Federation Gateway. |
| Thin-waist role | YES — TransferPackage/TransferReceipt. |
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
| Verification | FED-01..FED-02.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL federated-profile contracts**.  
Semantic owners: `architecture/high-assurance/authority-federation.md` and `architecture/high-assurance/data-transfer-gateway.md`.  
State owner: Federation Gateway.  
Thin-waist role: YES — TransferPackage/TransferReceipt.  
Conforms to: `../contract-standard.md`.
Verification references: FED-01..FED-02.

## FederationNode

Поля: node_id, owning_domain, identity_key_refs, trust_zone, local_schema_ontology_versions, policy_profile_ref, capability_floor_by_operating_mode, revocation_epoch, state.

## PeerRelationship

Поля: peer_relationship_id, local_node_ref, remote_node_ref, allowed_purposes, classifications, schema_mapping_refs, transfer_directions, rate_budget, key_refs, effective_from, expires_at, revocation_epoch, state.

## TransferPackage

Поля: transfer_package_id, peer_relationship_ref, origin_node, destination_node, sender_epoch, sender_sequence, nonce, payload_or_ref, payload_digest, schema_version, ontology_mapping_ref, classification, purpose_and_allowed_use, retention, provenance_ref, created_at, expires_at, correction_or_supersedes_ref?, visited_domain_ids, hop_limit, signer_ref, signature_ref.

## FederationReceipt

Поля: federation_receipt_id, transfer_package_ref_and_digest, receiver_node, receive_sequence, verification_results, decision, quarantine_or_import_refs, correction_mapping_ref?, received_at, signer_ref, signature_ref.

## RevocationNotice

Поля: revocation_notice_id, peer_or_key_or_package_ref, revocation_epoch, reason, effective_at, replacement_ref?, signer_ref, signature_ref.

## ResyncManifest

Поля: resync_manifest_id, peer_relationship_ref, sender_epoch, sequence_range, package_digests, correction_revocation_refs, gap_status, created_at, signature_ref.

Инварианты:

- Package accepted at most once per bilateral sequence/digest.
- Package never carries authority or credentials.
- Receiving node owns local truth/resolution decision.
- Expired/revoked/stale packages do not silently import.
- Re-export requires new authorized package and loop checks.
