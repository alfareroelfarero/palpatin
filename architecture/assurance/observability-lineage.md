# Observability, Lineage and Decision History

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Observability, Lineage and Decision History» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **ACADEMICALLY_SPECIFIED assurance contract**.

## Principle
Observability is part of correctness/auditability, not optional DevOps telemetry.

## Formal trace object
Execution records form a causal partial-order graph `G_X=(V,E_hb,E_parent,E_ref)` rather than only a timestamped log. `E_hb` captures happens-before/causation relationships; wall-clock order alone is not causal order.

## Required trace envelope
For consequential execution capture stable trace/span/event IDs, parent/causation IDs, actor/session/agent version, resource/policy/config versions, model/provider metadata, immutable ContextSnapshot/artifact references plus integrity hashes, tool/Action/workflow calls, review decisions, timing/resource usage, errors/retries/cancellation and terminal/outcome state.

A hash alone is an integrity identifier, not sufficient replay material if the referenced input is unavailable. Replayability level must state whether original content/artifact is retained, reconstructable, redacted or unavailable by policy.

## Data lineage
Lineage relates source Evidence -> transformation/normalization -> Observation/Claim -> semantic projection -> retrieval/context -> model/Function output -> Decision/Action -> changed state/Outcome. Derived canonical claims preserve paths to immutable/versioned inputs and transformation/inference versions.

## Forensic reconstructability predicate
For a decision/action `d`, define `Reconstructable(d)` to require all mandatory identities/versions, policy decision, relevant input references, causal parents and terminal/effect status needed by its declared audit profile. Missing mandatory fields produce an explicit incomplete-forensics state rather than a successful reconstruction claim.

## Questions the graph must support
What was known at decision time? Which versions processed it? Which capabilities were invoked? Who/what authorized/reviewed it? What canonical state changed? Was an external effect observed/uncertain? What Outcome later followed without assuming causality?

## Replay/evaluation
Offline replay may compare another model/policy against an immutable input envelope. It is a counterfactual evaluation artifact and does not rewrite the original execution history.

## Verification
Property-test causal parentage, provenance reachability and required-field completeness; fault-inject missing spans/log writers; verify that compromised Agent Runtime cannot suppress independently required security events.
