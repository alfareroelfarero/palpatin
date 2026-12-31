"""Bilingual README research plate for the EWTAR 2.0 executable method.

Explanatory projection only: no source fetching, claim promotion, calibration or
modification of the historical evidence registry.
"""


def ewtar_sections(ru: bool) -> str:
    """Return one equivalent EN/RU Markdown segment with native GitHub math."""
    def tr(en, rus):
        return rus if ru else en

    parts = [
        tr("### The five epistemic levels", "### Пять уровней знания"),
        tr("Levels identify **the kind of knowledge**, not points on a confidence scale. Evidence access, review status, scope and origin are separate; an observation about a document is not a fact about deployed code.",
           "Уровни определяют **вид знания**, а не баллы уверенности. Доступ к источнику, статус проверки, область применимости и происхождение учитываются отдельно; наблюдение о тексте не является фактом о развёрнутом коде."),
        tr("""| Kind | What it establishes |
|---|---|
| `FACT` · fact | The exact bounded statement directly established by an admitted primary artifact. |
| `INDIRECT_TRACE` · indirect evidence | An observed trace whose connection to a mechanism remains uncertain. |
| `RECONSTRUCTION` · logical reconstruction | One explanation consistent with the evidence under explicit assumptions. |
| `HYPOTHESIS` · hypothesis | A testable candidate, not itself evidence. |
| `UNKNOWN` · unknown | A missing discriminator; not evidence of absence. |""",
           """| Вид | Что устанавливает |
|---|---|
| `FACT` · факт | Точное ограниченное утверждение, непосредственно подтверждённое допущенным первичным материалом. |
| `INDIRECT_TRACE` · косвенное свидетельство | Наблюдаемый след, связь которого с механизмом остаётся неопределённой. |
| `RECONSTRUCTION` · логическая реконструкция | Одно объяснение свидетельств при явных допущениях. |
| `HYPOTHESIS` · гипотеза | Проверяемый кандидат, сам по себе не свидетельство. |
| `UNKNOWN` · неизвестное | Нет различающего наблюдения; это не подтверждает отсутствие механизма. |"""),
        tr("Own design (`OWN_DESIGN`) and finite model results (`MODEL_RESULT`) have separate origins. [Full epistemic specification](methodology/EWTAR_SPEC.md).",
           "Авторский проект (`OWN_DESIGN`) и результаты конечных моделей (`MODEL_RESULT`) имеют отдельное происхождение. [Полная эпистемическая спецификация](methodology/EWTAR_SPEC.md)."),
        tr("### EWTAR 2.0 · mathematical kernel", "### EWTAR 2.0 · математическое ядро"),
        tr("**1. Admit only relevant evidence.** The temporal guard requires exact scope, an independently witnessed immutable revision, publication and public availability by the cutoff, review within the selected horizon, and applicability covering the queried point or interval. Withdrawal takes effect at its recorded time. The guard verifies record compatibility—not genuine source truth. [Bitemporal guard](methodology/ewtar2/temporal.py).",
           "**1. Допускать только релевантные свидетельства.** Временной фильтр требует точного контекста, подтверждённой неизменяемой ревизии, публикации и публичной доступности к установленной границе, проверки в пределах горизонта знаний и применимости ко всему запрошенному интервалу или моменту. Отзыв действует с момента регистрации. Фильтр проверяет совместимость записей, а не истинность источника. [Двухвременной фильтр](methodology/ewtar2/temporal.py)."),
        tr("**2. Filter candidate worlds.** Let $W$ be a declared finite catalogue, $q$ a check, $P(q,w)$ the allowed outcomes for world $w$, and $E$ the active admitted nonconflicting observations in the exact context. Then",
           "**2. Фильтровать допустимые миры.** Пусть $W$ — заданный конечный каталог, $q$ — проверка, $P(q,w)$ — допустимые исходы в мире $w$, а $E$ — активные допущенные непротиворечивые наблюдения в точном контексте. Тогда"),
        r"""```math
W(E)=\{w\in W:\;\forall(q,y)\in E,\ y\in P(q,w)\}.
```""",
        tr("An unconstrained OTHER world is retained by default. Missing predictions permit all declared outcomes; denied or unavailable reads supply no negative fact. Contradictory reports quarantine the query; the overall assessment is UNKNOWN.",
           "По умолчанию сохраняется неограниченный вариант OTHER. Отсутствующий прогноз допускает все заданные исходы; отказ или недоступность источника не являются отрицательным фактом. Противоречащие сообщения изолируют запрос, итоговая оценка остаётся UNKNOWN."),
        tr("For a requested Boolean property $f$, the kernel admits a determinate conditional answer only on a consistent, nonempty closed catalogue of survivors with unanimous explicit values:",
           "Для целевого булева свойства $f$ ядро выдаёт определённый условный ответ только при непротиворечивом, непустом закрытом каталоге оставшихся миров, единогласно задающих явное значение:"),
        r"""```math
A_f(E)=\begin{cases}
v,&W(E)\ne\varnothing,\;\forall w\in W(E):f(w)=v,\\
\mathrm{UNKNOWN},&\text{otherwise.}
\end{cases}
```""",
        tr("Here the first branch additionally requires no conflict and no surviving OTHER; even unanimity does not prove that the declared catalogue describes reality. [Finite kernel](methodology/ewtar2/core.py).",
           "Здесь первая ветвь дополнительно требует отсутствия конфликта и оставшегося OTHER; даже единогласие не доказывает соответствие каталога реальности. [Конечное ядро](methodology/ewtar2/core.py)."),
        tr("**3. Recompute grounded signed logic.** Let $G$ be admitted active signed grounds, $R$ be conjunctive Horn rules, and $X$ a set of signed literals. The separate solver computes the least closure:",
           "**3. Пересчитывать обоснованный знаковый вывод.** Пусть $G$ — активные допущенные знаковые основания, $R$ — конъюнктивные правила Хорна, а $X$ — множество знаковых литералов. Отдельный решатель построит наименьшее замыкание:"),
        r"""```math
\begin{aligned}
F(X)&=G\cup X\cup\{h:\ (B\to h)\in R,\ B\subseteq X\},\\
X^*&=\mathrm{lfp}_{\varnothing}F.
\end{aligned}
```""",
        tr("For a literal, retain only subset-minimal sets of declared supporting roots. Independent evidence is not inferred from different labels. Positive and negative derivability are separate: BOTH means conflicting grounds; it does not license arbitrary inference. Cycles without active grounds derive nothing. Removing a ground triggers cold recomputation, not recycling old conclusions. The guards return no partial closure when limits are exceeded. [Signed Horn solver](methodology/ewtar2/grounded.py).",
           "Для литерала сохраняются лишь минимальные по включению множества объявленных корней поддержки. Разные метки не доказывают независимость. Положительные и отрицательные выводы раздельны: BOTH означает конфликт оснований, а не право выводить всё подряд. Цикл без активного основания ничего не выводит. При отзыве основания выполняется пересчёт с нуля, а не повторное использование старых выводов. При превышении лимитов решатель не возвращает частичное замыкание. [Знаковый решатель Хорна](methodology/ewtar2/grounded.py)."),
        tr("**4. Measure sensitivity to withdrawal.** For an initially determinate answer $a=A_f(E)$ and active root labels $L$, revoke all ledger observations from a chosen subset of roots and reassess:",
           "**4. Измерять чувствительность к отзыву.** Для первоначально определённого ответа $a=A_f(E)$ и активных меток корней $L$ отзываем все записи журнала выбранного подмножества корней и переоцениваем:"),
        r"""```math
k=\min_{U\subseteq L}\{|U|:\ A_f(E\setminus U)\ne a\}.
```""",
        tr("$E\\setminus U$ denotes root revocation, not subtraction of individual observation IDs. UNKNOWN counts as change; no finite cut is reported when none exists, the initial answer is indeterminate, or bounds prevent evaluation. $k$ is a perturbation metric, not a probability. [Root sensitivity](methodology/ewtar2/root_sensitivity.py).",
           "$E\\setminus U$ означает отзыв корней, а не вычитание отдельных ID наблюдений. UNKNOWN считается изменением; конечный размер разреза не выдаётся, если разреза нет, исходный ответ неопределён или вычисление ограничено. $k$ — мера чувствительности, не вероятность. [Чувствительность к корням](methodology/ewtar2/root_sensitivity.py)."),
        tr("**5. Choose the next check with a finite budget.** For survivors $S$, unused queries $Q$, budget $b$, cost $c_q$, and residual $D(S)$ (world count, or differing-label pairs in the standalone planner), define $S_{q,y}=\\{w\\in S:y\\in P(q,w)\\}$. The first optimization pass is",
           "**5. Выбрать следующую проверку при ограниченном бюджете.** Для оставшихся миров $S$, неиспользованных запросов $Q$, бюджета $b$, стоимости $c_q$ и остатка $D(S)$ (число миров либо пар с разными целевыми метками в отдельном планировщике) зададим $S_{q,y}=\\{w\\in S:y\\in P(q,w)\\}$. Первый проход оптимизации:"),
        r"""```math
\begin{aligned}
Q_b &= \{q\in Q:\ c_q\le b\},\\
M_q &= \max_{y:S_{q,y}\ne\varnothing}V(S_{q,y},Q\setminus\{q\},b-c_q),\\
V(S,Q,b)&=\min\bigl(D(S),\min_{q\in Q_b} M_q\bigr).
\end{aligned}
```""",
        tr("STOP leaves $D(S)$ (if no query is affordable, only STOP is available); each chosen query is consumed once. The second pass minimizes worst total cost under the **same global optimal residual bound** at every branch. A capped search returns an explicitly nonoptimal fallback. The exact CLI defaults to `target_gated_world_count`: when the Boolean target is already determinate it can stop. Explicit opt-in `survey_world_count` optimizes the surviving-world count even when the Boolean target is fixed. Exact bounds concern execution of the **returned policy tree (`policy.branches`)**, not repeated calls to `select()`: replanning may terminate earlier by target or spend more within the original budget. Inspect `goal`, `bounds_scope` and `replan_inherits_bounds=false` in JSON. [Planner](methodology/ewtar2/planner.py) · [Frozen matrices and results](methodology/ewtar2/benchmark_results.json).",
           "STOP оставляет $D(S)$ (если нет доступных по бюджету запросов, остаётся только STOP); каждый выбранный запрос используется не более одного раза. Второй проход минимизирует максимальную суммарную стоимость при **одной глобальной оптимальной границе остатка** на всех ветвях. При достижении лимита поиск выдаёт явно неоптимальный запасной вариант. По умолчанию точный CLI использует `target_gated_world_count`: если булева цель уже определена, он может остановиться. Явный режим `survey_world_count` оптимизирует число оставшихся миров даже при определённой цели. Точные границы относятся к выполнению **возвращённого дерева политики (`policy.branches`)**, а не к повторным вызовам `select()`: перепланирование может остановиться раньше по цели или потратить больше в пределах исходного бюджета. Поля JSON `goal`, `bounds_scope` и `replan_inherits_bounds=false` отмечают это разделение. [Планировщик](methodology/ewtar2/planner.py) · [Зафиксированные матрицы и результаты](methodology/ewtar2/benchmark_results.json)."),
        tr("""```mermaid
flowchart TD
    accTitle: EWTAR evidence review loop
    accDescr: Human review and scoped evidence feed a conditional conclusion or unknown.
    A["Scoped question and alternatives"] --> B["Manual public-source review"]
    B --> C{"Scope and time eligible?"}
    C -->|No| U["UNKNOWN or new review"]
    C -->|Yes| D["Active scoped ledger"]
    D --> E["World filter / signed closure"]
    E --> F{"Target determinate?"}
    F -->|Yes| G["Conditional conclusion"]
    F -->|No| H["Choose next check or stop"]
    H -->|Within budget| B
    H -->|Stop| U
    D -->|Withdrawal| E
```""",
           """```mermaid
flowchart TD
    accTitle: Цикл проверки свидетельств EWTAR
    accDescr: Ручная проверка и допустимые сведения дают условный вывод или неизвестность.
    A["Вопрос и альтернативы"] --> B["Ручная проверка источника"]
    B --> C{"Контекст и время допустимы?"}
    C -->|Нет| U["UNKNOWN или новая проверка"]
    C -->|Да| D["Активный журнал"]
    D --> E["Фильтр миров / знаковое замыкание"]
    E --> F{"Цель определена?"}
    F -->|Да| G["Условный вывод"]
    F -->|Нет| H["Следующая проверка или стоп"]
    H -->|Есть бюджет| B
    H -->|Стоп| U
    D -->|Отзыв| E
```"""),
        tr("This is an explanatory composite of separate modules and a human review step, not an automatically connected runtime or source crawler.",
           "Это поясняющая композиция отдельных модулей и ручной проверки, а не автоматически связанная среда исполнения или сборщик источников."),
        tr("### Evidence in action · one reviewable chain", "### Свидетельство в действии · одна проверяемая цепочка"),
        tr("The 31 December 2026 overlay inspected **12 public pages / 13 document statements** (5 yes, 8 no). One example traces a narrow negative document answer without turning it into a negative assertion about a deployed system:",
           "В отдельном слое проверки от 31 декабря 2026 года рассмотрены **12 публичных страниц / 13 утверждений о документах** (5 «да», 8 «нет»). Пример показывает узкий отрицательный ответ о тексте, не превращая его в отрицательное утверждение о развёрнутой системе:"),
        tr("""| Step | Evidence / result |
|---|---|
| Source | P2-S03 · [Action reverts, Caveats](https://www.palantir.com/docs/foundry/action-types/action-reverts), retrieved HTTP 200 on the review date; publisher root ROOT-PALANTIR. |
| Question | P2-O04 · Does the described revert automatically undo external consequences? |
| Document-level result | `FALSE` within `CURRENT_PUBLIC_DOCUMENT_STATEMENT_ONLY`: object-edit reversal does not itself compensate earlier external effects. |
| Sensitivity | Root cut = 1; duplicate same-root records do not change the answer; revocation reopens UNKNOWN. |
| Hidden mechanism / historical deployment | Both UNKNOWN, with no automatic canonical promotion. A separate compensating workflow may exist. |
| Design consequence | Proposed independent design: maintain separate external-effect and compensation records. Not a tested vendor mechanism. |""",
           """| Шаг | Свидетельство / результат |
|---|---|
| Источник | P2-S03 · [Action reverts, Caveats](https://www.palantir.com/docs/foundry/action-types/action-reverts), получен HTTP 200 в день проверки; корень издателя ROOT-PALANTIR. |
| Вопрос | P2-O04 · Отменяет ли описанный возврат автоматически внешние последствия? |
| Результат о тексте | `FALSE` в области `CURRENT_PUBLIC_DOCUMENT_STATEMENT_ONLY`: возврат правок объекта сам по себе не компенсирует ранее произведённые внешние эффекты. |
| Чувствительность | Разрез корней = 1; дубликат того же корня не меняет ответ; отзыв возвращает UNKNOWN. |
| Скрытый механизм / историческое развёртывание | Оба UNKNOWN, без автоматического изменения статусов реестра. Отдельный процесс компенсации может существовать. |
| Следствие для проекта | Предложение для собственной архитектуры: разделить записи внешних эффектов и их компенсации. Не тест механизма поставщика. |"""),
        tr("The manual observations share one publisher root. In the baseline, 120/129 source pointers share that root; the overlay does not independently confirm the historical cut-off of 23 August 2026. All 37 illustrative historical case replays abstain on a unique mechanism with no admitted historical discriminators. [Versioned packet](reconstruction/ewtar2-application/packet.json) · [Stored results](reconstruction/ewtar2-application/results.json) · [Baseline and limitations](reconstruction/ewtar2-application/README.md).",
           "Ручные наблюдения имеют один корень издателя. В базовом реестре тому же корню принадлежат 120/129 указателей; новый слой не подтверждает независимо историческое положение на 23 августа 2026 года. Во всех 37 иллюстративных исторических прогонах единственный механизм не установлен, поскольку не допущено ни одного исторического различающего наблюдения. [Пакет](reconstruction/ewtar2-application/packet.json) · [Сохранённые результаты](reconstruction/ewtar2-application/results.json) · [База и ограничения](reconstruction/ewtar2-application/README.md)."),
        tr('<a id="how-much-better-is-the-method"></a>\n\n### Comparative experimental results and limits', '<a id="насколько-эффективнее-метод"></a>\n\n### Сравнительные результаты и ограничения'),
        tr("""| Control | Result | Boundary |
|---|---|---|
| Synthetic 8-world identity, budget 20 | Worst residual 3 → 2; exact identities 2/8 → 0/8; worst cost 18 → 20 | Fixed/greedy/static vs exact robust policy: smaller worst residual need not mean more answers. |
| Separate Boolean target in same fixture | Correctly resolved 8/8 exact-policy branches under declared readable outcomes | Not identification of hidden architecture. |
| Marquez documented/code control | Both 14/20 correct, 6 abstentions, 0 wrong | Exploratory, fixed packet, not blind. |
| CPython Queue / SQLite / Git exact-version contract pilot | Both 9/12 correct, 3 abstentions, 0 wrong | Shared author, manual encoding, not blind; no measured gain. |""",
           """| Контроль | Результат | Ограничение |
|---|---|---|
| Синтетическая идентификация 8 миров, бюджет 20 | Худший остаток 3 → 2; точных идентификаций 2/8 → 0/8; максимальная стоимость 18 → 20 | Фиксированная/жадная/статическая стратегии против точной: меньший худший остаток не гарантирует больше ответов. |
| Отдельная булева цель той же задачи | Верно решены 8/8 ветвей точной политики при заявленных читаемых исходах | Не идентификация скрытой архитектуры. |
| Контроль Marquez по документам и коду | Обе стратегии: 14/20 верных, 6 отказов, 0 ошибок | Поисковый, фиксированный пакет, без ослепления. |
| Контроль контрактов точных версий CPython Queue / SQLite / Git | Обе стратегии: 9/12 верных, 3 отказа, 0 ошибок | Общий автор, ручное кодирование, без ослепления; измеримого выигрыша нет. |"""),
        tr("The controls have different meanings and denominators; there is no aggregate accuracy. [Finite comparison](methodology/ewtar2/benchmark_results.json) · [CLI integration control](methodology/ewtar2/integration_check.py) · [Marquez](methodology/benchmark-control/benchmark_report.md) · [Exact-version OSS pilot](methodology/ewtar2/oss_pilot.md). Independent blind calibration and superiority have not been established.",
           "Контроли имеют разные смыслы и знаменатели; общей точности нет. [Конечное сравнение](methodology/ewtar2/benchmark_results.json) · [Интеграционный контроль CLI](methodology/ewtar2/integration_check.py) · [Marquez](methodology/benchmark-control/benchmark_report.md) · [Контроль контрактов OSS](methodology/ewtar2/oss_pilot.md). Независимая слепая калибровка и превосходство не установлены."),
        tr("### Run the method on a toy packet", "### Запустить метод на учебном пакете"),
        tr("The closed two-world example encodes one synthetic reviewed positive statement. It makes no claim about Palantir. Run from the repository root:",
           "Закрытый пример из двух миров кодирует одно синтетическое проверенное положительное утверждение. Он не утверждает ничего о Palantir. Запуск из корня репозитория:"),
        """```sh
python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json
python3 -B methodology/ewtar2/validate.py
python3 -B reconstruction/ewtar2-application/replay.py --check
```""",
        tr("The first command returns the following projection of its actual JSON assessment:",
           "Первая команда возвращает следующую выборку полей фактической JSON-оценки:"),
        """```json
{
  "answer": "TRUE",
  "conditional": true,
  "reason": "UNANIMOUS_CLOSED_MODEL"
}
```""",
        tr("[Minimal input packet](methodology/ewtar2/demo_packet.json) · [Method and guard details](methodology/ewtar2/README.md). The last command checks the stored document overlay offline, not live sources.",
           "[Минимальный входной пакет](methodology/ewtar2/demo_packet.json) · [Метод и детали ограничителей](methodology/ewtar2/README.md). Последняя команда офлайн проверяет сохранённый слой документов, а не живые источники."),
    ]
    return "\n\n".join(parts)
