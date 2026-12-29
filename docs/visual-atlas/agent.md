# Agent lifecycle / Цикл агента

[All categories](README.md) · [Legacy atlas](../ATLAS.md)

**F** fact · **I** indirect trace · **R** reconstruction · **H** hypothesis · **U** unknown. Origin and review status are coded separately. [Full legend / полная легенда](README.md). Every figure has a readable bilingual transcript; no depiction proves a private vendor runtime.

## A01

### From intent to conclusion / От намерения до вывода

This fictional lifecycle separates proposal, review, mock receipt and knowledge; none is a real-world action.

Условный цикл различает предложение, согласование, макетное поступление и знание; реальных действий нет.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A01-dark.svg">
  <img src="atlas_light_dark/A01.svg" width="100%" alt="A01. From intent to conclusion. This fictional lifecycle separates proposal, review, mock receipt and knowledge; none is a real-world action. Text labels encode knowledge kind, origin and review status. A01. От намерения до вывода. Условный цикл различает предложение, согласование, макетное поступление и знание; реальных действий нет. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A01.svg) · [SVG dark](atlas_light_dark/A01-dark.svg) · [Editable data](atlas_sources/A01.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Intent + access / Запрос и доступ** — T01–T02 • scope first / T01–T02 • сначала доступ. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T01](../reader-paths/scenario.md#t01--намерение--intent), [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Validated context / Проверенный контекст** — T03–T09 • versions + query / T03–T09 • версии и запрос. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [T07](../reader-paths/scenario.md#t07--представление--projection), [T08](../reader-paths/scenario.md#t08--запрос--query), [T09](../reader-paths/scenario.md#t09--контекст--context), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Forecast + options / Прогноз и варианты** — T10–T13 • proposal only / T10–T13 • лишь предложение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [T11](../reader-paths/scenario.md#t11--варианты--options), [T12](../reader-paths/scenario.md#t12--симуляция--simulate), [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Separate review / Отдельное согласование** — T14–T15 • mock intent only / T14–T15 • условное намерение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Receipt + check / Поступление и оценка** — T16–T17 • confirm or stop / T16–T17 • проверить или стоп. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Scoped conclusion / Условный вывод** — T18 • local branch only / T18 • лишь локальная ветка. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).

**Directed relationships / направленные связи (not actual network calls):**

