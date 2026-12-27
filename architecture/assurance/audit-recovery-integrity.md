# Целостность аудита, backup и recovery

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Целостность аудита, backup и recovery» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая high-assurance/reliability архитектура.
Document role: **N2 + A1** within audit/recovery-integrity scope.

## Независимый audit owner

Ordinary Trace оптимизируется для observability; consequential AuditRecord — для доказуемости. Audit Ledger имеет отдельную write identity и не принимает update/delete от application/tool/agent runtime.

**Review candidate UO-095:** distinguish owner-atomic durable audit intent/event from independently acknowledged AuditRecord. Declare the required evidence at each protected commit/release boundary and fail-closed or qualified emergency behavior during audit outage. An outbox row alone is not independent audit completion; an acknowledgement watermark alone does not establish per-request audit coverage. The proposed initial exact-read test profile requires independent receipt for disclosure, without claiming a distributed atomic commit.

Records упорядочиваются owner sequence, собираются в hash-chained signed segments и периодически получают внешний witness/anchor или WORM checkpoint по deployment profile. Security/authorization/effect/audit-of-audit events не подлежат sampling.

Clock quality, signer/key version и gaps являются явными. При потере audit sink consequential Actions fail closed либо переходят в заранее утверждённый emergency mode с локальным signed buffer и строгим ceiling.

## SecurityEvent и Incident

SecurityEvent отделён от Trace. Incident lifecycle: DETECTED -> TRIAGED -> CONTAINING -> CONTAINED -> RECOVERING -> MONITORING -> CLOSED. Compromised agent/tool не имеет права подавить event или закрыть incident.

Incident фиксирует assets, identities, indicators, timeline, evidence-preservation holds, containment Actions, operating-mode changes, recovery and postmortem decisions.

## BackupSet

Backup — consistent cut canonical stores, outbox/inbox, blobs, ontology/schema, policy/config, audit checkpoints, package/deployment manifests и key references. Signed manifest содержит digests, generation/anti-rollback counter, encryption/key domain, high-water marks и restore compatibility.

Backup не включает plaintext secrets. Ключи имеют отдельный recovery/escrow process. Immutable/offline copies и restore quarantine определяются deployment profile.

## Restore

Restore выполняется в isolated environment:

1. verify manifest/signatures/revocation/anti-rollback;
2. decrypt through recovery authority;
3. restore canonical owners;
4. verify audit chain and artifact digests;
5. rebuild projections;
6. enumerate pending/unknown Actions, delegations, jobs and automations;
7. revalidate policy/identity/source/package state;
8. reconcile external effects;
9. enable read-only/manual mode;
10. enable external Actions последними после review.

Старый backup не возвращает revoked grant/policy/package в active state автоматически.

## Recovery semantics

RecoveryPoint declares RPO/RTO per owner and trust zone. Partial/corrupt/missing artifact creates typed gap. Replay ability: reproducible/hash-only/redacted/source-unavailable. Point-in-time recovery не повторяет outbox effect без inbox/idempotency/reconciliation check.

## Проверка

Audit edit/delete/reorder/backdate/gap; signing-key rotation/revocation; audit outage; partial/corrupt/old/malicious backup; lost key; missing blob; poisoned projection; identity/policy store loss; unknown external effect; pending automation after restore; anti-rollback; isolated validation; full restore drill.
