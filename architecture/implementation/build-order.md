# Архитектурно управляемый порядок реализации

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Архитектурно управляемый порядок реализации» в реализацию без выбора конкретного technology stack. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: коммерчески ориентированный implementation sequence.

Порядок минимизирует expensive rework: identity/state/time/evidence до intelligence, read-only product до external Actions, executable assurance до claims.

**Review candidate UO-097:** select one synthetic read-only/advisory vertical slice through Stages 0–4 with separate exit checks for each prerequisite: versioned contracts, resource registration and denied operation, authenticated source admission, Evidence/Observation/Claim with signed support and committed historical cut, deterministic policy-aware exact query, rebuildable projection and independent audit. This slice is not the full Stage 0–4 scope or Stage 5 product; no external Actions, LLM or commercial pilot until their own gates. See [V0 profile](v0-profile.md).

## Universal academic and contract pre-gate

До admission каждого component team фиксирует: semantic owner, state owner, input/output contracts, thin-waist impact, variables, formal object, assumptions, academic basis/evidence class, invariants, algorithm/estimator and complexity envelope, units/parameters, typed uncertainty/failure states, lifecycle, threat, tests, acceptance thresholds и expected evidence artifacts.

Все payload/state contracts соответствуют [Contract Standard](../../specs/contract-standard.md); implementation tasks связаны со [Contract Phase Map](contract-phase-map.md), [Canonical State Ownership](../core/canonical-state-ownership.md), [Academic Justification Matrix](../assurance/academic-justification-matrix.md) и [Verification Matrix](../assurance/verification-matrix.md).

Magic threshold запрещён: значение должно быть derived, normative, statistically estimated/calibrated либо явно HEURISTIC. Formal, statistical, causal, privacy, reliability, safety и human-factor claims получают соответствующий тип evidence. Запущенный code или demo сам по себе не закрывает gate.

## Stage 0 — Contract and verification foundation

Canonical type system, schema compiler, repository release governance, invariant/test IDs, trace/audit envelopes, migration discipline.

Exit: каждый новый module автоматически связывается с owner, contract, event, state machine, threat и Verification Case.

## Stage 1 — Control, IAM, audit and budget

Resource/version registry, principals/auth/grants/obligations/revocation, PolicyDecision, Secret/RuntimeIdentity boundary, independent audit writer, OperatingMode, atomic ResourceBudget ledger, owner transaction/outbox.

Exit: одна resource mutation и одна denied operation воспроизводимы, versioned, authorized, budgeted и audit-verifiable.

## Stage 2 — Data Catalog and hostile ingestion

Source Registry, DataAsset/Dataset/Binding/VirtualDataset, isolated parsers/connectors, blobs/artifacts, Evidence/Observation, provenance, dependency roots, stream/checkpoint semantics.

Exit: hostile multimodal input не получает authority; local/virtual dataset switch сохраняет logical identity.

## Stage 3 — Temporal-Epistemic and mathematical kernel

TemporalVersion, Claims/Hypotheses/Predictions, coverage/missingness, typed uncertainty, units/metrics, ESS/fusion, late corrections and coherent read fences.

Exit: historical as-known-at query воспроизводим; duplicates/coverage/unit errors не создают ложное знание.

## Stage 4 — Entity, Ontology Engine and Query

Entity mastering, schema/property assertions, mutations/transactions/CDC/snapshots/history, search/graph/state materializations and policy-aware Query.

Exit: heterogeneous data becomes coherent bitemporal world state without LLM; projection rebuild equivalent to canonical snapshot.

## Stage 5 — Developer and Application Platform

Generated clients/SDK/CLI/emulator/harness, ApplicationDefinition/Runtime, operator UI disclosure, export/portability, tenant isolation.

Exit: PALPATINE Insight can expose read-only evidence-grounded applications through stable versioned APIs.

## Stage 6 — Context, Model and Agent Runtime

ContentEnvelope/taint, ContextSnapshot, DLP/model gateway, deterministic fast path, Session/Plan/Task, Active Intelligence, provider fallback/degraded path.

Commercial milestone: controlled PALPATINE Insight pilot after IMPL gates and predeclared benchmark/cost protocol. No external consequential Actions.

## Stage 7 — Workflow and Automation

Durable Workflow, authenticated Trigger/Condition/Effect proposal, inbox/outbox, leases, migrations, loop/fan-out/cancellation controls.

Exit: restart/duplicates do not create repeated logical transitions; effects remain proposals.

## Stage 8 — Compute, Tools and governed Actions

Compute placement/jobs/artifacts, digest-pinned Tool sandboxes, ActionIntent/AuthorizationSnapshot/effect receipts/reconciliation/compensation.

Exit: crash at every Action boundary creates no untracked/duplicate effect. Only then PALPATINE Operations pilot is admissible.

## Stage 9 — Memory, outcomes and evaluation

Execution/Memory Write Gate, Procedure promotion, Outcome eligibility, causal assessment, calibration/trajectory evaluation, independent firewall and canary.

Exit: durable learning cannot self-certify, poison memory or expand authority.

## Stage 10 — Branches, packages and commercial operations

WorldBranch/merge, SolutionPackage/Installation/Overlay/Migration, Deployment/rollback/attestation, offerings/entitlements/metering/SLO/support.

Exit: repeatable install/upgrade/rollback/export and signed release; commercial release gate still requires pilot evidence.

## Stage 11 — Federation and high-assurance

Bilateral transfer/resync, disconnected identity/policy/update, independent security domains, recovery drills and HA gates.

Exit: qualified deployment-specific evidence. Architecture alone never grants certification.

## Stage 12 — Research-gated foresight

Scenario/counterfactual adapters and Foresight Governor only after calibration/causal infrastructure. Simulation never becomes Observation; no product dependency until measurable benefit and reliable abstention.

## Rule

Поздний stage не обходит unfinished earlier boundary. Демонстрация может упрощать physical scale, но не ownership, time, policy, Action, audit или verification semantics.

## Proposed scoped admission V0 — review gate 016

The first theory cycle is frozen for the experimental V0 slice defined in [V0 profile](v0-profile.md). The [obligation registry](../../research/unified-core-obligations-009.json) records 28 selected refinements relevant to V0 and 17 deferred disabled-capability refinements; all applicable original obligations still apply. Start at V0.0 (versioned schemas, owner map, failures, migrations and executable contract tests), then V0.1–V0.4 under their explicit acceptance criteria. No external actions, real customer data, LLM or network connector. Existing Stages 0–12 remain authoritative. Research PASS, scope proposal and actual implementation acceptance are separate. Do not waive applicable unresolved owner conflicts; no main merge or product readiness claim without review and evidence. Full corpus semantic normalization remains open.

