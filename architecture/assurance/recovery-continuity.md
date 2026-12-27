# Recovery and Continuity Architecture

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Recovery and Continuity Architecture» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical recovery semantics.

Cross-architecture mathematics: [`../core/formal-system-model.md`](../core/formal-system-model.md).

## Recovery definition
Recovery is restoration to an invariant-satisfying governed state, not merely process restart.

For failure state `x_f` and recovery operator `rho`:

`x_r = rho(x_f)` must satisfy `Invariants(x_r)=true` before normal operation resumes.

## Recovery priorities/dependency order
1. identity/policy and emergency controls;
2. canonical state/resource/ontology stores;
3. evidence/blob store and lineage;
4. pending workflow/action reconciliation;
5. rebuildable projections/indexes;
6. optional agent/model convenience state.

The restore order is a dependency partial order. A dependent plane cannot be declared recovered before required predecessors are valid.

## RPO/RTO
Each deployment declares RPO/RTO per canonical plane/trust zone.

- RPO bounds tolerated canonical history loss measured from the recovery reference point;
- RTO bounds restoration time to the declared service level.

Claims require restore-drill evidence; architecture text alone does not establish them.

## Backup classes
- transaction-consistent canonical backup;
- evidence/blob backup under retention policy;
- signed/versioned configuration/manifests;
- separately protected keys/secrets;
- exportable audit/lineage evidence.

## Reconciliation
After crash/recovery, outstanding external Actions are partitioned into known-not-executed, known-executed, and uncertain-effect states when evidence permits. Uncertain effects are reconciled; they are not blindly retried.

## Projection reconstruction
A rebuildable projection `P` must identify a reconstruction function `P = F(X_canonical, versioned_config)` and a validation predicate before cutover.

## Emergency recovery mode
While in `RECOVERY`, admissible transitions are limited to restore, verification, reconciliation, emergency-control and explicitly permitted audit operations. Recovery mode cannot expand ordinary authority.

## Drills
Required scenarios include model/provider outage, network outage where applicable, corrupt projection, primary-store loss, connector compromise, identity outage, bad deployment rollback and partial/uncertain external-action outcome.

## Manual mode
Critical operational paths require a documented operator procedure independent of generative reasoning.

## Verification
A restore test passes only when canonical invariants, lineage continuity, pending-effect reconciliation and declared RPO/RTO are demonstrated—not merely when services start.
