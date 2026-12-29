# CARTON-DEMO — one fictional story / Один условный сценарий

[Seven reading levels](reader_journeys.md) · [Fixture](scenario_fixtures.json) · [18-step machine-readable trace](scenario_trace.json) · [Earlier examples](https://github.com/alfareroelfarero/palpatin/blob/17b2b22f21099f2b7150dbc08284edc71f0a4942/docs/reader-paths/archive/README.md)

**ILLUSTRATIVE SYNTHETIC ONLY.** All quantities, parties, events, review and receipts below are fictional. No actual facility, connected system, order, model invocation or external effect. This is a pedagogical sequence, not a normative automaton or private Palantir call graph.

## Problem / Задача

At hour 0 a fictional packaging workshop has 720 cardboard sheets and modeled consumption of 10 sheets/hour. An existing order for 960 sheets was promised at hour 48 but the synthetic notice changes ETA to 96. Under these assumptions the stock runs out at hour 72. At that boundary the next hour's demand cannot be served. A hypothetical alternative splits *the same* order into 480 at hour 48 and 480 at hour 96. Feasibility, cost and real arrival are unknown; this is not a request to order or contact anyone.

В вымышленном упаковочном цехе на час 0 есть 720 листов картона, расчётная потребность — 10 листов в час. Заказ на 960 листов обещали к часу 48, но условное уведомление переносит срок на час 96. При таких допущениях запас иссякнет ровно к часу 72; следующий час потребности уже не покрывается. Альтернатива — условно разделить **тот же заказ** на 480 листов к часу 48 и 480 к часу 96. Возможность, цена и реальная доставка неизвестны. Никаких внешних действий.

## Comparison / Сравнение

| Hour / Час | Wait stock after receipts | Split stock after receipts | Wait unmet cumulative | Split unmet cumulative |
|---:|---:|---:|---:|---:|
| 0 | 720 | 720 | 0 | 0 |
| 24 | 480 | 480 | 0 | 0 |
| 48 | 240 | 720 | 0 | 0 |
| 72 | 0 | 480 | 0 | 0 |
| 96 | 960 | 720 | 240 | 0 |

Receipts occur after the preceding hour's consumption. Wait at h96 has 960 newly received sheets and 240 historically unmet; the late receipt does not retroactively meet earlier demand. Split has 240 just before h96, 720 afterward and zero modeled unmet. These are deterministic arithmetic results under invented assumptions, not proof of actual efficacy, supplier feasibility or economic optimality.

Получение происходит после расхода за предыдущий час. Остаток не бывает отрицательным; накопленный непокрытый спрос учитывается отдельно. При ожидании в час 96 поступают 960 листов, но 240 листов прежней потребности остаются непокрытыми. При делении перед часом 96 есть 240, после — 720; непокрытого спроса нет. Это расчёт, не наблюдение реальной работы.

## Full chain / Полная цепочка

Each transition uses public records as **context only**; claims are not promoted. Design links describe our own reference system. A fictional input or simulated receipt never becomes a canonical public observation. The documentary snapshot is 27 December 2026; it does not backdate the 23 August 2026 hypotheses.

### T01 — Намерение / INTENT

Request a stock-risk explanation for the next 72 hours. Synthetic user asks 'When will the sheets run out, and which options avoid it?' No permission to order anything.

Пояснить риск на 72 часа, не заказывать материал.

- Public context: [O-070](../EVIDENCE_MAP.md#o-070) / S-084, [O-091](../EVIDENCE_MAP.md#o-091) / S-106. Claim context: [C-001](../EVIDENCE_MAP.md#c-001) (HYPOTHESIS).
- Own design: [session](../../specs/execution/session.md), [workflow](../../specs/execution/workflow.md).
- Unknown: Real intent and horizon are not observed. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: If horizon or unit ambiguous, clarify; no action.

### T02 — Область доступа / ACCESS_SCOPE

Check purpose and relevant read access. Fictional reader role scoped to the five fixture records; no network or data export.

Читатель видит только условные записи; реальных полномочий нет.

- Public context: [O-051](../EVIDENCE_MAP.md#o-051) / S-065, [O-106](../EVIDENCE_MAP.md#o-106) / S-122, [O-107](../EVIDENCE_MAP.md#o-107) / S-123. Claim context: [C-017](../EVIDENCE_MAP.md#c-017) (HYPOTHESIS).
- Own design: [data-use](../../specs/control/data-use.md), [policy-decision](../../specs/control/policy-decision.md).
- Unknown: Actual identity, authorization and enforcement not assessed. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: No permission means stop; no implicit grant from a prompt.

### T03 — Чтение входов / INGEST_FIXTURES

Read current and superseded source records. F-001 stock, F-002 old delivery promise, F-003 delay notice, F-004 demand, F-005 split assumption. All synthetic inputs, not evidence about real inventory.

Прочитать F-001–F-005; все данные вымышлены.

- Public context: [O-067](../EVIDENCE_MAP.md#o-067) / S-081, [O-069](../EVIDENCE_MAP.md#o-069) / S-083, [O-070](../EVIDENCE_MAP.md#o-070) / S-084. Claim context: [C-001](../EVIDENCE_MAP.md#c-001) (HYPOTHESIS).
- Own design: [evidence](../../specs/domain/evidence.md), [evidence-ingestion-versioning](../../architecture/data/evidence-ingestion-versioning.md).
- Unknown: Real stock and delivery notice unavailable. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: Missing notice or unsupported unit means mark input UNKNOWN.

### T04 — Версия наблюдения / VERSION_OBSERVATION

Keep both delivery revisions with provenance. F-003 supersedes F-002 in the example; old promise is retained. The assumed ETA is not a delivered quantity.

F-003 заменяет обещание F-002; старую запись сохраняем.

- Public context: [O-069](../EVIDENCE_MAP.md#o-069) / S-083, [O-072](../EVIDENCE_MAP.md#o-072) / S-086. Claim context: [C-001](../EVIDENCE_MAP.md#c-001) (HYPOTHESIS).
- Own design: [observation](../../specs/domain/observation.md), [temporal-version](../../specs/domain/temporal-version.md), [temporal-consistency](../../architecture/data/temporal-consistency.md).
- Unknown: Actual timing and cross-store atomicity unknown. Canonical questions: U-04.
- Stop/limit: No valid-time or source version means do not overwrite as known.

### T05 — Проверка данных / VALIDATE

Convert units and check availability and quantities. 720 and 960 nonnegative integer sheets; demand 10/h; split quantities sum to 960. The F-004 rate is an assumption, not measured.

Единицы — листы; 720 и 960, расход 10/ч; сумма частей 960.

- Public context: [O-070](../EVIDENCE_MAP.md#o-070) / S-084, [O-080](../EVIDENCE_MAP.md#o-080) / S-094. Claim context: [C-010](../EVIDENCE_MAP.md#c-010) (HYPOTHESIS).
- Own design: [world-state-quality](../../specs/domain/world-state-quality.md), [world-state-quality](../../architecture/data/world-state-quality.md).
- Unknown: Demand and unit assumptions not measured. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: Failed checks block calculation rather than coerce missing values to zero.

### T06 — Связь объектов / LINK_OBJECTS

Relate synthetic stock item, purchase promise and planned demand. One typed stock item, one 960-sheet order and a demand assumption; no private ontology model inferred.

Связать остаток, заказ и допущение о потребности.

- Public context: [O-001](../EVIDENCE_MAP.md#o-001) / S-061, [O-009](../EVIDENCE_MAP.md#o-009) / S-014, [O-085](../EVIDENCE_MAP.md#o-085) / S-099. Claim context: [C-004](../EVIDENCE_MAP.md#c-004) (HYPOTHESIS), [C-005](../EVIDENCE_MAP.md#c-005) (HYPOTHESIS).
- Own design: [entity](../../specs/domain/entity.md), [relationship](../../specs/domain/relationship.md), [entity-resolution](../../architecture/data/entity-resolution.md).
- Unknown: Actual entity matching unknown. Canonical questions: U-11.
- Stop/limit: Ambiguous item identity requires reconciliation.

### T07 — Представление / PROJECTION

Derive a queryable view without making it the source of truth. Fictional view shows current count and current ETA, plus historical promise retained.

Показать актуальный срок и историю; представление не источник истины.

- Public context: [O-002](../EVIDENCE_MAP.md#o-002) / S-103, [O-085](../EVIDENCE_MAP.md#o-085) / S-099, [O-087](../EVIDENCE_MAP.md#o-087) / S-101. Claim context: [C-006](../EVIDENCE_MAP.md#c-006) (HYPOTHESIS), [C-009](../EVIDENCE_MAP.md#c-009) (HYPOTHESIS).
- Own design: [projection-state](../../specs/execution/projection-state.md), [materialization-query-plane](../../architecture/data/materialization-query-plane.md).
- Unknown: Private indexing/cutover mechanism unknown. Canonical questions: U-02.
- Stop/limit: If view stale or not ready, show unavailable or read verified fixture; no hidden cutover claim.

### T08 — Запрос / QUERY

Read the scoped snapshot for the question. All five fixture records at known hour 0; a complete fixture list, not proof of actual complete retrieval.

Получить условный снимок на час 0; полнота только внутри заданного набора.

- Public context: [O-085](../EVIDENCE_MAP.md#o-085) / S-099, [O-091](../EVIDENCE_MAP.md#o-091) / S-106. Claim context: [C-007](../EVIDENCE_MAP.md#c-007) (HYPOTHESIS), [C-010](../EVIDENCE_MAP.md#c-010) (HYPOTHESIS).
- Own design: [query](../../specs/execution/query.md), [temporal-consistency](../../architecture/data/temporal-consistency.md).
- Unknown: Actual retrieval completeness and optimizer unknown. Canonical questions: U-03.
- Stop/limit: Partial result requires remaining pages or explicit incompleteness.

### T09 — Контекст / CONTEXT

Assemble the bounded reasoning input. Snapshot references quantities, unit, horizon, ETA revision and assumptions. No actual model call in this test.

Собрать значения, версии, горизонт, допущения; модель не вызывается.

- Public context: [O-003](../EVIDENCE_MAP.md#o-003) / S-054, [O-061](../EVIDENCE_MAP.md#o-061) / S-075, [O-112](../EVIDENCE_MAP.md#o-112) / S-129. Claim context: [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS), [C-016](../EVIDENCE_MAP.md#c-016) (UNKNOWN).
- Own design: [context-snapshot](../../specs/execution/context-snapshot.md), [context-retrieval](../../architecture/intelligence/context-retrieval.md).
- Unknown: Private context assembly and durable memory unknown. Canonical questions: U-05, U-07.
- Stop/limit: Missing required input yields abstention; no generic vendor memory/router claim.

### T10 — Прогноз / FORECAST

Compute baseline depletion deterministically. 720 / 10 = 72 hours. Zero sheets at hour 72 without receipts; next-hour demand cannot be served. This is a toy forecast under assumptions.

720 / 10 = 72; при ожидании на час 72 остаток нулевой.

- Public context: [O-044](../EVIDENCE_MAP.md#o-044) / S-057, [O-096](../EVIDENCE_MAP.md#o-096) / S-111. Claim context: [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS).
- Own design: [prediction](../../specs/domain/prediction.md), [foresight-governor](../../architecture/intelligence/foresight-governor.md).
- Unknown: Future demand, arrival and forecast error unmeasured. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: A changed demand rate or ETA changes the result; no calibrated probability.

### T11 — Варианты / OPTIONS

Enumerate permitted hypothetical alternatives. WAIT (960 at hour 96) vs SIMULATED_SPLIT (480 at hour 48 and 480 at 96). No new order or additional quantity.

Ожидание 960 на час 96 или две части того же заказа по 480.

- Public context: [O-096](../EVIDENCE_MAP.md#o-096) / S-111. Claim context: [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS), [C-023](../EVIDENCE_MAP.md#c-023) (HYPOTHESIS).
- Own design: [world-branch](../../specs/execution/world-branch.md), [robust-decision-record](../../specs/execution/robust-decision-record.md).
- Unknown: Supplier feasibility, price and capacity unknown. Canonical questions: U-04.
- Stop/limit: No assumed split feasibility means recommendation conditional only.

### T12 — Симуляция / SIMULATE

Compare independent synthetic branches. WAIT leaves zero at hour 72, 240 demand unmet by hour 96. Split leaves 480 at hour 72 and no unmet demand by hour 96.

При ожидании 240 листов спроса не удовлетворены к часу 96; при разделении остаток на час 72 — 480.

- Public context: [O-044](../EVIDENCE_MAP.md#o-044) / S-057, [O-096](../EVIDENCE_MAP.md#o-096) / S-111. Claim context: [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS), [C-023](../EVIDENCE_MAP.md#c-023) (HYPOTHESIS).
- Own design: [world-branching-scenarios](../../architecture/execution/world-branching-scenarios.md), [world-branch](../../specs/execution/world-branch.md).
- Unknown: Real outcome and simulation fidelity unknown. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: Simulation never changes production state or demonstrates vendor performance.

### T13 — Предложение / DECISION_PROPOSAL

Recommend a conditional next step, record alternatives. Suggest considering split only if feasible. No economic optimum claimed; objective was modeled unmet sheet demand.

Предложить рассмотреть условное разделение, если оно реально окажется доступным.

- Public context: [O-003](../EVIDENCE_MAP.md#o-003) / S-054, [O-096](../EVIDENCE_MAP.md#o-096) / S-111. Claim context: [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS).
- Own design: [decision-record](../../specs/execution/decision-record.md), [robust-decision-record](../../specs/execution/robust-decision-record.md).
- Unknown: Economic optimum and actual decision quality unknown. Canonical questions: U-05.
- Stop/limit: Unresolved cost or feasibility is reported, not invented; may abstain.

### T14 — Согласование / REVIEW

Model a review of the proposed simulation only. Fictional reviewer accepts exact scenario version and scope for a local mock run. Not a real approval or permission to contact supplier.

Отдельный вымышленный согласующий разрешает только локальную симуляцию.

- Public context: [O-001](../EVIDENCE_MAP.md#o-001) / S-061, [O-093](../EVIDENCE_MAP.md#o-093) / S-108, [O-106](../EVIDENCE_MAP.md#o-106) / S-122. Claim context: [C-017](../EVIDENCE_MAP.md#c-017) (HYPOTHESIS).
- Own design: [action](../../specs/execution/action.md), [state-machines](../../architecture/execution/state-machines.md).
- Unknown: Real permission and commit behavior unknown. Canonical questions: U-04.
- Stop/limit: A changed quantity, scope or snapshot invalidates review.

### T15 — Условное намерение / SIM_INTENT

Commit the local scenario intent. Record normalized mock intent and input version in the scenario branch only; no actual dispatcher or business write.

Записать условное намерение в ветку сценария без внешнего действия.

- Public context: [O-093](../EVIDENCE_MAP.md#o-093) / S-108, [O-094](../EVIDENCE_MAP.md#o-094) / S-109. Claim context: [C-017](../EVIDENCE_MAP.md#c-017) (HYPOTHESIS).
- Own design: [world-branch](../../specs/execution/world-branch.md), [functions-actions](../../architecture/execution/functions-actions.md).
- Unknown: Real execution and durable action recovery unknown. Canonical questions: U-04.
- Stop/limit: Unauthorized or stale scenario version blocks the run.

### T16 — Условное получение / SIM_RECEIPT

Produce the synthetic split receipt. At virtual hour 48, 480 sheets credited to simulation; at hour 96, second 480. Tagged SIMULATED and incompatible with real effect receipt.

Два условных поступления, на часах 48 и 96, не реальные подтверждения доставки.

- Public context: [O-084](../EVIDENCE_MAP.md#o-084) / S-098, [O-054](../EVIDENCE_MAP.md#o-054) / S-068, [O-055](../EVIDENCE_MAP.md#o-055) / S-069. Claim context: [C-023](../EVIDENCE_MAP.md#c-023) (HYPOTHESIS).
- Own design: [world-branch](../../specs/execution/world-branch.md), [action](../../specs/execution/action.md).
- Unknown: Actual delivery and external effect unknown. Canonical questions: U-04.
- Stop/limit: Missing receipt is unknown; no retry or external mutation.

### T17 — Оценка / EVALUATE

Check modeled result and preserve trace. Hour 72 stock=480; hour 96 after receipt=720, unmet=0. Compare with WAIT and retain assumptions; association/simulation not causal effect.

Сравнить обе ветки и сохранить допущения.

- Public context: [O-044](../EVIDENCE_MAP.md#o-044) / S-057, [O-072](../EVIDENCE_MAP.md#o-072) / S-086, [O-090](../EVIDENCE_MAP.md#o-090) / S-105. Claim context: [C-002](../EVIDENCE_MAP.md#c-002) (HYPOTHESIS), [C-015](../EVIDENCE_MAP.md#c-015) (HYPOTHESIS).
- Own design: [evaluation](../../architecture/assurance/evaluation.md), [outcome](../../specs/domain/outcome.md).
- Unknown: Real causal effect and measured KPI unknown. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: No synthetic result may enter real Outcome Ledger; no model promotion.

### T18 — Обновление знания / KNOWLEDGE_UPDATE

Persist example conclusion with status and replay links. Append a synthetic scenario conclusion 'under these inputs, the split avoids modeled unmet demand'; keep F-002/F-003 and alternate result. Production knowledge remains unchanged.

Добавить условный вывод; реальный остаток и история свидетельств не изменяются.

- Public context: [O-072](../EVIDENCE_MAP.md#o-072) / S-086, [O-090](../EVIDENCE_MAP.md#o-090) / S-105, [O-108](../EVIDENCE_MAP.md#o-108) / S-124. Claim context: [C-002](../EVIDENCE_MAP.md#c-002) (HYPOTHESIS), [C-001](../EVIDENCE_MAP.md#c-001) (HYPOTHESIS).
- Own design: [temporal-epistemic-kernel](../../architecture/core/temporal-epistemic-kernel.md), [claim](../../specs/domain/claim.md), [outcome](../../specs/domain/outcome.md).
- Unknown: Real inventory and future evidence unknown. Canonical questions: none specifically assigned; private mechanism still unverified.
- Stop/limit: No actual receipt means real inventory UNKNOWN; later real evidence would be separate and cannot be fabricated.

## Separate software-delivery lane

Apollo's [published plans and reported state](../EVIDENCE_MAP.md#o-004) relate to software delivery. A software revision does not replenish cardboard stock. The case is independent of a particular vendor deployment. The [system catalog](../../reconstruction/system/README.md) is a logical description; the [formal design](../../ARCHITECTURE.md) is our own. Real inventory remains unknown.

## Reproduce / Воспроизвести

From repository root: `python3 docs/reader-paths/validate_readers.py`. Local deterministic accounting, no external connections. See [prospective reader test](reader_test_protocol.md); no people tested.
