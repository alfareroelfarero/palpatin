# Causal Identification and Policy Evaluation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Causal Identification and Policy Evaluation» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical specialization (`N2 + A1`) of causal semantics in `../data/formal-mathematical-foundations.md` and outcome semantics in `outcome-calibration.md`**.

Purpose: represent causal knowledge between pure association and point identification, and evaluate candidate policies from historical trajectories without fabricating counterfactual evidence.

## Causal status ladder

A causal estimand receives one of:

- `ASSOCIATIONAL_ONLY`;
- `PARTIALLY_IDENTIFIED`;
- `POINT_IDENTIFIED`.

`PARTIALLY_IDENTIFIED` means the assumptions and observed distribution imply a non-singleton identified set:

`Theta_ID(P,A) = { theta(M) : M is compatible with observed distribution P and assumptions A }`.

A bound is useful information and MUST NOT be replaced by a point estimate merely for ranking convenience.

## Sensitivity record

Every material causal result records:

`CausalRecord = (estimand, population, design, assumptions, identified_set, estimator, uncertainty, sensitivity_model, data_snapshot, version)`.

Sensitivity/breakdown analysis answers which assumption violations would change the decision-relevant conclusion. Unmeasured confounding is not encoded as zero by omission.

## Decision under causal bounds

When only a set of causal effects is identified, a decision may use an explicit robust criterion over the set, e.g. minimax loss/regret or policy-specific dominance rule. The criterion is versioned and must not be confused with point identification.

## Off-policy evaluation

For behavior policy `pi_b` and candidate/target policy `pi_t`, a `PolicyEvaluationRecord` contains:

- behavior and target policy/version;
- eligible population and trajectory snapshot;
- support/overlap or positivity diagnostics;
- estimator class;
- nuisance/reward model versions where applicable;
- estimate and uncertainty/bounds;
- causal status;
- sensitivity/extrapolation assumptions.

Importance-sampling, marginalized-IS, doubly-robust and model-based methods are selectable profiles, not universally interchangeable formulas.

## Support invariant

If the historical behavior policy assigns insufficient support to actions/states required by the target policy, PALPATINE MUST expose an `UNSUPPORTED_COUNTERFACTUAL_REGION` rather than silently extrapolate.

A model-based extrapolation is permitted only as an explicit assumption-bearing estimator and does not become observational Evidence.

## Evolution/procedure promotion

Historical OPE may support a promotion proposal, but promotion still requires applicable hard invariants, evaluation-separation rules and canary/online evidence. OPE is not a substitute for authority, safety review or post-deployment monitoring.

Expert-provided counterfactual annotations are treated as fallible modeled inputs, not ground-truth outcomes.

## Verification

- synthetic SCM/policy tests with known effects;
- overlap/positivity stress tests;
- estimator bias/variance and coverage studies;
- nuisance-model misspecification tests;
- sensitivity/breakdown-frontier tests;
- target-policy support violations;
- no conversion of counterfactual estimates into observed Outcome/Evidence.

## Evidence basis

Grounded in causal partial-identification/sensitivity literature and contemporary off-policy evaluation, including 2025–2026 work on optimal-transport causal bounds, information-theoretic causal bounds, doubly-robust OPE and counterfactual-annotation robustness.