- Intent + access → Validated context: permitted / разрешено. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Validated context → Forecast + options: valid input / вход проверен. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T09](../reader-paths/scenario.md#t09--контекст--context), [T10](../reader-paths/scenario.md#t10--прогноз--forecast), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Forecast + options → Separate review: propose / предложить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [T14](../reader-paths/scenario.md#t14--согласование--review), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Separate review → Receipt + check: mock only / лишь макет. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Receipt + check → Scoped conclusion: if matched / если совпало. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A02

### Read before reasoning / Сначала проверка данных

Denied, missing, inconsistent, stale or exhausted reads stop; the demo never replaces missing sheets with zero.

Отказ, неполные, противоречивые, устаревшие данные или исчерпание попыток останавливают цикл; пропуск не становится нулём.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A02-dark.svg">
  <img src="atlas_light_dark/A02.svg" width="100%" alt="A02. Read before reasoning. Denied, missing, inconsistent, stale or exhausted reads stop; the demo never replaces missing sheets with zero. Text labels encode knowledge kind, origin and review status. A02. Сначала проверка данных. Отказ, неполные, противоречивые, устаревшие данные или исчерпание попыток останавливают цикл; пропуск не становится нулём. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A02.svg) · [SVG dark](atlas_light_dark/A02-dark.svg) · [Editable data](atlas_sources/A02.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Request access / Проверить доступ** — T02 • purpose + scope / T02 • цель и границы. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [agent_states.json](../../docs/agent-lifecycle/agent_states.json), [data-use.md](../../specs/control/data-use.md).
- **Read pinned fixture / Прочитать набор** — T03–T04 • current + prior / T03–T04 • новая и старая версии. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [temporal-version.md](../../specs/domain/temporal-version.md).
- **Validate input / Проверить вход** — T05 • units, completeness / T05 • единицы, полнота. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [agent_states.json](../../docs/agent-lifecycle/agent_states.json), [world-state-quality.md](../../specs/domain/world-state-quality.md).
- **Continue to context / Собрать контекст** — T06–T09 • scoped snapshot / T06–T09 • снимок в границах. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [T07](../reader-paths/scenario.md#t07--представление--projection), [T08](../reader-paths/scenario.md#t08--запрос--query), [T09](../reader-paths/scenario.md#t09--контекст--context), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Stop / Стоп** — Denied or unknown permission / Отказ или неясный доступ. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Stop with reason / Стоп с причиной** — Missing/stale/conflict; retry cap / Пропуск/устаревание; предел. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

**Directed relationships / направленные связи (not actual network calls):**

- Request access → Read pinned fixture: allow / разрешить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Request access → Stop: deny / unknown / отказ / неясно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T02](../reader-paths/scenario.md#t02--область-доступа--access_scope), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Read pinned fixture → Validate input: complete / полно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Read pinned fixture → Stop with reason: read failure / сбой чтения. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T03](../reader-paths/scenario.md#t03--чтение-входов--ingest_fixtures), [T04](../reader-paths/scenario.md#t04--версия-наблюдения--version_observation), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Validate input → Continue to context: consistent / согласовано. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [T06](../reader-paths/scenario.md#t06--связь-объектов--link_objects), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Validate input → Stop with reason: conflict / конфликт. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T05](../reader-paths/scenario.md#t05--проверка-данных--validate), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A03

### Context: evidence and design / Контекст: следы и проект

Public interface descriptions and the local snapshot model constrain questions, not private context compilation or durable memory.

Описания публичных интерфейсов и наша модель снимка задают вопросы, но не раскрывают закрытый сбор контекста и память.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A03-dark.svg">
  <img src="atlas_light_dark/A03.svg" width="100%" alt="A03. Context: evidence and design. Public interface descriptions and the local snapshot model constrain questions, not private context compilation or durable memory. Text labels encode knowledge kind, origin and review status. A03. Контекст: следы и проект. Описания публичных интерфейсов и наша модель снимка задают вопросы, но не раскрывают закрытый сбор контекста и память. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A03.svg) · [SVG dark](atlas_light_dark/A03-dark.svg) · [Editable data](atlas_sources/A03.json)

**Scope / границы:** MIXED: O records describe retrieved public artifacts only (O-061 and O-112 remain PROPOSED); T09 is OWN_DESIGN. Historical hypothesis cutoff 2026-08-23; documentation accessed 2026-12-27; private mechanism unproven.

**Text transcript / текстовая версия**

- **Pro-code agent docs / Документация агента** — O-003 • configured agent scope / O-003 • конфигурация и доступ. Kind: FACT; origin: VENDOR_PUBLIC; review: REVIEWED_PUBLIC_CONTRACT. Sources/context: [O-003](../EVIDENCE_MAP.md#o-003), [S-054](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Retrieval interface / Интерфейс извлечения** — O-061 • proposed observation / O-061 • предложенное наблюдение. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-061](../EVIDENCE_MAP.md#o-061), [S-075](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Session context docs / Контекст сеанса** — O-112 • proposed observation / O-112 • предложенное наблюдение. Kind: FACT; origin: VENDOR_PUBLIC; review: PROPOSED_SOURCE_CONTEXT. Sources/context: [O-112](../EVIDENCE_MAP.md#o-112), [S-129](../../evidence/source-index.json), [observations.json](../../evidence/observations.json).
- **Our local snapshot / Наш локальный снимок** — T09 • compile permitted input / T09 • допустимый вход. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T09](../reader-paths/scenario.md#t09--контекст--context), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [context-snapshot.md](../../specs/execution/context-snapshot.md).
- **Agent behavior / Поведение агента** — C-015 • not demonstrated / C-015 • не подтверждено. Kind: HYPOTHESIS; origin: RESEARCH_SYNTHESIS; review: HYPOTHESIS_UNCHANGED. Sources/context: [C-015](../EVIDENCE_MAP.md#c-015), [CLAIMS.json](../../reconstruction/CLAIMS.json).
- **Internal mechanisms / Внутренние механизмы** — U-05 / U-07 • unresolved / U-05 / U-07 • не установлены. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [U-05](../../reconstruction/UNKNOWNS.md#u-05--agent-context-compiler), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [C-016](../EVIDENCE_MAP.md#c-016), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A04

### Review is not authority / Согласование не равно праву

The fictional reviewer checks exact scope and proposal; stale or revoked permission blocks even the local mock intent.

Условный согласующий проверяет точный контекст и предложение; устаревшее или отозванное право блокирует даже макетное намерение.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A04-dark.svg">
  <img src="atlas_light_dark/A04.svg" width="100%" alt="A04. Review is not authority. The fictional reviewer checks exact scope and proposal; stale or revoked permission blocks even the local mock intent. Text labels encode knowledge kind, origin and review status. A04. Согласование не равно праву. Условный согласующий проверяет точный контекст и предложение; устаревшее или отозванное право блокирует даже макетное намерение. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A04.svg) · [SVG dark](atlas_light_dark/A04-dark.svg) · [Editable data](atlas_sources/A04.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Conditional proposal / Условное предложение** — T13 • not permission / T13 • не разрешение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json), [decision-record.md](../../specs/execution/decision-record.md).
- **Simulated reviewer / Условный согласующий** — T14 • exact input + proposal / T14 • точный вход и предложение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Current guards / Актуальные ограничения** — Scope, policy, fixture, manifest / Границы, политика, набор, версия. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Local mock intent / Макетное намерение** — T15 • no supplier or real write / T15 • без внешней записи. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Stop before intent / Стоп до намерения** — Denied, timeout, stale, revoked / Отказ, таймаут, отзыв, устаревание. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

**Directed relationships / направленные связи (not actual network calls):**

- Conditional proposal → Simulated reviewer: submit / передать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T13](../reader-paths/scenario.md#t13--предложение--decision_proposal), [T14](../reader-paths/scenario.md#t14--согласование--review), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Simulated reviewer → Current guards: review valid / согласовано. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T14](../reader-paths/scenario.md#t14--согласование--review), [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Simulated reviewer → Stop before intent: deny / wait out / отказ / таймаут. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T14](../reader-paths/scenario.md#t14--согласование--review), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Current guards → Local mock intent: all guards pass / проверки пройдены. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Current guards → Stop before intent: stale or revoked / отзыв / устаревание. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A05

### Unknown receipt is not failure / Неизвестный ответ — не отказ

A lost local receipt triggers at most two read-only probes; never repeat the mock effect or assume success.

Потерянный условный ответ вызывает максимум две проверки статуса; повтор эффекта и вывод об успехе запрещены.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A05-dark.svg">
  <img src="atlas_light_dark/A05.svg" width="100%" alt="A05. Unknown receipt is not failure. A lost local receipt triggers at most two read-only probes; never repeat the mock effect or assume success. Text labels encode knowledge kind, origin and review status. A05. Неизвестный ответ — не отказ. Потерянный условный ответ вызывает максимум две проверки статуса; повтор эффекта и вывод об успехе запрещены. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A05.svg) · [SVG dark](atlas_light_dark/A05-dark.svg) · [Editable data](atlas_sources/A05.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Mock intent / Макетное намерение** — T15 • fixed key + fingerprint / T15 • ключ и отпечаток. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Matching receipt / Совпавший ответ** — T16 • SIMULATED only / T16 • только SIMULATED. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Receipt unknown / Ответ неизвестен** — No visible matching receipt / Нет видимого совпадения. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Reconcile status / Сверить статус** — Read-only • ≤2 probes / Только чтение • ≤2 проверки. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Unresolved: stop / Не разрешено: стоп** — No redispatch or assertion / Без повтора и утверждения. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Evaluate result / Оценить результат** — T17 • synthetic only / T17 • только условно. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).

**Directed relationships / направленные связи (not actual network calls):**

- Mock intent → Matching receipt: matching receipt / ответ совпал. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Mock intent → Receipt unknown: receipt absent / нет ответа. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Receipt unknown → Reconcile status: status only / только статус. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Reconcile status → Matching receipt: matched / совпало. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Reconcile status → Unresolved: stop: denied / limit / отказ / предел. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Matching receipt → Evaluate result: evaluate / оценить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A06

### One local logical effect / Один условный эффект

Identical duplicates reuse the local receipt; a changed payload is rejected separately. No distributed exactly-once claim follows.

Точный повтор использует прежний условный ответ; изменённая нагрузка отклоняется отдельно. Гарантия распределённого exactly-once не следует.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A06-dark.svg">
  <img src="atlas_light_dark/A06.svg" width="100%" alt="A06. One local logical effect. Identical duplicates reuse the local receipt; a changed payload is rejected separately. No distributed exactly-once claim follows. Text labels encode knowledge kind, origin and review status. A06. Один условный эффект. Точный повтор использует прежний условный ответ; изменённая нагрузка отклоняется отдельно. Гарантия распределённого exactly-once не следует. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A06.svg) · [SVG dark](atlas_light_dark/A06-dark.svg) · [Editable data](atlas_sources/A06.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Fixed request identity / Фиксированная идентичность** — T15 • key and fingerprint / T15 • ключ и отпечаток. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Initial mock application / Первое макетное применение** — T16 • one local application / T16 • одно применение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Identical duplicate / Точный повтор** — Same key + payload / Тот же ключ и нагрузка. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Conflicting duplicate / Конфликтующий повтор** — Same key, changed payload / Тот же ключ, иная нагрузка. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Original receipt / Изначальный ответ** — Preserved, no new effect / Сохранён; без нового эффекта. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Conflict rejected / Конфликт отклонён** — Original retained; no apply / Оригинал сохранён; нет записи. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

**Directed relationships / направленные связи (not actual network calls):**

- Fixed request identity → Initial mock application: first / первый. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T15](../reader-paths/scenario.md#t15--условное-намерение--sim_intent), [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- Initial mock application → Original receipt: store local / сохранить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- Fixed request identity → Identical duplicate: duplicate / повтор. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Fixed request identity → Conflicting duplicate: changed / изменение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Identical duplicate → Original receipt: reuse if allowed / повторить ответ. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Conflicting duplicate → Conflict rejected: conflict / конфликт. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).

## A07

### Knowledge stays local / Знание остаётся локальным

A simulated receipt can support only a synthetic branch conclusion. Revocation or canonical-admission attempt blocks the append.

Условный ответ поддерживает лишь вывод синтетической ветки. Отзыв доступа или попытка канонизации блокируют запись.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="atlas_light_dark/A07-dark.svg">
  <img src="atlas_light_dark/A07.svg" width="100%" alt="A07. Knowledge stays local. A simulated receipt can support only a synthetic branch conclusion. Revocation or canonical-admission attempt blocks the append. Text labels encode knowledge kind, origin and review status. A07. Знание остаётся локальным. Условный ответ поддерживает лишь вывод синтетической ветки. Отзыв доступа или попытка канонизации блокируют запись. Тип знания, происхождение и статус проверки указаны текстом.">
</picture>

[Full SVG light](atlas_light_dark/A07.svg) · [SVG dark](atlas_light_dark/A07-dark.svg) · [Editable data](atlas_sources/A07.json)

**Scope / границы:** OWN_DESIGN / ILLUSTRATIVE SYNTHETIC ONLY: local CARTON-DEMO, logical roles, not vendor services; no real supplier, model invocation or external effects.

**Text transcript / текстовая версия**

- **Matching mock receipt / Совпавший условный ответ** — T16 • no real outcome / T16 • не реальный исход. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Check against model / Сверить с моделью** — T17 • conditional comparison / T17 • условное сравнение. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- **Visibility + scope / Видимость и границы** — T18 • current gate / T18 • актуальный фильтр. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Branch conclusion / Вывод ветки** — Registry admission = false / Допуск в реестр = false. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [executable_subset.json](../../docs/agent-lifecycle/executable_subset.json).
- **Deny append / Отказать в записи** — Revoked or real-label attempt / Отзыв или метка реальности. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- **Real outcome unknown / Реальный исход неизвестен** — No observation or durable memory / Нет наблюдения или памяти. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Sources/context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [C-016](../EVIDENCE_MAP.md#c-016), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

**Directed relationships / направленные связи (not actual network calls):**

- Matching mock receipt → Check against model: compare / сравнить. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T16](../reader-paths/scenario.md#t16--условное-получение--sim_receipt), [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [scenario_trace.json](../../docs/reader-paths/scenario_trace.json).
- Check against model → Visibility + scope: conditional result / условный итог. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T17](../reader-paths/scenario.md#t17--оценка--evaluate), [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Visibility + scope → Branch conclusion: valid / допустимо. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Visibility + scope → Deny append: deny / отказать. Kind: LOGICAL_RECONSTRUCTION; origin: OWN_DESIGN; review: OWN_DESIGN_ONLY. Context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [agent_states.json](../../docs/agent-lifecycle/agent_states.json).
- Branch conclusion → Real outcome unknown: not proof / не доказательство. Kind: UNKNOWN; origin: RESEARCH_SYNTHESIS; review: UNKNOWN_UNCHANGED. Context: [T18](../reader-paths/scenario.md#t18--обновление-знания--knowledge_update), [U-07](../../reconstruction/UNKNOWNS.md#u-07--generic-agent-memory), [UNKNOWNS.md](../../reconstruction/UNKNOWNS.md).

Exact reference positions and source status are in the [catalogue](atlas_catalog.json).
