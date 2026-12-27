# Математические и информационные инварианты

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Математические и информационные инварианты» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая implementation-blocking спецификация. Она запрещает универсальную «формулу уверенности».
Document role: **A1**; normative mathematics remains owned by formal-mathematical-foundations.md.

## 1. Зависимость Evidence и double counting

Каждый Evidence/derived artifact входит в `EvidenceDependencyGraph` с ultimate information roots и edges: `DUPLICATE_OF`, `DERIVED_FROM`, `SYNDICATED_FROM`, `CITES`, `SHARES_COLLECTION`, `CORRELATED_WITH`, `CONTRADICTS`.

100 копий одного origin увеличивают raw count, но не independent support. Summary, OCR, translation, embedding или model extraction без нового внешнего observation не создают новый information root.

Статус зависимости: `INDEPENDENT | DEPENDENT | PARTIALLY_DEPENDENT | UNKNOWN`. UNKNOWN не оптимистично превращается в independent.

Запрещено:

- суммировать confidence;
- перемножать likelihoods без explicit conditional-independence graph;
- считать source IDs эквивалентом независимых источников;
- присваивать `CORROBORATED` только по raw count.

## 2. Effective sample size

`n_raw`, `n_unique_origins` и `n_effective` различны. Estimator выбирается по design и фиксируется версией.

- Для неотрицательных survey/importance weights при заявленных independent units допустим weighted ESS: `n_eff = (sum w_i)^2 / sum(w_i^2)`.
- При заданной корректной PSD correlation matrix `R` допустим correlated-weight ESS: `n_eff = (sum w_i)^2 / (w^T R w)`.
- Для stationary time series допустим predeclared autocorrelation estimator: `n_eff = n / (1 + 2 * sum rho_k)` с явным truncation rule.
- Для clustered design используется design effect/cluster model.

Если assumptions или correlation неизвестны, ESS остаётся interval/UNKNOWN. Нельзя переносить ESS одного estimand на другой.

## 3. Типы неопределённости

Не взаимозаменяемы:

- `MeasurementUncertainty`;
- `ClaimSupportAssessment`;
- `SourceQualityAssessment`;
- `EntityMatchAssessment`;
- `ForecastDistribution`;
- `CausalAttributionAssessment`;
- `HeuristicScore`.

Каждый numeric объект объявляет target/event, conditioning information, population/reference class, method/version, horizon, base rate, sample/dependency assumptions, calibration cohort и applicability scope. Межтиповая арифметика запрещена.

## 4. Calibration

Protocol фиксирует immutable forecast issue digest, target/label definition, ascertainment window, eligibility denominator, labeled/unlabeled/censored counts, dependence/weights/ESS, split, base rate, proper scoring rule и uncertainty intervals.

- binary probability: Brier и log score;
- multiclass: multiclass log/Brier;
- quantile/interval: pinball, coverage + width;
- continuous distribution: CRPS/WIS, если применимо;
- abstention: risk-coverage и utility, а не удаление отказов из denominator.

ECE может быть диагностикой, но не единственным gate. Неполное/селективное наблюдение outcome даёт `INVALID_INCOMPLETE_ASCERTAINMENT` либо explicit sensitivity analysis.

## 5. Coverage и missingness

Coverage описывает target universe/version, unit, geography/time/domain, collection mechanism, inclusion/exclusion, denominator/completeness uncertainty и known blind spots.

Missing reasons: `NOT_OBSERVED | OUTSIDE_SCOPE | REDACTED | COLLECTION_FAILED | NOT_APPLICABLE | CENSORED | UNKNOWN`.

Negative inference разрешён только при действующем `CoverageAssertion`/closed-world proof. Empty, zero, false и missing — разные значения.

## 6. Измерения, units, currency и rounding

Каждая quantity содержит original value/unit, dimension, scale/precision, rounding mode, timezone/calendar и valid-time. Currency conversion фиксирует source/rate/basis/fees/valid-time. Несовместимые dimensions не агрегируются.

MetricDefinition фиксирует grain, numerator, denominator, filters, dedup key, population, temporal aggregation и null semantics. Изменение определения создаёт новую version.

## 7. Entity resolution

Pairwise similarity не транзитивна. A≈B и B≈C не разрешают A=B=C без cluster-level checks. `must-link`/`cannot-link`, temporal impossibility, domain cost matrix, calibrated thresholds и review band обязательны.

Оценка включает pairwise precision/recall и cluster metrics по size strata; одна средняя accuracy недостаточна. Merge/split сохраняют resolution snapshot и downstream reconciliation.

## 8. Causal inference

`Action before Outcome != Action caused Outcome`.

CausalAssessment фиксирует estimand, treatment, outcome, population, assignment mechanism, pre-treatment covariates, DAG/assumptions, adjustment set, positivity/interference, estimator, diagnostics и sensitivity. Без identification status результат `ASSOCIATION_ONLY` или `NOT_IDENTIFIABLE`.

Simpson's paradox проверяется через predeclared stratification/aggregation; агрегированная sign reversal не разрешается скрывать.

## 9. Adaptive acquisition и decision value

Authority/policy — hard constraints, а не penalty. Если задана полноценная decision model, acquisition оценивается через expected value of sample information:

`EVSI(a) = E_y[max_d E(U(d,theta) | E,y,a)] - max_d E(U(d,theta) | E) - C(a)`.

Все utility/cost находятся в одной declared scale, risk constraints заданы отдельно. Если такой модели нет, используется versioned `HeuristicAcquisitionScore`; его нельзя называть information gain или probability.

AcquisitionDecision фиксирует candidate set, selection reason/propensity, failed attempts, stop rule и budget. Optional stopping и post-selection inference требуют sequentially valid method или явной маркировки limitation.

## 10. Evaluation leakage и feedback

Split строится по ultimate information/trajectory root и времени, а не случайно по paraphrases. Train/replay/held-out/adversarial manifests не пересекаются. Failed, cancelled, abstained и unlabeled cases остаются в denominator по protocol.

Adaptive router/procedure evaluation хранит logged selection propensity или использует randomized canary. Candidate не меняет собственный evaluator/gate.

## 11. Drift

Различаются data drift, concept drift, label shift, coverage drift, source-composition drift, calibration drift и procedure drift. Alarm фиксирует baseline, statistic, threshold, multiplicity policy и action. Repeated monitoring не использует naive p-values без sequential/multiple-testing control.

## 12. Проверяемые запреты

- no future information in historical query/eval;
- no confidence promotion from duplicate transformations;
- no arithmetic between incompatible uncertainty types;
- no causal claim without identification status;
- no ordinary inference after adaptive optional stopping;
- no metric aggregation across unit/currency/time grain mismatch;
- no evaluation on data derived from candidate training roots;
- no false/zero from missing/coverage gap.
