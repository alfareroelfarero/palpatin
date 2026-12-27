# Statistical Risk Control Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Statistical Risk Control Profile» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical optional specialization (`N2 + A1`) of `outcome-calibration.md` and `../data/formal-mathematical-foundations.md`**.

Purpose: add finite-sample/distribution-free risk-control and selective-abstention semantics without replacing Bayesian/credal uncertainty or proper-score calibration.

## Separation rule

`Posterior/Credal uncertainty != Conformal guarantee != Calibration score != Heuristic confidence`.

Each object records its assumptions and population.

## Guarantee object

A distribution-free guarantee is represented as

`RiskGuarantee = (population, loss, alpha, delta, calibration_snapshot, assumptions, method_version, validity_state)`.

`alpha` is the target risk/coverage level where defined; `delta` is a confidence/PAC failure probability only for methods whose theorem has that parameter. No field is populated merely for interface symmetry.

## Conformal/selective profile

A conformal or conformal-risk-control method MAY be used when its exchangeability/i.i.d./weighted-shift assumptions are stated and test/deployment population is identified.

A selective predictor may return:

`PREDICT | PREDICTION_SET | ABSTAIN`.

The selection rule is itself part of the guarantee. Evaluation must measure risk on the selected population, not silently on the easier full population or calibration set.

## Assumption failure

If exchangeability, overlap/support or calibration validity is not defensible, the guarantee becomes `INVALIDATED` or `OUT_OF_SCOPE`; it is not carried forward as historical reassurance.

Detected covariate/source/measurement shift triggers reweighting/recalibration only under a method with a corresponding justification.

## Relation to credal uncertainty

Conformal risk control may wrap a precise Bayesian predictor, a credal/imprecise predictor or a black-box model. It does not erase epistemic/model uncertainty represented elsewhere.

Where second-order/credal predictions exist, implementations MAY use methods that exploit them, but must retain the finite-sample guarantee assumptions separately from the credal-model assumptions.

## Sequential monitoring

For repeatedly inspected canaries/evolution gates, fixed-sample p-values/confidence intervals MUST NOT be repeatedly reused as if optional stopping were harmless.

The deployment may use confidence sequences, e-process/e-value methods, alpha-spending or another sequential-valid design. The selected procedure and stopping rule are versioned.

## High-impact trust rule

A high-impact model result can be trusted automatically only if all hard authority/policy/safety predicates pass **and** the applicable statistical trust profile passes. Statistical guarantees cannot expand authority.

## Verification

- theorem/assumption-to-implementation review;
- finite-sample coverage/risk simulation under in-scope distributions;
- deliberate exchangeability/shift violation tests;
- selected-population risk reporting;
- abstention utility/load analysis;
- calibration-set leakage checks;
- sequential optional-stopping tests where relevant.

## Evidence basis

Grounded in modern conformal prediction/risk-control and selective prediction literature, including decision-theoretic conformal prediction (ICML 2025), conformal prediction over epistemic/credal uncertainty (UAI 2026), and selective conformal risk control/e-value approaches (2025–2026).
