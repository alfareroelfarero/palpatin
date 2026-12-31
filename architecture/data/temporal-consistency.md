# Время, причинность и согласованное чтение

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Время, причинность и согласованное чтение» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая implementation-blocking семантика.
Document role: **N1** within bitemporal/ordering/read-fence semantics.

## Четыре времени

- `source_event_time` — время по утверждению источника; недоверенное и допускает неопределённость.
- `observed_at` — когда наблюдающий источник/сенсор получил значение.
- `received_at` — когда PALPATINE принял envelope.
- `system_from/system_to` — интервал видимости committed version в canonical history.

`valid_from/valid_to` описывает, когда утверждение относится к миру. `system_from/system_to` — когда PALPATINE хранил эту версию как доступную. Интервалы half-open: `[from, to)`. Неизвестная граница остаётся `UNKNOWN`, а не минимальной/максимальной датой.

## `TemporalVersion`

Каждый belief/state-bearing object содержит `logical_id`, immutable `version_id`, valid interval, system interval, `committed_seq`, `supersedes_version_ref`, correction/retraction reason, time precision, timezone/calendar и source-clock trust/uncertainty.

System time устанавливает canonical owner; hostile source не может backdate authorization, TTL или commit order.

## Причинный порядок

Canonical ordering строится по owner aggregate sequence, transaction/command IDs и `causal_parent_ids[]`. Wall-clock timestamps не создают полный порядок между независимыми доменами. Join нескольких причин сохраняет все parents.

## Согласованный `WorldReadFence`

Query/BeliefState фиксирует:

- world commit/branch;
- ontology/schema version;
- policy version;
- entity-resolution snapshot;
- canonical owner high-water marks;
- projection checkpoint vector;
- `as_of_valid_time` и `as_of_system_time`;
- consistency mode.

Modes: `CANONICAL`, `READ_YOUR_WRITES`, `BOUNDED_STALENESS`, `EVENTUAL_EXPLICIT`.

Смешивание projection checkpoints, которым не соответствует ни один общий cutoff, запрещено. Query ждёт, идёт по canonical path или возвращает typed `INCONSISTENT_SNAPSHOT`/явно допустимый eventual result.

## Outbox/inbox

Canonical mutation и outbox append атомарны внутри owner transaction. Consumer фиксирует inbox/idempotency record и logical transition атомарно. At-least-once delivery, duplicates и reordering считаются нормой; aggregate sequence/fencing предотвращают stale writer.

## Late arrival и correction

Позднее Evidence создаёт новую system version для прошлого valid-time. Ответ `as known at T` исключает знания, committed после T. Correction не переписывает прошлую версию; retraction сохраняет lineage.

## Deletion и replay

Replay capability маркируется: `REPRODUCIBLE`, `HASH_VERIFIABLE_ONLY`, `REDACTED_BY_POLICY`, `SOURCE_UNAVAILABLE`. Законное удаление payload не маскируется обычным UNKNOWN и не отменяет существование lawful tombstone/audit metadata.

## Проверка

Late evidence, backdated correction, future-dated hostile record, clock rollback/skew, multi-parent causality, stale writer fencing, mixed projection checkpoints, outbox crash boundaries, duplicate consumer delivery, deletion-limited replay и schema/entity-resolution as-of replay.

## Proposed refinement: dependency-closed observation vs mutation fences

RESEARCH_GATED / non-normative on this branch until promotion. Preserve existing TemporalVersion and WorldReadFence.

For finite committed causal DAG and known predecessor metadata, the greatest eligible internal consistent cut is the union of all down-sets contained in the declared eligible event set. Topological inclusion of each eligible event whose immediate predecessors are included computes this cut. Missing predecessor metadata is unresolved, not implicitly absent. If the requested minimum fence cannot be satisfied, wait, canonical fallback, or typed degraded/inconsistent/denied result as allowed by the request. This theorem does not establish freshness, serializable writes, external event truth or authorized disclosure of all causal ancestors.

Distinguish the observation fence (the causal/system-time cut used to answer) from mutation validation dependencies (current read-set versions, predicate/range dependencies, authority, schema and resource reservations checked at consequential boundary). A causally consistent prior cut does not authorize stale mutation. Valid-world time remains distinct; historical payload retention/redaction limits remain explicit. Confidential ancestor metadata may be validated inside trusted boundary without release; authorization and noninterference are separate obligations.

Source: [Typed information geometry](../../research/FOUNDATIONS.md#4-typed-information-geometry). Extend TMP-01, TMP-02, DB-02, PROJ-01, QRY-01 and AUTH-02 only after exact case review.

## Consolidated historical admission — review candidate UO-002 / UO-031 / UO-041 / UO-042

REVIEW_REQUIRED; shared candidate rule, not normative promotion. For a historical system-time cut, require the applicable acquisition-time exclusion, owner-committed eligible version visible at that cut, declared valid-time interval and required causal coverage. Missing predecessor/version metadata is unresolved. A received but uncommitted record is not canonical historical knowledge. Provenance and inference eligibility are evaluated in the declared historical profile; present authorization to disclose is separate and never inferred from old authorization. Full reconstruction depends on lawful retention and available dependencies; report the declared replay capability rather than reconstruct deleted data from hashes or tombstones. Evidence and BeliefState specialize this single temporal rule. The mathematical foundations retain their necessary retrieval-time exclusion; no separate definition of historical admission is introduced.
