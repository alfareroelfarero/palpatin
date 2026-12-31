# Agent lifecycle / Жизненный цикл агента

[Unified fictional scenario](../reader-paths/scenario.md) · [Reader levels](../reader-paths/reader_journeys.md) · [State table](agent_states.json) · [Tool contracts](tool_contracts.json) · [Sequence source](agent_sequence.mmd)

**OWN_DESIGN · ILLUSTRATIVE SYNTHETIC ONLY.** The diagram is a local engineering illustration of the same CARTON-DEMO case; it is not Palantir's private workflow, a deployed PALPATINE implementation, or an actual agent operating a factory. Participant labels identify logical roles, not observed services. All reviews and receipts are fictional. No model invocation, supplier contact, external effects, production writes, or canonical evidence/memory admission. The mock ledger is not a security boundary.

**СОБСТВЕННЫЙ ПРОЕКТ · ТОЛЬКО УСЛОВНЫЙ ПРИМЕР.** Все данные, роли, согласования и поступления вымышлены. Диаграмма показывает нашу локальную инженерную модель, а не скрытую реализацию Palantir. Нет реального обращения к поставщику, запуска LLM, изменения остатков или записи в реестр научных свидетельств и долговременную память.

## One useful question / Один полезный вопрос

A fictional workshop has 720 sheets at h0, uses 10 per hour, and delivery of 960 is postponed from h48 to h96. Can the stock last 72 hours? Under these fixed assumptions, waiting exhausts stock at h72 and leaves 240 unmet by h96. Splitting the **same** order into two modeled receipts of 480 at h48 and h96 leaves 480 at h72, 720 after h96 and zero unmet. Feasibility, costs and actual delivery remain unknown.

Условный цех имеет 720 листов при расходе 10 в час; поступление 960 листов перенесено с часа 48 на час 96. При ожидании запас иссякает на час 72, а к часу 96 непокрытая потребность — 240 листов. Условное разделение **того же** заказа на две части по 480 листов сохраняет 480 листов на час 72, даёт остаток 720 после часа 96 и нулевой непокрытый спрос. Реальная возможность, стоимость и доставка неизвестны.

The engineering question is more than arithmetic: what is known, what is allowed, what is only proposed, and what outcome can be stated?

Инженерный вопрос шире арифметики: что известно, что разрешено, что только предложено и какой результат можно считать полученным?

## Sequence / Последовательность

```mermaid
sequenceDiagram
    autonumber
    actor R as Fictional reader
    participant A as Local demo coordinator
    participant F as Pinned synthetic fixture
    participant C as Local deterministic calculator
    actor V as Simulated reviewer
    participant M as In-memory mock ledger
    Note over R,M: OWN_DESIGN · CARTON-DEMO · no real supplier, model, vendor runtime or production effect
    R->>A: T01 Intent: risk in 72 hours
    A->>A: T02 Check purpose and read scope
    alt Read permission denied or indeterminate
        A-->>R: Stop, no fixture read
    else Read permitted
        A->>F: T03 Read F-001 to F-005
        Note over A,F: Bounded retries for local reads only; exhaustion stops
        F-->>A: T04 Current and superseded delivery assumptions
        A->>A: T05 Validate completeness, units and versions
        alt Incomplete, contradictory or stale input
            A-->>R: Stop; unknown is not zero
        else Valid fixture
            A->>A: T06 Link fictional objects
            A->>A: T07 Derive queryable projection
            A->>F: T08 Read scoped snapshot
            A->>A: T09 Compile permitted context; no LLM
            A->>C: T10 Forecast baseline shortage
            A->>C: T11 Compare hypothetical alternatives
            C-->>A: T12 Local arithmetic for WAIT and SPLIT
            A->>A: T13 Conditional proposal, not authority
            A->>V: T14 Independent simulated review of exact input and proposal
            alt Review denied, timed out, stale, revoked or aborted
                A-->>R: Stop before mock dispatch
            else Review and current guards valid
                A->>M: T15 Record scoped mock intent
                M->>M: T16 Apply local receipt at most once per identical key in this run
                alt Matching receipt visible
                    M-->>A: SIMULATED receipt
                else Mock receipt missing
                    M-->>A: Receipt visibility UNKNOWN
                    loop At most two permitted status probes; never reapply
                        A->>M: Reconcile exact local key and fingerprint
                    end
                    M-->>A: Matching receipt or unresolved UNKNOWN
                else Reused key with conflicting payload
                    M-->>A: Reject duplicate only; original receipt remains intact
                end
                alt Matching simulated receipt confirmed
                    A->>C: T17 Compare result with modeled prediction
                    alt Current visibility and synthetic scope valid
                        A->>A: T18 Append branch-local synthetic conclusion
                        A-->>R: Scoped modeled result only
                    else Revoked or attempted canonical admission
                        A-->>R: Stop, no knowledge append
                    end
                else Original receipt unknown, or request denied
                    A-->>R: Stop; no success or canonical knowledge claim
                end
            end
        end
    end
    Note over A,M: No production writes; no evidence or durable-memory admission. Not exactly-once external delivery.
```

