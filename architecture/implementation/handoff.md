# Implementation Handoff

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `I1` |
| Статус | IMPLEMENTATION GUIDANCE — implementation not yet complete |
| Что | Задаёт порядок и условия передачи темы «Implementation Handoff» в реализацию без выбора конкретного technology stack. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает преждевременную реализацию зависимых возможностей и скрытое изобретение фундаментальных semantics в коде. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **implementation-ready design contract between architecture and development**. Implementation evidence remains PENDING.

Document authority: implementation choices are subordinate to `../core/document-authority-model.md` and the registered semantic owners.

Contract authority: all implementation-facing payload/state contracts conform to `../../specs/contract-standard.md`; stage mapping is `contract-phase-map.md`; readiness gates are canonical in `../assurance/architecture-readiness.md` and `../assurance/verification-matrix.md`.

## Developers may choose

Internal names, transport/query libraries, OSS packages, UI/test frameworks, serialization formats, storage engines and optimizations that preserve canonical semantics, document authority, thin-waist contracts and academic obligations.

## Developers may not silently change

Canonical state ownership; semantic-owner assignment; stable ID/version model; thin-waist contracts; four logical graphs; Temporal-Epistemic/bitemporal semantics; `Evidence/Observation/Claim/Hypothesis/Prediction/Decision/Action/Outcome` separation; policy/purpose enforcement; model/tool/remote/Action trust boundaries; delegation attenuation; Action/Workflow idempotency/state semantics; ContextSnapshot reproducibility; ExecutionMemory branch isolation; hard ResourceBudget; event causality; outcome/trajectory auditability; Evolution protected roots; retention/recovery; high-assurance/federated trust-zone rules; frontier assurance semantics; or academic evidence classification.

## Required contract declaration

Every implementation task identifies its canonical contracts from `/specs/` and declares:

- `input_contracts` and versions;
- `output_contracts` and versions;
- `state_owner`;
- `semantic_owner`;
- lifecycle/state-machine owner;
- `thin_waist_inputs/outputs`;
- authority/policy enforcement point;
- provenance/trace requirements;
- idempotency/retry/effect semantics;
- applicable statistical/causal/privacy/runtime-assurance profiles;
- compatibility/migration behavior.

Local DTO/table/class definitions are implementation projections. They do not become new semantic owners.

## Required component verification sheet

Before a component is declared canonical, instantiate:

`semantic_owner -> state_owner -> contracts -> variables -> formal object -> assumptions -> theory/references -> invariants -> algorithm/estimator -> complexity -> parameters/units -> uncertainty -> failure states -> tests/model checks -> acceptance rules -> evidence artifacts`.

Every threshold is derived, normative, statistically calibrated or explicitly `HEURISTIC`; unclassified magic numbers are rejected.

## Required semantic-ownership declaration

Every new or materially changed component/document must declare:

- `state_owner` — who owns durable canonical state;
- `semantic_owner` — which document owns each material concept/formula/state-machine contract;
- `document_role` — `N1/N2/O1/A1/I1/D1/H1/E1/NAV` as applicable;
- `thin_waist_inputs` and `thin_waist_outputs`;
- whether any existing cross-plane contract changes version;
- which owner/spec/assurance documents require synchronized updates.

A new document or code module cannot become a second semantic owner merely because it is convenient locally.

## Required engineering artifacts

Owned/derived state; typed contracts; enforcement points; lifecycle state machines; events; migrations; failure/terminal states; telemetry; reproducibility envelope; tests mapped to `../assurance/verification-matrix.md`; academic evidence mapped to `../assurance/academic-justification-matrix.md`; and phase mapping from `contract-phase-map.md`.

## Stage task rule

Implementation planning follows `build-order.md` and `contract-phase-map.md` together. A stage is incomplete if its code exists but the corresponding contract/state/failure/verification obligations are missing.

## Conflict rule

If implementation discovers an apparent conflict:

1. identify the disputed concept;
2. resolve its semantic owner through `../core/document-authority-model.md`;
3. resolve the implementation contract through `/specs/README.md` and `contract-standard.md`;
4. treat lower-role/local restatements as subordinate;
5. if the owner/thin-waist semantic must change, stop silent drift and create the architecture/ADR/spec/verification update before relying on it.

Do not resolve conflicts by choosing whichever file/class/table is closest to the code.

## Optional profiles are not shortcuts

Hierarchical planning, remote delegation, robust decision, quantitative privacy, shared scheduling and foresight are profile-dependent. If implemented/applicable, their canonical mathematical/security/verification boundaries apply in full.

Frontier obligations such as typed partial causal identification, decision-fidelity compression and safety evidence may become mandatory for the selected risk/deployment profile even when a particular algorithm is optional.

High-assurance overlays may add stricter constraints; an implementation must not use an overlay to relax base architecture invariants.

## No-code architecture rule

The repository intentionally does not contain empty service scaffolding or placeholder APIs. The handoff is complete when architecture, contracts and verification targets are explicit enough that Stage 0 can begin without inventing foundational semantics.

## ADR threshold

An ADR is required for any deviation affecting truth/time semantics, state ownership, semantic ownership, thin-waist contracts, contract version meaning, consistency/isolation, academic assumptions, trust boundary, provider dependence, memory lifecycle, delegation, Action/Workflow semantics, evolution authority, retention, recovery or deployment profile.

## Completion rule

Implementation is accepted against architecture, contracts and evidence — not screenshots or demo success. Functional success without required provenance, authorization, trace, typed uncertainty, semantic-owner consistency, contract compatibility, failure behavior or declared verification evidence is incomplete.
