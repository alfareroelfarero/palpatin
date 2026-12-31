# State and Consistency Model

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «State and Consistency Model» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED logical consistency contract**.

## Canonical vs derived state
Canonical ownership follows `../core/component-catalog.md` and spans control, data, semantic, execution and assurance state. Ontology is the authoritative semantic contract/world-model layer; it is **not** the sole owner of all operational state.

- Evidence is immutable/versioned source-grounded state under retention policy.
- Claims/epistemic projections preserve temporal history and provenance.
- Ontology owns semantic types/relations/interfaces and governed semantic assertions.
- Resource/configuration, Actions, workflows and assurance artifacts retain their own canonical owners.
- Search/graph/index/context views are derived materializations.

## Mutation ordering
Consequential target mutation occurs only through a governed Action/owner transition. Derived projections update after the canonical commit through versioned change/outbox semantics.

## Concurrency contract
Every mutable canonical owner declares a persistence isolation/correctness model. Where concurrent updates may violate invariants, use serializable transactions or explicit version/precondition conflict detection with documented accepted anomalies.

**Review candidate UO-004 (not yet normative):** validation for a protected cross-owner predicate covers all semantic dependencies, not merely the write target's version. Include range/absence reads where they affect the predicate. Validate atomically with the protected commit or specify a coordinator/reservation or non-atomic workflow whose intermediate states preserve the declared invariants. Accepted anomalies cannot violate a protected law. See [transition algebra](../../research/FOUNDATIONS.md#3-law-independence-and-transition-algebra).

For optimistic mutation of versioned target `r`, an expected-version predicate is mandatory when stale overwrite would be unsafe:

`expected_version(r)=current_version(r)`

must hold at commit or the transition yields `CONFLICT`.

## Idempotency and external effects
Logical retries use stable idempotency identity or equivalent deduplication. External effects that cannot be proven idempotent use `EFFECT_UNKNOWN`/reconciliation rather than blind replay.

## Read consistency
Queries expose the canonical/materialization version/checkpoint relevant to correctness. A stale derived projection may be served only under an explicit freshness contract; it never redefines canonical commit order.

## Projection equivalence
For rebuildable projection `P_v=F_v(X)`, incremental maintenance is accepted only when validation establishes equivalence to recomputation under declared semantics.

## Deletion
Deletion/rectification is a governed lifecycle transition with retention/tombstone rules. Referential integrity and required lineage remain valid without treating audit as an exemption from lawful deletion.

## Verification
Use isolation/anomaly tests, stale-write property tests, duplicate-delivery/fault injection, temporal replay and full-rebuild-vs-incremental differential tests. The selected database engine's guarantees are evidence for, not a substitute for, the PALPATINE invariant model.
