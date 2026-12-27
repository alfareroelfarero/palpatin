# Incident Forensics

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Incident Forensics» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED forensic/audit contract**.

## Goal
A material incident must be reconstructable from independently required state/trace sources to the level declared by the deployment audit profile.

## Incident object
Records incident ID/classification, detection source/time, affected resource/tenant/zone, suspected components, related traces/events/actions, containment/recovery decisions, evidence/artifact references and lifecycle state.

## Forensic timeline
Build from causal/parent references plus timestamps:
`source/acquisition -> context/query -> model/tool/function -> decision/review -> Action intent -> external effect status -> canonical state -> Outcome -> detection/containment/recovery`.

Wall-clock order alone is not causal proof.

## Reconstructability
Use the predicate defined in `observability-lineage.md`. For the incident profile, mandatory identities/versions, policy decisions, input/artifact references, causal parents, Action/effect states and recovery transitions must be available or the incident is explicitly `FORENSICS_INCOMPLETE`.

## Evidence integrity
Forensic artifacts retain provenance/integrity identity and access controls. Hashes attest identity/integrity only; they do not replace unavailable content needed for a declared replay/reconstruction level.

## Independence
Where compromise of Agent Runtime is in the threat model, critical security/Action/policy events require a logging/assurance path the compromised component cannot trivially suppress alone.

## Closure
Incident closure records root-cause status (`IDENTIFIED`, `PARTIAL`, `UNKNOWN`), corrective Actions, validation evidence and residual risk/unknowns. Temporal succession is not mislabeled causal root cause without sufficient evidence.

## Verification
Tabletop/adversarial incidents, missing-log fault injection, causal reconstruction tests, access-control tests and restore/reconciliation drills.
