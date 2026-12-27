# Outcome Ledger, Calibration and Causal Attribution

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Outcome Ledger, Calibration and Causal Attribution» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical**.

The mathematical basis is [`../data/formal-mathematical-foundations.md`](../data/formal-mathematical-foundations.md).

## Outcome Ledger

Every material prediction, recommendation and committed Action may be linked to later observable outcomes through immutable context and version identifiers.

Core relation:

`ContextSnapshot -> Prediction/Decision -> Action(optional) -> Outcome -> Evaluation`.

This temporal relation is not itself a causal claim.

## Immutable prediction rule

Once an evaluation horizon begins, the stored probability/distribution for a Prediction is not retroactively rewritten. Corrections create a new prediction/version and preserve the original for calibration.

## Primary probabilistic scoring

For binary forecasts, primary proper scoring rules include:

`Brier = (1/N) * sum_i (p_i - y_i)^2`

and

`LogLoss = -(1/N) * sum_i [y_i log(p_i) + (1-y_i) log(1-p_i)]`.

Continuous predictive distributions may use CRPS or another justified proper scoring rule.

ECE/reliability bins may be reported as diagnostics but are not the primary optimization metric because they depend on binning and do not alone measure overall predictive quality.

Reports include sample size and uncertainty where statistically meaningful.

## Calibration dimensions

Evaluate, where sample size permits, by:

- model/model version;
- agent version;
- domain/task class;
- prediction horizon;
- source profile;
- tool/capability;
- procedure version;
- action risk class;
- relevant distribution/drift regime.

Sparse strata must be reported as underpowered/insufficient rather than assigned precise-looking calibration scores.

## Causal separation

An Outcome observed after an Action does not establish that the Action caused it.

Evaluation records distinguish:

- predictive correctness;
- realized outcome after the action;
- associational relationship;
- identified causal effect, only when a declared causal design and identification assumptions support it;
- policy-value estimate, only when the evaluation design supports that estimand.

If identification is unavailable, the record is marked `ASSOCIATIONAL_ONLY`; PALPATINE must not promote the association into causal procedural knowledge.

## Procedure/model comparison

Repeated search over many model, prompt, routing or Procedure candidates creates selection bias. Development/selection evidence must be separated from independent confirmation, or an explicitly valid sequential/multiple-testing design must be used.

An observed improvement is not automatically a statistically supported or operationally material improvement.

## Uses

Calibration and outcome evidence may influence:

- context/retrieval strategy;
- model routing;
- compute budget;
- whether foresight is allowed;
- whether a Procedure remains published;
- whether human review thresholds should rise;
- whether a source/model needs revalidation after drift.

## Prohibitions

Outcome learning may not silently:

- rewrite historical Evidence or Predictions;
- expand permissions or authority;
- infer causality from temporal succession alone;
- reuse the same evaluation evidence as unrestricted optimization and independent proof without a valid statistical design.

Changes to trusted procedures, policies, models and routing rules go through versioned evaluation/deployment gates.
