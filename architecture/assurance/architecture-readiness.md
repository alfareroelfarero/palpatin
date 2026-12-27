# Definition of Architecture Done

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Definition of Architecture Done» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: **design acceptance criteria; execution evidence and independent review pending**. Этот документ задаёт требования к приёмке, а не утверждает их выполнение.

## 1. Полнота платформы

- [ ] один semantic owner на material concept определён в Document Authority Model;
- [ ] Formal System Model и Formal Mathematical Foundations разделяют system и epistemic/statistical mathematics;
- [ ] Contract Standard обязателен для implementation-facing specs; все 67 предметных контрактов содержат прямой нормативный паспорт;
- [ ] multimodal/virtual data, compute и execution substrate формализованы;
- [ ] operational Ontology Engine формализован;
- [ ] Workflow и Automation разделены;
- [ ] WorldBranch и ScenarioState разделены;
- [ ] Developer/Application/Product/Package/Commercial planes определены;
- [ ] compact, federated, disconnected и high-assurance profiles определены.

## 2. State, truth, time и mathematics

- [ ] каждый durable contract имеет одного canonical owner;
- [ ] Evidence ≠ Observation ≠ Claim ≠ Hypothesis ≠ Prediction ≠ Decision ≠ Action ≠ Outcome;
- [ ] TemporalVersion, valid/system time, causal order и coherent WorldReadFence определены;
- [ ] UNKNOWN/missing/false/zero/redacted/censored различаются;
- [ ] evidence dependency, coverage, ESS и typed uncertainty определены;
- [ ] units/currency/timezone/precision/metric semantics определены;
- [ ] non-transitive/reversible entity mastering определён;
- [ ] calibration, selection/censoring, causal attribution и evaluation leakage закрыты contracts.

## 3. Intelligence, memory и compute

- [ ] external replaceable model не владеет state/permissions/memory;
- [ ] ContextSnapshot сохраняет epistemic class, provenance, trust channels и taint;
- [ ] deterministic/no-model path определён;
- [ ] Active Intelligence использует hard constraints и EVSI/explicit heuristic;
- [ ] atomic hierarchical ResourceBudget определён;
- [ ] Session/Execution/Procedure/Semantic/Decision/Configuration memory разделены;
- [ ] MemoryWriteDecision и Procedure Evaluation Firewall определены;
- [ ] delegation authority только сужается.

## 4. Actions, security и reliability

- [ ] LLM/model output не мутирует canonical state;
- [ ] Tool manifests digest-pinned, sandbox/network/secret boundaries определены;
- [ ] ActionIntent/AuthorizationSnapshot/EffectAttempt/EffectReceipt/EFFECT_UNKNOWN/reconciliation определены;
- [ ] TOCTOU/stale approval/revocation revalidation определены;
- [ ] IAM identities/grants/obligations/leases/break-glass определены;
- [ ] hostile source→evolution chain имеет enforcement boundary на каждом переходе;
- [ ] independent tamper-evident audit определён;
- [ ] backup/restore/anti-rollback/`EFFECT_UNKNOWN` reconciliation определены;
- [ ] federation replay/loop/revocation/resync и disconnected modes определены;
- [ ] high-assurance physical isolation не подменяется logical co-location.

## 5. Developer и commercial handoff

- [ ] one canonical type system and generated artifacts defined;
- [ ] Application, Package, Installation, Overlay, Migration и ReleaseChannel defined;
- [ ] first commercial read-only/advisory profile bounded;
- [ ] offerings/deployment profiles/entitlements/metering/SLO/support responsibility defined;
- [ ] pilot, commercial release и portability/export gates defined;
- [ ] implementation build order не требует изобретать foundational semantics.

## 6. Assurance и repository

- [ ] Academic Justification Matrix покрывает base и новые canonical planes;
- [ ] frontier profiles имеют отдельные contracts и Verification IDs;
- [ ] Verification Matrix имеет invariant IDs, owners, fault, expected result, evidence и gate;
- [ ] root architecture/README отражают design, а не несуществующую implementation;
- [ ] duplicate canonical docs и stale paths удалены;
- [ ] README/ARCHITECTURE/spec indexes и cross-links проверены.
- [ ] canonical owner names нормализованы между owner registry и spec headers;
- [ ] Action machine одинаково определяет AUTH_PENDING, REVIEW_PENDING, fresh revalidation, EFFECT_UNKNOWN и linked compensation Action;
- [ ] каждый architecture document содержит прямой role-aware паспорт: «что / как / зачем», authority/state links, recovery/verification и residual risk;
- [ ] authority precedence во всех governance/navigation документах совпадает с Document Authority Model;

- [ ] независимый multidisciplinary review проверяет architecture, data/epistemics, AI evaluation, security/privacy, runtime/operations, recovery, human factors, commercial and applicable high-assurance risks; evidence and reviewer independence are recorded;
- [ ] every enabled capability maps owner → contract → boundary → event/state → threat → verification case;
- [ ] unresolved implementation choices, assumptions and risks are explicit; no unverified requirement is marked PASS.

## Acceptance and release states

DESIGN SPECIFIED: architecture contracts and research evidence available; this is not exhaustive semantic verification.

V0 EXPERIMENTAL ADMISSION: pending owner/scope review and enabled-boundary compatibility. See [V0 profile](../implementation/v0-profile.md).

IMPLEMENTATION / BENCHMARKS / PILOT / PRODUCTION: PENDING until separate executable evidence and appropriate independent qualification exist. An implementation-ready claim requires resolved owner conflicts, stable contracts and a versioned verification plan. New or unresolved material design gaps block the affected capability.

No claim of complete functional implementation, security certification or general superiority follows from a document checklist.
