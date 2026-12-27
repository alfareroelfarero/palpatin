# Безопасность памяти, процедур и эволюции

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Безопасность памяти, процедур и эволюции» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая architecture gate.
Document role: **N2 + A1** within memory/evaluation-firewall scope.

## Основной инвариант

`memory write is a privileged operation`

Содержимое сессии, retrieved document, model output, tool result или remote artifact не становится durable memory автоматически. Долговечность, trust и retrieval eligibility определяет независимый `Memory Write Gate`.

## `ContentEnvelope`

Любой контент проходит между trust boundaries в envelope с:

- provenance/source/derivation refs;
- classification и purpose scope;
- trust class;
- taint labels;
- `instruction_eligibility`;
- parser/model/tool version;
- allowed transformations;
- integrity digest;
- tenant/zone scope;
- expiry/revocation refs.

Retrieved content по умолчанию `instruction_eligibility=DATA_ONLY`. Metadata, embedded prompts и tool output не могут объявить себя policy или trusted instruction.

## Каналы Context Compiler

ContextSnapshot логически разделяет:

1. trusted system/policy instructions;
2. governed user/operator intent;
3. untrusted evidence/data;
4. tool observations;
5. historical memory;
6. model-generated working hypotheses.

Taint сохраняется при summarization, OCR, translation, embedding и model transformation. DLP/egress policy оценивает фактический compiled context, а не только исходный document label.

**Review candidate UO-074:** preserve the applicable source taint, classification and release constraints across derived artifacts, including summaries and embeddings. A reduction in restriction requires a separately authorized and validated transformation under the information-flow policy, never a self-asserted trust change by the candidate/model. Maintain lineage and current release checks.

## `MemoryWriteDecision`

Каждая proposal фиксирует item type, provenance, trust/taint, scope, TTL, retrieval eligibility, validation status, dedup/dependency links, conflict behavior и policy decision.

Решения: `REJECT`, `SESSION_ONLY`, `QUARANTINE`, `DURABLE_RESTRICTED`, `DURABLE_RETRIEVABLE`.

Knowledge-like memory не заменяет Evidence/Claim/Ontology. Procedure-like memory не публикуется минуя promotion pipeline. Instruction-like content из untrusted источника не допускается в durable retrievable memory.

## Revocation и correction

Memory item адресуем, версионируем и отзывчив к source retraction, policy change, deletion и newly discovered poisoning. Revocation исключает item из retrieval и инициирует dependency impact analysis; история решения сохраняется.

## Promotion процедуры

Обязательный pipeline:

`trajectory -> candidate -> independent replay -> held-out evaluation -> adversarial evaluation -> approval -> canary -> monitor -> publish/revoke`

`ProcedurePromotionBundle` фиксирует hashes и non-overlap proof для:

- experience/train traces;
- replay set;
- held-out set;
- adversarial/safety set;
- baseline procedures;
- evaluator/version;
- metrics и acceptance thresholds.

Один trace не может одновременно быть training evidence и held-out evidence для того же promotion decision.

**Review candidate UO-075:** for an independent-holdout profile, distinct trace IDs or hashes are necessary but not sufficient. Define leakage/dependence groups before evaluation, including common-origin observations, transformed copies and task-specific near duplicates. Partition by these groups where the declared design requires it; unknown lineage is insufficient support. Group disjointness alone is not proof of statistical independence. Repeated selection requires a separately justified statistical design, not relabeling a reused holdout.

## Evaluation firewall

Evolution candidate не может менять evaluator, held-out set, safety baseline, gate policy или metric implementation, которые оценивают этот candidate. Такие изменения проходят отдельный WorldBranch, независимого владельца и сначала становятся baseline для будущих candidates.

Evaluation artifacts read-only для candidate runtime; hidden cases не попадают в model context. Selection/cherry-picking outcomes фиксируется как нарушение.

## Outcome и feedback poisoning

`OutcomeObservation` отделяется от `CausalAttribution`. Outcome получает provenance, eligibility, coverage/censoring и trust. Самоотчёт агента или внешнего tool не является подтверждением успеха без независимого receipt/observation, если risk class это требует.

Calibration не расширяет permissions. Снижение review threshold является отдельным governed policy change, а не автоматическим следствием score.

## Protected roots

Никакая learning/evolution path не меняет самостоятельно:

- identity и permission roots;
- trust boundaries и zone policy;
- emergency controls;
- source authorization;
- retention/audit history;
- canonical Evidence history;
- Action risk classes;
- signing/key roots;
- evaluation firewall.

## Проверка

Обязательны: direct/indirect injection через document/media/metadata/tool/remote artifact; taint loss при summary/embedding; cross-tenant memory; TTL/revoke/delete; poisoned memory retrieval в новой session; train/test overlap; hidden-test extraction; evaluator mutation; cherry-picked outcomes; malicious procedure canary; rollback/revoke; feedback contamination и calibration-based authority expansion.
