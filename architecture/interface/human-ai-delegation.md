# Human–AI Delegation and Centaur Evaluation

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Human–AI Delegation and Centaur Evaluation» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical optional specialization (`N2 + A1`) of `operator-safety.md` and `../assurance/evaluation.md`**.

Purpose: evaluate whether a task should be handled by model, human, specialist or a joint human–AI process rather than assuming that “human review” is always the optimal fallback.

## Delegation as a decision

For case/context `x`, available decision makers/routes may include:

`R = {MODEL, HUMAN, JOINT, SPECIALIST, ABSTAIN}`.

A routing/defer policy chooses only among routes allowed by authority, staffing and domain rules.

The objective is team/task utility under hard safety/authority constraints, not model-alone accuracy.

## Evaluation matrix

Where experimentally feasible, compare:

- model alone;
- human alone;
- human with model assistance;
- specialist/expert escalation;
- learned/rule-based defer policy;
- abstention/no-action.

Measure task error/loss, high-severity errors, reviewer workload, latency, disagreement, override behavior and distributional fairness/coverage where relevant.

## Human fallibility and heterogeneity

Reviewers may differ in expertise, workload, fatigue and information access. A “human” is not represented as a perfect oracle. If routing depends on reviewer capability, the capability model and uncertainty are explicit and empirically validated.

## Uncertainty communication

Operator interfaces SHOULD evaluate whether the selected representation of uncertainty improves human/team decisions. A technically calibrated probability that humans systematically misread is not sufficient human-factors evidence.

## Adversarial defer robustness

A defer/router can itself be attacked or manipulated to overload a particular expert, avoid scrutiny or route adversarial cases to a weaker decision maker. Adversarial routing tests are therefore part of high-impact evaluation.

## Accountability

Delegation does not transfer accountable authority unless the policy explicitly grants it. A route decision and the eventual substantive decision are separate records.

## Verification

- centaur/human+AI benchmark scenarios;
- reviewer agreement/error/load studies;
- routing/defer calibration and regret analysis;
- adversarial routing attacks;
- distribution-shift tests;
- uncertainty-presentation experiments;
- no credit for model-human agreement when joint outcome quality decreases.

## Evidence basis

Grounded in learning-to-defer, human–AI teaming, calibrated uncertainty communication and recent “centaur evaluation” research that evaluates humans and AI as a joint decision system rather than testing the model in isolation.
