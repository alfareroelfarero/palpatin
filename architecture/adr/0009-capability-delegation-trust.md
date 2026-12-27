# ADR 0009 — Capability Delegation Trust

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `D1` |
| Статус | ACCEPTED DECISION — реализация и evidence ещё не завершены |
| Что | Фиксирует принятое архитектурное решение «ADR 0009 — Capability Delegation Trust», его rationale и последствия; актуальные semantics определяют зарегистрированные N1/N2 owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает повторное открытие уже решённого вопроса без ADR/migration/verification discipline. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: ACCEPTED.

## Decision
Remote agents/services are capabilities outside the local trust boundary. `CapabilityCard` is an advertisement/claim; attestation, local policy and narrowed delegation determine whether use is admissible.

Authority scopes use the partial-order semantics from `../core/formal-system-model.md`. Every delegation satisfies

`A_child <= A_parent`

and additive hard-budget allocations satisfy

`sum(children) + reserved <= parent`.

Onward delegation is forbidden unless explicitly allowed and remains attenuating. Expiry/revocation removes future authority irrespective of previously requested work.

## Result boundary
Remote outputs enter as untrusted `RemoteArtifact`/Observation. They cannot directly mutate canonical state, redefine policy, expand authority or satisfy a local human-review requirement.

## Consequence
PALPATINE can use remote/specialist capabilities without treating network reachability or a self-described capability as trust.

## Verification
Generated delegation-chain tests, expiry/revocation tests, malicious-artifact tests, budget-conservation tests and attempts to exceed scope/onward-delegation policy.
