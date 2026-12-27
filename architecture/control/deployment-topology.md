# Топология развёртывания PALPATINE

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Топология развёртывания PALPATINE» в реализацию без выбора конкретного technology stack. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **I1 — normative physical-topology guidance**; выбор конкретных продуктов и sizing остаётся за реализацией и измерениями.

Semantic owner: logical component boundaries принадлежат [Component Catalog](../core/component-catalog.md); workload/deployment semantics — [Execution Substrate](execution-substrate.md) и [Deployment Lifecycle](deployment-lifecycle.md). Этот файл определяет, как они физически размещаются, не создавая нового state owner.

## Что определяет документ

Документ задаёт допустимое физическое уплотнение компонентов, обязательные process/identity/security boundaries, профили развёртывания и критерии последующего scale-out. Он не выбирает cloud, orchestrator, database, broker, search engine или model provider.

## Как устроена topology

```mermaid
flowchart TB
    E[API and UI Edge] --> Q[Query and Application Runtime]
    Q --> C[Canonical control and data modules]
    C --> W[Isolated parser and tool workers]
    C --> A[Privileged PDP and Action runtime]
    C --> S[Secret Broker]
    C --> U[Independent audit and recovery]
```

Logical owners могут жить в одном deployable runtime и primary store только если owner-specific APIs, schemas/roles, transactions, outbox/inbox, policy decisions и audit semantics остаются различимы. Совместное размещение не разрешает direct cross-owner write.

### Обязательная физическая изоляция action-capable профиля

- hostile connector/parser workers не имеют write access к canonical state, secrets или Action dispatcher;
- tool/compute workers получают только short-lived scoped credentials и default-deny network policy;
- PDP/PEP и Action Coordinator используют отдельные workload identities;
- Secret Broker не отдаёт raw credentials model/agent/context processes;
- independent audit writer и Recovery/Emergency Control не зависят от Agent Runtime authority;
- Scenario/WorldBranch runtime не получает production-effect credentials.

## Профили

| Profile | Допустимое уплотнение | Обязательные отдельные boundaries | Release evidence |
|---|---|---|---|
| SINGLE_TENANT_COMPACT advisory | modular monolith, primary store, blob store, owner-local queue | parser workers, secret and audit identities | IMPL data/query/security tests |
| SINGLE_TENANT_COMPACT action-capable | control/data modules co-located по необходимости | parser/tool workers, PDP/Action, Secret Broker, audit/recovery identities | ACT, AUTH, AUD, REC executable gates |
| MANAGED_DEDICATED | dedicated environment клиента | tenant, keys, network and operator roles | deployment/canary/restore evidence |
| CUSTOMER_CONTROLLED | client-owned data, keys, policy and provider endpoints | operator/customer responsibility boundary | portability, key ownership and support evidence |
| FEDERATED | autonomous deployments | bilateral gateways and local authority roots | partition/replay/resync drills |
| DISCONNECTED_HIGH_ASSURANCE | offline signed bundles and local capability floor | independent zones, audit, recovery and transfer gateway | HA qualification for exact deployment |

## Почему topology начинается компактно

Ранняя микросервисная декомпозиция увеличила бы число сетевых отказов, distributed transactions и operational dependencies до появления измеренной нагрузки. Компактный профиль сохраняет полную логическую архитектуру, но уменьшает physical surface. Разделение выполняется только при измеренной потребности в independent scaling, fault/security isolation, storage specialization или organizational ownership.

## Критерий scale-out

Компонент выделяется в отдельный service/store, когда существует зафиксированное evidence хотя бы одного класса:

1. независимый load/latency/throughput profile;
2. обязательный trust/failure domain;
3. storage/query semantics, которые primary mechanism не может выполнить в SLO;
4. независимый release/operational owner;
5. blast-radius или recovery objective, недостижимые при co-location.

Scale-out не меняет stable IDs, canonical owner, semantic owner, event identity, external contract, authorization, epistemic class или historical readability. Migration выполняется через versioned dual-read/compare/cutover или другой заранее проверенный plan; silent database sharing запрещён.

**Review candidate UO-092:** compare declared semantic traces across physical profiles, including permitted and denied operations, versioned read fences, typed failures, audit and effect boundaries. A matching payload alone cannot qualify migration; use independently checked restore/cutover and compatibility evidence. No claim that all deployments have identical latency or availability.

## Failure и degraded behavior

Loss of model provider оставляет deterministic/query/manual paths согласно profile. Loss of projection переводит reads в rebuild/degraded canonical path, а не в stale unlabelled result. Loss of PDP, audit или Action reconciliation блокирует/сужает consequential Actions согласно OperatingMode. Recovery включает reconciliation pending `EFFECT_UNKNOWN` до повторного enable external effects.

## Contracts и verification

Обязательны `DeploymentManifest`, `WorkloadSpec`, `TrustZone`, runtime identity/attestation, secret lease, network policy, health/degraded state и Recovery/Emergency contracts. Проверки: CMP-01, DEP-01, DEP-02, SEC-02, AUTH-01, ACT-01..ACT-04, AUD-01/02, REC-01/02 и DR-01.
