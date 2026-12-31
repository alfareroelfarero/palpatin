# Capability Delegation and Remote Tasks

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Capability Delegation and Remote Tasks» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical trust boundary.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Objects
- `CapabilityCard`;
- `CapabilityAttestation`;
- `Delegation`;
- `RemoteTask`;
- `RemoteArtifact`.

## Trust model
Remote systems are outside the local trust boundary. CapabilityCard is a claim; attestation and local policy determine admissibility. Remote metadata and artifacts are untrusted inputs until local validation.

## Formal delegation scope
A delegation carries authority scope

`A_d = (resources, operations, purposes, zones, expiry, budget, side_effect_ceiling, onward_rule)`.

Delegation is valid only if

`A_d <= A_delegator`.

For every onward delegation `A_{i+1}`:

`A_{i+1} <= A_i`.

Thus a delegation chain is monotonically attenuating. No remote agent can manufacture authority absent from its parent grant.

## Budget conservation
For additive hard-budget dimensions, parent allocation satisfies

`sum_i b_child_i + b_reserved <= b_parent`.

Deadlines, concurrency and other non-additive limits use their explicit composition rule.

## Lifecycle
`discover -> identity/protocol verification -> attestation/policy -> narrowed grant -> task -> working/input_required/auth_required -> artifact/result -> local validation -> complete/fail/cancel -> revoke/expire`.

## Result rule
A RemoteArtifact enters as Observation/artifact. It cannot directly perform canonical mutation, expand local authority, satisfy a human-review requirement or redefine local policy.

## Revocation/expiry
At any execution step `t`, effective remote authority is

`A_eff(t) = A_d meet A_current_policy meet A_current_resource_scope`.

**Review candidate UO-047:** interpret effective authority as the conjunction of applicable restrictions on a concrete operation, including the complete delegation chain, current local policy, purpose, resource/zone and operating mode. Meet notation applies only where representable (UO-001); unknown authority inputs do not grant rights.

Expired/revoked scope produces the empty authority for future operations even if an earlier task description requested more.

## Verification
Required generated/property tests:
- arbitrary delegation chains preserve `A_child <= A_parent`;
- budget splitting cannot exceed parent hard budget;
- revoked/expired scope denies subsequent capability use;
- onward delegation is rejected unless explicitly allowed;
- malicious remote result cannot mutate state or alter local policy;
- remote failure/cancel leaves a bounded reconstructable local task state.
