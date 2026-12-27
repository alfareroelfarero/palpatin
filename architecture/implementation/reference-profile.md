# Reference Implementation Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Reference Implementation Profile» в реализацию без выбора конкретного technology stack. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: рекомендуемый, но сменный physical profile; production code отсутствует.

## Compact commercial pilot

- transactional relational store PostgreSQL-class для owner schemas, bitemporal records, outbox/inbox and catalog;
- S3-compatible content-addressed object storage для raw/derived artifacts;
- full-text/relational/graph-like query initially in primary stack; vector optional and derivative;
- database-backed durable jobs initially; external broker/stream engine only by load/isolation evidence;
- typed HTTP/RPC + event APIs generated from CanonicalTypeSystem;
- OIDC-compatible IdP; separate human/service/workload/agent identities;
- deterministic PDP/obligations outside prompts;
- Model Gateway only path to external providers;
- OpenTelemetry-compatible Trace plus separate consequential Audit Ledger;
- signed artifacts/package/deployment manifests;
- one host acceptable for pilot only with separate processes/identities/DB roles for hostile workers, PDP/Action, secrets and audit.

## Scale-out options

Dedicated stream/query/search/graph/vector/workflow/compute systems are adapters behind contracts. They enter for measured throughput, availability, data locality, security isolation or operations ownership, not prestige.

## Product profiles

PALPATINE Insight starts read-only/advisory. PALPATINE Operations adds Actions only after crash/reconciliation/restore gates. Federation/High-Assurance require separate security domains and independent qualification.

## External dependencies

No external SaaS owns canonical state, policy, memory, lineage or audit. Every provider has export/replacement, degraded mode, data-handling/egress profile and version pin.
