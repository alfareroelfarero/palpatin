# Компактный runtime profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «Компактный runtime profile»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: канонический минимальный физический профиль.

## Цель

Сохранить все логические owners/contracts при ограниченной инфраструктуре, но не выдавать co-location за security isolation.

## Профили

### Design / read-only advisory

До external/canonical Action authority допустим modular monolith и один transactional store с module schemas/roles. Hostile parsers и external tools всё равно исполняются изолированно.

**Review candidate UO-088:** read-only is an external product capability, not a prohibition on all durable writes. Governed internal resource/source registration, ingestion, evidence acceptance, audit and projection publication remain owner transitions. The first synthetic slice exposes only authorized advisory reads to callers, not operational mutations or external Actions. No LLM, external provider or network-capable parser is required.

### Action-capable compact

Минимум четыре runtime identities/process boundaries даже на одном host:

**Review candidate UO-090:** four is a lower bound, not a claim that four shared identities suffice. Apply Deployment Topology's narrower PDP/Action, secrets and audit/recovery identities as applicable; co-location on a host is not an independent failure/security domain. A process, database role and credential are distinct controls. Do not expose a disabled capability merely to satisfy a component count.

1. API/query/agent orchestration без direct canonical DB admin и secrets;
2. untrusted connector/parser/tool workers без canonical write, host FS и default network;
3. PDP + Action coordinator/dispatcher с узкими DB/network roles;
4. independent audit writer/sink, недоступный для update/delete application identity.

Secret Broker/KMS выдаёт short-lived SecretBindings. Primary store может быть одним engine, но owners используют separate schemas/roles и denied cross-owner writes.

### High-assurance

Untrusted workers, canonical state, PDP/Action, secrets/keys, audit и recovery разводятся по independent failure/security domains; cross-zone transfer только через gateway. External LLM не обязателен для safe continuity.

## Топология action-capable compact

~~~mermaid
flowchart TB
    UI[API / приложения] --> Q[Query + Agent Runtime]
    Q --> P[PDP / policy]
    Q --> W[Изолированные workers]
    W --> E[Evidence / artifacts]
    Q --> A[Action Coordinator]
    P --> A
    A --> X[Разрешённые endpoints]
    S[Secret Broker] --> W
    S --> A
    E --> D[(Canonical stores)]
    A --> D
    Q --> D
    D --> O[Independent Audit Writer]
    A --> O
    P --> O
~~~

## Eventing и jobs

Database outbox/durable queue достаточна при owner-atomic commit, event identity, aggregate sequence, fencing, inbox/dedup ledger, retry budget, poison quarantine и reconciliation. Dedicated streaming system не является v1 prerequisite.

## Scaling triggers

Разделение по измеряемой нагрузке, independent scaling, failure/security isolation, data locality, availability или compliance. Scale-out не меняет IDs, owners, temporal/epistemic semantics, Action protocol, policy и lineage.

## Явно отложено

Custom scheduler, service mesh, cross-region consensus, dedicated graph/vector clusters, active-active federation и universal simulator — до измеряемой необходимости.
