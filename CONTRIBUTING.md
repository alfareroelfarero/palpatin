# Внесение изменений в PALPATINE

> **Public research first:** PALPATINE is an investigation, not a planned product or a Palantir implementation. For an evidence correction, cite a public primary source with locator/date/scope, identify the O/C/U ID, distinguish observation from inference, and disclose competing explanations. Do not publish private materials or credentials. The inherited rules below apply only to changes in the independent reference design. [Methodology](methodology/README.md) · [Public atlas](docs/ATLAS.md).

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт governance-документа

| Поле | Норма |
|---|---|
| Роль | Repository governance; не semantic owner runtime-системы |
| Статус | CANONICAL contribution policy для architecture baseline |
| Что / зачем | Определяет допустимый change set и merge blockers, чтобы изменения не создавали competing semantics или ложные evidence claims. |
| Как | Любое material change проходит Document Authority Model, owner/spec/state/event/threat/verification/migration discipline. |
| Остаточный риск | Branch protection, review identity и CI checks должны быть реализованы и подтверждены отдельно. |

PALPATINE имеет implementation-ready архитектурный baseline и ещё не имеет реализации. Изменение должно сохранять канонические semantics, а не переносить неоднозначность в будущий код.

## Нормативные источники

Единственный порядок разрешения конфликтов задаёт [Document Authority Model](architecture/core/document-authority-model.md): N1/N2 owner действует в своём scope; O1 может только усилить ограничения; A1 проверяет claims; I1/D1/H1/E1/NAV не отменяют действующий owner. [Canonical State Ownership](architecture/core/canonical-state-ownership.md) фиксирует runtime owners/write boundaries, [specs](specs/README.md) — implementation contracts, [State Machines](architecture/execution/state-machines.md) и Event Catalog — transitions/order, [Verification Matrix](architecture/assurance/verification-matrix.md) — falsification gates.

Research и ADR не становятся новым каноном без явного owner/spec/migration/verification change set.

## Обязательный change set

Материальное изменение архитектуры обязано:

1. назвать затронутые invariants и capability A–Z;
2. определить единственного owner и write API для нового durable state;
3. изменить technology-neutral contract и compatibility/migration policy;
4. описать command, event, transaction/outbox и ordering semantics;
5. определить полный state machine, guards, timeout, retry, cancellation и recovery;
6. обновить trust/data/purpose/action surface и threat model;
7. добавить fault/adversarial Verification Case с owner и expected result;
8. сохранить bitemporal history, provenance и typed UNKNOWN;
9. классифицировать изменение как base architecture, optional profile или research-gated;
10. обновить индексы и проверить все relative links.

## Защищённые semantics

Без отдельного ADR и verification update нельзя изменять:

- Evidence ≠ Observation ≠ Claim ≠ Hypothesis ≠ Prediction ≠ Decision ≠ Action ≠ Outcome;
- single canonical owner и stable identity/version;
- valid-time/transaction-time и coherent WorldReadFence;
- server-side IAM, purpose и privacy enforcement;
- content taint и отсутствие authority у модели, source, tool output или memory;
- non-transitive delegation и immutable capability/tool digest;
- Action intent/effect/reconciliation, включая EFFECT_UNKNOWN;
- durable Workflow/Automation idempotency;
- failed-branch isolation и Memory Write Gate;
- atomic ResourceBudget ceilings;
- independent audit, emergency и recovery boundaries;
- evaluation firewall и Evolution Governor protected roots;
- separation branch/scenario от production effects;
- high-assurance trust-zone invariants.

## Promotion research → canonical

Требуются evidence status, границы знания, alternatives, failure modes, compatibility and ownership review, threat analysis, verification criteria и explicit promotion decision. Plausibility, model-generated text или единичный demo не являются достаточным основанием.

## Реализация

Код должен следовать [Build Order](architecture/implementation/build-order.md) и [Implementation Handoff](architecture/implementation/handoff.md). Physical co-location или scale-out допустимы только при сохранении logical owners, APIs, identities, event causality, policy, epistemics и tests.

Каждый pull request с реализацией должен содержать contract/test IDs, migration impact, threat impact, generated artifact provenance и evidence from relevant IMPL gates. PILOT/HA status нельзя присваивать на основании unit tests или документации.

## Гигиена репозитория

Не добавляйте пустые scaffolds, параллельные версии canonical документов, credentials, unauthorized data или claims без evidence. Superseded design удаляется после переноса уникального содержания; история сохраняется Git. Broken links, stale status и несогласованные terms являются merge blockers.

## Local research release checks

Before an approved public release, follow [repository engineering](docs/repo-engineering/README.md) and [release checklist](docs/repo-engineering/release_checklist.md). Run the local aggregate suite; preserve prior source/claim IDs, all existing paths, data history and previous digest lock. A successful local check is not GitHub CI, external truth, or platform deployment verification. No license is assigned by these checks.