The stable T IDs correspond to the [machine-readable stage-09 trace](../reader-paths/scenario_trace.json). State names, exact transition predicates, owner boundaries, alternatives, audit events and tool/receipt fields are described in [agent_states.json](agent_states.json) and [tool_contracts.json](tool_contracts.json). The latter is a proposed seven-tool contract set, not a claim that the minimal simulator implements every declared contract.

| Steps | English | Русский | Boundary |
|---|---|---|---|
| T01–T02 | Intent and purpose-scoped access | Намерение и область доступа | Asking does not grant capabilities. |
| T03–T05 | Read, retain versions, validate | Чтение, версии, проверка данных | Missing is not zero; a delivery promise is not a receipt. |
| T06–T09 | Link objects; derive view; query; compile context | Связь объектов, представление, запрос, контекст | A derived snapshot does not own truth or durable memory. |
| T10–T13 | Forecast, options, compare, propose | Прогноз, варианты, сравнение, предложение | Conditional finding, not operational authority. |
| T14–T15 | Separate review; scoped mock intent | Отдельное согласование; условное намерение | Exact scope and current guards; no real supplier action. |
| T16 | Confirm or reconcile a mock receipt | Подтверждение или сверка условного поступления | Unknown visibility is not failure; no repeat dispatch. |
| T17–T18 | Evaluate and retain synthetic conclusion | Оценка и сохранение условного вывода | No unverified success or canonical admission. |

## Trace index / Указатель шагов

