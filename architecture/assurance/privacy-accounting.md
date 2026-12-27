# Quantitative Privacy Accounting

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Quantitative Privacy Accounting» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **optional scientific profile (`N2 + A1`) specializing data lifecycle and security policy**.

Purpose: provide formal cumulative privacy guarantees where PALPATINE performs repeated protected statistical releases, privacy-sensitive analytics or learning from protected records.

This profile is not mandatory for deployments that never perform mechanisms to which differential privacy or another formal privacy definition applies.

## Separation rule

`PrivacyBudget != ResourceBudget != AccessPermission`.

Authorization controls who may request an operation. Differential privacy (when used) bounds information leakage under a declared neighboring-dataset relation. Compute/resource limits do neither.

## Privacy contract

A privacy mechanism/release records:

`PrivacyContract = (population, adjacency, mechanism, parameters, accountant, scope, release_id, assumptions, version)`.

For an `(epsilon,delta)`-DP profile, `epsilon/delta` have meaning only relative to the declared adjacency relation and mechanism. They are not generic risk scores.

## Composition

Repeated releases consume/compose privacy guarantees according to the selected accountant/theorem. The system maintains a privacy ledger over scopes/populations rather than treating each release independently.

A release is denied or requires a new approved privacy policy when the applicable cumulative guarantee would exceed the declared limit.

## Context and scope

A global epsilon is not assumed universally meaningful. Different releases may protect different populations, attributes, adjacency notions and attack surfaces; composition follows the actual privacy policy/profile.

## Auditing

Formal DP claims should be complemented by empirical privacy audits appropriate to the threat model (e.g. membership/attribute/reconstruction attacks), while empirical attacks do not replace the theorem-level guarantee.

## Model training/unlearning

If protected data is used to train/adapt models, privacy guarantees must cover the selected training/release mechanism. Deletion/unlearning claims remain distinct from DP and require their own verification; approximate unlearning is not treated as proof that a model never learned the record.

## Federation

Federated/distributed learning is not inherently private. If collaborative learning is introduced, gradients/updates are protected only by the explicitly selected cryptographic/DP/trust mechanism.

## Verification

- accountant reference/unit tests;
- neighboring-dataset mechanism tests where feasible;
- composition/release-ledger tests;
- privacy-policy scope tests;
- attack-based audit as empirical supplementary evidence;
- no conflation of deletion, access control, encryption and DP claims.

## Evidence basis

Grounded in differential privacy/composition/privacy accounting and recent 2025–2026 work on organizational multi-release privacy policies, DP model scaling and adversarial privacy auditing.
