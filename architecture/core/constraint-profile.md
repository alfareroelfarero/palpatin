# PALPATINE Constraint Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «PALPATINE Constraint Profile» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: `PROJECT CONSTRAINT` — canonical for implementation planning.

## Hard constraints

1. **External LLM only.** PALPATINE does not own or train a foundation model in the initial architecture.
2. **Provider is replaceable and unreliable.** Rate limits, outages, latency, token limits, policy changes and cost are normal operating conditions.
3. **No private global data advantage.** World understanding is built only from public, licensed, user-provided or explicitly authorized sources.
4. **World coverage is incomplete.** Missing, stale and contradictory information must be represented explicitly.
5. **Small-team infrastructure.** The first system cannot assume large distributed clusters, custom databases, service meshes or dedicated operations teams.
6. **Architecture before code.** Contracts and state ownership must be stable before implementation begins.
7. **Semantic preservation.** Select the minimum replaceable mechanism satisfying the declared logical contract, assurance profile and measured requirements.

## Consequences

- logical planes stay separate while physical services may be co-located;
- one primary store is preferred until measured requirements force specialization;
- on-demand retrieval is as important as continuous ingestion;
- LLM calls are governed resources, not unconditional steps;
- deterministic/query paths must work without an LLM;
- every world-state answer carries provenance and temporal quality when relevant;
- all future scale-out choices must preserve existing IDs and contracts.

## Non-constraints

PALPATINE is not permanently single-node, single-user or single-provider. Those are initial physical profiles, not logical limits.
