# ResourceBudget Ledger

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «ResourceBudget Ledger» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая FinOps/reliability boundary.
Document role: **N1** within atomic hierarchical budget semantics.

Budget — не mutable counter внутри каждого agent. Единственный ledger выдаёт atomic reservations с fencing tokens. Перед model/tool/compute/delegation dispatch резервируется worst-case amount; после receipt usage commit/release/reconcile.

Иерархия сохраняет ресурсы: root deployment/session budget -> agent/task -> tool/remote job. Параллельные children не могут каждый увидеть один и тот же остаток. Max depth, fan-out, concurrency, request rate, context size, tokens, wall time, external calls и monetary cost являются независимыми typed dimensions.

Admission также учитывает priority lanes и emergency capacity. Denial-of-wallet/recursive explosion останавливаются control plane независимо от модели.

Проверки: 100 concurrent reservations; retry storm; recursive delegation; stale fencing token; cancellation propagation; expired reservation; provider price change; late billing; currency/rounding; budget ledger outage.

## Consolidated exposure and settlement — review candidates UO-059 / UO-060 / UO-062 / UO-063

REVIEW_REQUIRED; shared candidate rule, not normative promotion. For a nonnegative additive cumulative-cost dimension, enforce posted settlement plus conservative outstanding exposure <= hard limit at the atomic ledger owner. Every admitted attempt has an enforceable conservative maximum including applicable price, rounding and late charges; where no such maximum exists, reject the hard-capped profile or separately review a weaker risk profile. Any actual overrun remains visible and blocks unsafe further admission.

A reservation before dispatch can be released only after fencing out subsequent dispatch under that reservation. After dispatch, timeout, cancellation request or lease expiry alone cannot release possible incurred or future charges. Authoritative partial settlement transfers the proven amount into posted usage while retaining a sufficient bound on all remaining exposure; final settlement requires closure evidence. Independently fund every additional attempt, including overlap with unresolved earlier attempts. Deduplicate settlement by stable identity bound to attempt, reservation and unit; conflicting evidence enters reconciliation. Settlement idempotency is not external-effect idempotency.

Compute Control Plane owns admission decisions, job state and reservation references; the ResourceBudget Ledger owns balances and reservation mutations. Cross-owner admission uses durable reservation, pinned job/attempt identity, fenced dispatch and orphan recovery; no assumed distributed transaction. Capacity, deadlines and cumulative cost retain their distinct closure and composition rules. V0 limits this rule to fixed local operation units, with remote dispatch disabled.
