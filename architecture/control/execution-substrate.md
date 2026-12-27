# Контракт execution и deployment substrate

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Контракт execution и deployment substrate» в реализацию без выбора конкретного technology stack. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая логическая спецификация без выбора конкретной инфраструктуры.
Document role: **N2 + I1** within workload/deployment substrate scope.

## Граница

Substrate исполняет утверждённые workloads, но не владеет Ontology, policy, Evidence, Agent memory или Action authority. Он сообщает состояние; canonical control plane решает, что считать принятым.

## Контракты

- `WorkloadSpec` — immutable описание процесса/job/service и artifact digest.
- `PlacementPolicy` — допустимые зоны, runtime classes, locality и failure domains.
- `NetworkPolicy` — явные ingress/egress peers, protocols, DNS/SSRF controls.
- `SecretBinding` — краткоживущая выдача секрета конкретной runtime identity.
- `RuntimeIdentity` — machine/workload identity, отдельная от human и agent identity.
- `ScalingPolicy` — пределы и сигналы масштабирования; не источник authority.
- `HealthContract` — liveness/readiness/dependency/semantic health.
- `UpgradeStrategy` — staged/canary/blue-green правила.
- `RollbackStrategy` — known-good artifact/config/policy compatibility и restore prerequisites.
- `RuntimeAttestation` — доказательство image/artifact/runtime/policy identity там, где профиль это требует.

## Принципы

1. Immutable artifact digest, config version, policy version и schema compatibility фиксируются в deployment manifest.
2. Runtime получает минимальную identity и secrets только после admission.
3. Network deny-by-default; model, tool, connector и update egress разделены.
4. Health не равен только `process alive`: проверяются ability to authorize, commit, reconcile и serve policy-correct state.
5. Rollback является новым аудируемым deployment decision и не откатывает audit/evidence history.
6. No-model, read-only, no-external-actions, connector-isolated и recovery режимы управляются ниже Agent Runtime.
7. Disconnected profile использует подписанные offline bundles, local time/identity policy и controlled reconciliation после восстановления связи.

## Развёртывание

Компактный профиль может быть одним хостом и одним deployable process с логическими модулями. Scale-out допускается по измеряемым причинам: изоляция, нагрузка, availability, data locality или compliance. Разделение сервиса не меняет IDs, owner, event causality и authorization semantics.

## Upgrade и rollback

Promotion:

`DRAFT -> VALIDATED -> STAGED -> CANARY -> ACTIVE -> DEPRECATED -> RETIRED`

Перед cutover проверяются schema compatibility, migration reversibility, artifact signature/provenance, policy compatibility, restore point и active Action/Workflow safety. Если irreversible migration необходима, rollback strategy обязана быть forward-recovery, а не фиктивным обещанием отката.

## Проверка

Обязательны: wrong artifact digest; unsigned rollback; stale secret; identity spoofing; policy rollback; network escape; zone placement violation; unhealthy-but-alive runtime; partial upgrade; schema incompatibility; restore from known-good bundle; disconnected operation; clock uncertainty; reconciliation after partition.
