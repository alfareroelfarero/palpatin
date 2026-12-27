# Коммерческая готовность архитектуры

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Коммерческая готовность архитектуры» в реализацию без выбора конкретного technology stack. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: архитектурный handoff для создания продукта; не заявление о готовом продукте.
Document role: **N2 + I1** within offering/metering/SLO/commercial gates.

## Коммерческий тезис

PALPATINE продаёт не «доступ к ещё одной LLM», а управляемый слой организационного знания и решений: data provenance, Ontology, temporal/epistemic state, воспроизводимые запросы, agent reasoning, controlled Actions, audit и replaceable model providers.

Ценность сохраняется при смене модели и поставщика, потому что клиентский state, permissions, workflows, evidence и outcomes принадлежат deployment PALPATINE.

## Первый реализуемый продукт

Первый коммерческий профиль — read-only/advisory operational intelligence:

- authorized public/organizational sources;
- Data Catalog + Evidence/Observation/Claim lineage;
- bitemporal Ontology и coherent Query;
- applications/dashboards для поиска изменений, contradictions и coverage gaps;
- external replaceable LLM через Context Compiler;
- governed DecisionRecord;
- human review;
- audit/export;
- no external consequential Actions по умолчанию.

Это минимизирует risk, infrastructure и certification burden, но уже проверяет главный moat: может ли PALPATINE быстрее и доказуемее обнаруживать, где рабочая модель мира устарела.

## Линия продуктов

| Offering | Состав | Целевая зрелость |
|---|---|---|
| PALPATINE Insight | Data/Epistemic/Ontology/Query/Applications, read-only agent | первый pilot |
| PALPATINE Operations | Workflows, Automations, governed internal Actions | после action/recovery tests |
| PALPATINE Federation | multiple bounded deployments, transfer/reconciliation | после federation drills |
| PALPATINE High-Assurance | isolation, independent audit, disconnected/degraded profile | только после deployment qualification |
| PALPATINE Platform SDK | canonical schemas, generated clients, emulator/harness, packages | параллельно с stable API |

## Deployment profiles

- SINGLE_TENANT_COMPACT — один клиент/environment, минимальная инфраструктура, action-capable process isolation.
- MANAGED_DEDICATED — отдельный deployment с managed operations.
- CUSTOMER_CONTROLLED — клиент владеет stores/keys/policy и выбирает model endpoints.
- FEDERATED — несколько самостоятельных nodes без универсальной authority.
- DISCONNECTED_HIGH_ASSURANCE — offline bundles, local capability floor, strict transfer gateway.

Один product contract поддерживает profiles; physical topology и assurance evidence различаются.

## Commercial entitlement не равно authorization

FeatureEntitlement определяет купленную/включённую product surface и limits. Реальное действие допускается только пересечением entitlement с IAM/policy/purpose/data/action authority. Billing state никогда не выдаёт доступ к данным и не отменяет security deny.

## Unit economics и capacity

FinOps измеряет units без фиктивных цен:

- source refresh/GB/items;
- stored Evidence/version-month;
- indexed/materialized object;
- structured query;
- ContextSnapshot tokens;
- model invocation/provider;
- Tool/Compute job;
- agent session/decision;
- AutomationRun/Workflow transition;
- Action intent/effect/reconciliation;
- audit/storage/egress.

MeteringRecord связан с tenant, offering, resource version, trace и price snapshot, но отделён от canonical epistemic/authorization state. ResourceBudget и quotas применяются до dispatch; late provider invoice reconciles.

## SLO и support boundary

Каждый offering публикует SLO profile: Query availability/latency/freshness, ingestion lag, projection recovery, agent degraded behavior, Action reconciliation time, audit durability и RPO/RTO. SLO не обещает freshness мира выше source coverage.

Support boundary определяет responsibility клиента и оператора: data authorization/quality owners, identity provider, keys, model/provider terms, connector credentials, incident/recovery и domain approval.

## Multi-tenancy

Tenant/zone/purpose входят в identity, policy, storage partition, cache/vector key, budget, trace/audit и export. Shared physical store допустим только с enforced tenant isolation and tests. High-assurance profile предпочитает dedicated security domain.

## Portability

Клиент может экспортировать schemas, resource versions, Evidence/provenance manifests, Ontology state, workflows/actions, audit and package manifests в documented neutral formats. Provider-side hidden memory не требуется. Migration test является release gate.

## Procurement / trust packet

Commercial release готовит: architecture map; data-flow/egress; threat model; SBOM/provenance; privacy/data lifecycle; IAM matrix; Action safety; backup/recovery; incident response; SLO/RPO/RTO; subprocessor/provider inventory; evaluation/benchmark protocol; limitations/UNKNOWN register.

Документы не утверждают certification без независимого evidence.

## Pilot acceptance

Pilot имеет predeclared use case, source authorization, baseline, success/failure metrics, time horizon, operator workflow и rollback/export plan. Минимальные доказательства:

- source-to-answer lineage;
- coherent historical replay;
- measured retrieval/decision quality against baseline;
- cost/latency envelope;
- provider outage degraded mode;
- injection/data-poisoning tests;
- restore drill;
- no unauthorized/cross-tenant leakage;
- honest abstention/UNKNOWN.

## Commercial release gates

1. Architecture contract coverage complete.
2. Implemented controls and executable Verification Matrix.
3. Stable versioned API/type system and migration policy.
4. Installation/upgrade/rollback and export tested.
5. Tenant/security/privacy review.
6. Measured benchmarks and cost envelope.
7. Pilot evidence and support runbooks.
8. Signed release/SBOM/provenance.

До gates 2–8 статус остаётся IMPLEMENTATION NOT YET COMPLETE / COMMERCIAL PRODUCT NOT YET VALIDATED.
