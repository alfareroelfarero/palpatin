# Operator Safety and Human Decision Interface

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Operator Safety and Human Decision Interface» в пределах реестра semantic owners. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical human-factors contract.

## Material information shown to operator
Where decision-relevant, expose:
- source/provenance and relevant event/observation/retrieval time;
- `WorldStateQuality` dimensions such as freshness/coverage/provenance/drift;
- logical support state (`positive`, `negative`, `BOTH`, `UNKNOWN`);
- posterior/credal uncertainty only where an explicit model exists;
- heuristic/model scores under their labeled type, never as generic confidence;
- observed vs inferred/hypothetical/predicted/model-generated distinction;
- AgentVersion/model/tool/procedure versions;
- intended canonical Action delta and external-effect model/status;
- policy/review requirement and supporting Evidence inspection.

## Effect preview
The UI may show an exact deterministic canonical diff when the Action contract can compute one. For external/environment-dependent effects, show the **intended effect**, known preconditions, irreversible/uncertain consequences and reconciliation semantics; do not promise an exact future-world effect that the system cannot know.

## Approval UX
Approval is a governed operation over a typed ActionRequest, not assent to persuasive prose. High-impact approval cannot be hidden in batch defaults or dark patterns.

## Human fallibility
Human review is a decision node, not an oracle. High-impact review profiles SHOULD measure disagreement, false approval/rejection where labels exist, review latency and override patterns. Rationale text cannot convert weak Evidence into strong Evidence without an attributable adjudication transition.

## Corrections and failure UX
Operators may flag bad Evidence, disputed Claims and mastering errors while preserving provenance. Degraded/no-model/stale-data/read-only/effect-uncertain modes are visually explicit.

## Accountability
Responsible actor/authority is captured independently from the model/agent generating a recommendation.
