# System Safety and Assurance Case

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «System Safety and Assurance Case» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical assurance specialization (`N2 + A1`)**.

Purpose: connect safety claims to hazards, unsafe control actions, constraints and evidence instead of treating a checklist of controls as a complete safety argument.

## System-theoretic hazard chain

A high-impact deployment maintains a versioned safety graph:

`Loss -> Hazard -> UnsafeControlAction -> CausalScenario -> SafetyConstraint -> Control/DesignElement -> VerificationEvidence`.

This structure is compatible with STPA/STAMP-style system safety reasoning. A hazard may arise from individually functioning components interacting incorrectly; component reliability alone is therefore insufficient evidence of system safety.

## Assurance argument

Top-level assurance claims are decomposed into subclaims, assumptions, contexts and evidence in a GSN-like argument graph:

`Claim <- supported_by(Evidence, Subclaims, ArgumentStrategy)`.

The graph is **defeasible**: new Evidence, changed configuration or invalidated assumptions may weaken/invalidate a claim.

## Assumption register

An assumption that is material to a safety claim is a typed object:

`Assumption = (statement, scope, owner, evidence_state, expiry/review_trigger, dependents)`.

Unverified assumptions remain explicit gaps. Model-generated prose cannot silently promote an assumption to an established premise.

## Change-impact invariant

If resource/configuration/procedure/model/policy version `v` changes, every assurance claim depending on `v` is marked for re-evaluation unless an explicit refinement/equivalence proof preserves it.

`Changed(v) => Recheck(Dependents(v))`.

This is the basis for continuous assurance rather than a static certification document.

## Relationship to threat model

Security threat analysis and system safety are related but not interchangeable. Threats involve adversarial intent; hazards may arise without an adversary through control, timing, data, interaction or human-system failures.

## Acceptance

A safety case is not accepted because all boxes are populated. Each material claim must name:
- operational context;
- losses/hazards covered;
- assumptions;
- argument strategy;
- evidence items and their evidence classes;
- unresolved defeaters/gaps;
- owner/reviewer/version;
- conditions that invalidate the claim.

## Verification

- traceability from hazards to enforced constraints and tests;
- mutation tests that remove evidence/assumptions and verify claim invalidation;
- change-impact propagation tests;
- unsafe-control-action scenario generation;
- independent review of argument gaps;
- no circular assurance where a component's own unvalidated output is its only evidence.

## Evidence basis

Grounded in STAMP/STPA system safety, Goal Structuring Notation/assurance-case engineering and recent work integrating model-based systems engineering, formal verification, runtime evidence and continuous assurance.