- [T01 — Намерение / INTENT](../reader-paths/scenario.md#t01--намерение--intent)
- [T02 — Область доступа / ACCESS_SCOPE](../reader-paths/scenario.md#t02--область-доступа--access_scope)
- [T03 — Чтение входов / INGEST_FIXTURES](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures)
- [T04 — Версия наблюдения / VERSION_OBSERVATION](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation)
- [T05 — Проверка данных / VALIDATE](../reader-paths/scenario.md#t05--проверка-данных--validate)
- [T06 — Связь объектов / LINK_OBJECTS](../reader-paths/scenario.md#t06--связь-объектов--link_objects)
- [T07 — Представление / PROJECTION](../reader-paths/scenario.md#t07--представление--projection)
- [T08 — Запрос / QUERY](../reader-paths/scenario.md#t08--запрос--query)
- [T09 — Контекст / CONTEXT](../reader-paths/scenario.md#t09--контекст--context)
- [T10 — Прогноз / FORECAST](../reader-paths/scenario.md#t10--прогноз--forecast)
- [T11 — Варианты / OPTIONS](../reader-paths/scenario.md#t11--варианты--options)
- [T12 — Симуляция / SIMULATE](../reader-paths/scenario.md#t12--симуляция--simulate)
- [T13 — Предложение / DECISION_PROPOSAL](../reader-paths/scenario.md#t13--предложение--decision_proposal)
- [T14 — Согласование / REVIEW](../reader-paths/scenario.md#t14--согласование--review)
- [T15 — Условное намерение / SIM_INTENT](../reader-paths/scenario.md#t15--условное-намерение--sim_intent)
- [T16 — Условное получение / SIM_RECEIPT](../reader-paths/scenario.md#t16--условное-получение--sim_receipt)
- [T17 — Оценка / EVALUATE](../reader-paths/scenario.md#t17--оценка--evaluate)
- [T18 — Обновление знания / KNOWLEDGE_UPDATE](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update)

## Why negative paths matter / Зачем отрицательные пути

- **Denied / запрещено:** stop before reading or before mock intent. An approved proposal does not add authority; changed inputs, stale approval or revoked access block dispatch.
- **Missing, contradictory or stale / недостаточно, противоречиво или устарело:** stop without defaulting missing values to zero. A timeout before possible commit is a stop; retries apply only to bounded read operations, not writes.
- **Duplicate / повтор:** an identical key and exact fingerprint may return the same matching mock receipt in this run; a different payload under the same key is rejected separately; the original matching receipt is retained. This is not a durability or exactly-once guarantee in a distributed system.
- **Lost receipt / потерянное подтверждение:** a possible mock commit is not a verified failure. At most two local status probes can look for the matching receipt, without invoking the effect again. If unresolved or access is revoked, stop with an unknown receipt. Do not infer success, failure, compensation, or outcome.
- **Aborted / отменено:** pre-commit abort prevents application; post-commit abort with no observable receipt leaves an unknown local result, not a rollback guarantee.
- **Knowledge / знание:** T17–T18 require a matching simulated receipt and refer only to the scoped fictional calculation. Neither a tool result nor modeled delivery becomes a public observation, real Outcome, durable MemoryItem, or procedure.

## Evidence and design / Свидетельства и проектирование

The [stage-09 trace](../reader-paths/scenario_trace.json) carries exact context-only O/S and C links, own-design references and step-specific scenario unknowns. Read [O-003](../EVIDENCE_MAP.md#o-003) for the documented configured agent interface, [C-015](../EVIDENCE_MAP.md#c-015) for a hypothesis, and [U-05](../../reconstruction/UNKNOWNS.md#u-05--agent-context-compiler), [U-06](../../reconstruction/UNKNOWNS.md#u-06--model-router), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory) for unresolved mechanisms. None proves this diagram. Source review dated 27 December 2026 does not establish historical deployment at the cutoff of 23 August 2026.

Наши правила являются самостоятельными проектными решениями: [владение состоянием](../../architecture/core/canonical-state-ownership.md), [автоматы состояний](../../architecture/execution/state-machines.md), [контракт инструмента](../../specs/execution/tool-call.md), [контракт условной ветки](../../specs/execution/world-branch.md), [контекст](../../specs/execution/context-snapshot.md). Они не взяты из закрытой реализации. Прогноз, наблюдение и условный результат имеют разную природу.

## Reproduce / Воспроизвести

From repository root, run the current local [simulator v2](scenario_simulator/simulate_v2.py):

```sh
python3 docs/agent-lifecycle/scenario_simulator/simulate_v2.py
```

The simulator reads the pinned local fixture, performs deterministic arithmetic and uses an in-memory mock ledger. It needs no credentials or network. Its scope is the fixed synthetic case and the declared executable subset, not the complete reference architecture or production reliability. See the [scenario test directory](scenario_tests) for negative-path exercises. Merely reading the proposed tool schema is not an implemented tool service. The [historical executable subset](executable_subset.json) specifies the original small in-process helper; no actual service authentication, cryptographic trust, wall-clock scheduling or egress sandbox is demonstrated. Proposed additional state rules are design material and not all executable.

Семь уровней чтения и целевое время остаются проектной картой; испытаний с реальными читателями не проводилось. Этот пример не демонстрирует реальную экономическую или производственную эффективность.

## Version 2.8 simulator guards / Действующие проверки симулятора 2.8

The original [simulator v1](scenario_simulator/simulate.py), [state table](agent_states.json), and [31-case recorded acceptance result](scenario_tests/acceptance_result.json) are retained byte-for-byte as historical evidence. The active v2 simulator adds [explicit guard transitions](scenario_simulator/v2_guards.json): malformed or mismatched local mock receipts cannot advance to T17/T18; changed snapshot or policy fingerprint under the same key conflicts; missing required JSON data stops with an explicit status; simultaneous arrivals are added by the exploratory calculator. These are local synthetic checks, not authentic external evidence, a distributed commit, or an implementation of the proposed seven tools.

В исторических 31 сценариях и артефактах исходные результаты не изменены. Активная версия v2 воспроизводит их состояния и счётчики, а дополнительные проверки моделируют повреждение учебной квитанции, изменение контекста/политики, отсутствие обязательных полей и поступления в один час. Реальных действий и постоянной записи нет.

```sh
python3 -B docs/agent-lifecycle/scenario_tests/test_simulator_v2.py
```

[Active tests](scenario_tests/test_simulator_v2.py) · [Active guard overlay](scenario_simulator/v2_guards.json).
