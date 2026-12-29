const ATLAS = {
  "models": [
    {
      "id": "epistemic",
      "title": [
        "Memory",
        "Память"
      ],
      "question": [
        "Can a conclusion outlive its only source?",
        "Может ли вывод пережить свой единственный источник?"
      ],
      "detail": [
        "Start again from the previous answer and a cycle can keep two claims alive. Recomputing from surviving sources removes them. Four literals, positive unary rules only.",
        "Если начать с прошлого ответа, два утверждения в цикле могут поддержать друг друга. Пересчёт от оставшихся источников снимает оба. Проверены четыре литерала и правила с одной положительной предпосылкой."
      ],
      "metric": [
        "Unsupported after retraction",
        "Необоснованные выводы после отзыва"
      ],
      "value": 17668,
      "total": 131072,
      "field": "cyclicFalseSupport"
    },
    {
      "id": "readset",
      "title": [
        "Concurrency",
        "Конкуренция изменений"
      ],
      "question": [
        "Can two valid decisions leave nobody on duty?",
        "Могут ли два верных решения оставить смену пустой?"
      ],
      "detail": [
        "Each operator sees the other on duty. Checking just the record being changed lets both leave. Atomic validation of both records prevents every violation in these six schedules.",
        "Оба дежурных видят напарника и одновременно решают уйти. Проверка только своей записи пропускает оба решения. Атомарная проверка обеих записей устранила все нарушения в шести вариантах."
      ],
      "metric": [
        "Violations with local checks",
        "Нарушения при локальной проверке"
      ],
      "value": 2,
      "total": 6,
      "field": "0.violations"
    },
    {
      "id": "normalization",
      "title": [
        "Time",
        "Время"
      ],
      "question": [
        "When does a record become usable?",
        "Когда запись можно использовать?"
      ],
      "detail": [
        "A record received before a cutoff may be committed later. Testing both dates gave no mismatches on the four-tick grid.",
        "Запись может прийти до выбранной даты, а попасть в реестр позже. Проверка обеих дат совпала с эталоном на сетке из четырёх моментов времени."
      ],
      "metric": [
        "Premature inclusion by arrival time",
        "Преждевременное включение по времени получения"
      ],
      "value": 10,
      "total": 40,
      "field": "time.unsafeRetrievedOnly"
    },
    {
      "id": "bounded",
      "title": [
        "Dispatch",
        "Отправка"
      ],
      "question": [
        "Can a blind retry duplicate work?",
        "Может ли повтор удвоить действие?"
      ],
      "detail": [
        "Two jobs share one unit. Weakening the budget, dispatch authorization or retry rule separately produces a witness in each variant. The baseline visits 18 states.",
        "У двух задач общий лимит в одну единицу. Поочерёдное ослабление контроля бюджета, полномочий и повтора даёт по контрпримеру. Базовая модель обходит 18 состояний."
      ],
      "metric": [
        "Weakened variants with a witness",
        "Ослабленные варианты с контрпримером"
      ],
      "value": 3,
      "total": 3,
      "field": "count:violation"
    },
    {
      "id": "composition",
      "title": [
        "History",
        "История"
      ],
      "question": [
        "Can a simulated event become a fact by mistake?",
        "Может ли сценарий попасть в историю как факт?"
      ],
      "detail": [
        "Removing the boundary lets a simulated effect appear as an observation. Two other separate systems test missing causes and future versions. Their composition is untested.",
        "Без проверки имитация действия попадает в наблюдения. Две другие системы проверяют потерю причины и доступ к будущей версии. Совместная работа трёх систем здесь не проверялась."
      ],
      "metric": [
        "Weakened systems with a witness",
        "Ослабленные системы с контрпримером"
      ],
      "value": 3,
      "total": 3,
      "field": "count:violation"
    },
    {
      "id": "joint",
      "title": [
        "Coordination",
        "Согласованность"
      ],
      "question": [
        "What breaks when checks interact?",
        "Как связаны проверки при исполнении?"
      ],
      "detail": [
        "The guarded run visits 3,408 states and 14,168 edges. Each weakened variant has a counterexample, including a commit without its outgoing event. The model assumes atomic owner updates.",
        "Базовый вариант охватывает 3 408 состояний и 14 168 переходов. У каждого ослабления есть контрпример, включая запись без исходящего события. Обновление у владельца считается атомарным."
      ],
      "metric": [
        "Variants with a failing trace",
        "Варианты с нарушением"
      ],
      "value": 10,
      "total": 10,
      "field": "count:violation"
    },
    {
      "id": "independence",
      "title": [
        "Invariants",
        "Инварианты"
      ],
      "question": [
        "Does one check make another redundant?",
        "Может ли одна проверка заменить другую?"
      ],
      "detail": [
        "Each disabled group exposes its own monitored violation while the others stay quiet. This isolates selected monitors. One group switches off two checks together.",
        "Отключение каждой группы выявило нарушение только её условия. Так проверяются конкретные индикаторы. В одной группе отключаются сразу две проверки."
      ],
      "metric": [
        "Groups with an isolated violation",
        "Группы с изолированным нарушением"
      ],
      "value": 7,
      "total": 7,
      "field": "isolated"
    },
    {
      "id": "geometry",
      "title": [
        "Dependencies",
        "Зависимости"
      ],
      "question": [
        "Is the available data a consistent snapshot?",
        "Всегда ли доступные данные согласованы?"
      ],
      "detail": [
        "A visible child may be missing its parent. Keeping only records with their required predecessors matched the subset oracle for 64 forward graphs on four nodes.",
        "Запись может быть видна без своей предпосылки. Отбор записей со всеми предками совпал с полным перебором подмножеств для 64 ациклических графов на четырёх вершинах."
      ],
      "metric": [
        "Naive cuts that fail",
        "Несогласованные наивные срезы"
      ],
      "value": 516,
      "total": 1024,
      "field": "causalCuts.naiveCutFails"
    },
    {
      "id": "intelligence",
      "title": [
        "Planning",
        "Планирование"
      ],
      "question": [
        "Can a second question change the value of the first?",
        "Может ли второй вопрос сделать первый полезным?"
      ],
      "detail": [
        "Two individually unhelpful answers can jointly resolve a choice. Dynamic programming matched exhaustive decision trees up to depth two in four equiprobable worlds.",
        "Два по отдельности бесполезных ответа вместе определяют выбор. Динамическое программирование совпало с перебором деревьев глубины до двух в четырёх равновероятных мирах."
      ],
      "metric": [
        "Cases where a greedy choice lost",
        "Случаи проигрыша жадной стратегии"
      ],
      "value": 432,
      "total": 32928,
      "field": "greedyWorse"
    },
    {
      "id": "optimization",
      "title": [
        "Allocation",
        "Распределение"
      ],
      "question": [
        "What changes when tasks share inputs?",
        "Как общие данные влияют на выбор задач?"
      ],
      "detail": [
        "Three tasks compete for a budget. Exact joint selection with shared inputs beats isolated greedy selection in some cases. Both sharing and selection change, so this cannot isolate the algorithm’s gain.",
        "Три задачи конкурируют за бюджет. Точный совместный выбор с общими данными иногда выигрывает у раздельного жадного. Меняются сразу два условия, поэтому весь выигрыш нельзя приписать алгоритму."
      ],
      "metric": [
        "Joint selection wins",
        "Победы совместного выбора"
      ],
      "value": 38961,
      "total": 296352,
      "field": "allocation.better"
    },
    {
      "id": "privacy",
      "title": [
        "Visibility",
        "Видимость"
      ],
      "question": [
        "Can metadata distinguish two hidden states?",
        "Позволяют ли метаданные различить скрытые состояния?"
      ],
      "detail": [
        "A variant exposing metadata distinguishes paired traces that the guarded observer cannot distinguish. The comparison stops at the first authorized differing release.",
        "При раскрытии метаданных наблюдатель различает пары, совпадающие в строгом режиме. Сравнение заканчивается при первом разрешённом различающемся ответе."
      ],
      "metric": [
        "Distinguishable pairs with metadata",
        "Различимые пары при раскрытии метаданных"
      ],
      "value": 3706,
      "total": 14043,
      "field": "result.metadata.violations"
    },
    {
      "id": "liveness",
      "title": [
        "Deadlines",
        "Сроки"
      ],
      "question": [
        "When must the caller hear about uncertainty?",
        "Когда нужно сообщить о неопределённости?"
      ],
      "detail": [
        "Without a deadline a caller may never receive a timely status. With a trusted supervisor at each tick the guarded rule passes the five-event horizon, even when the effect is unknown.",
        "Без срока ответ может запоздать. При проверке на каждом такте строгий вариант укладывается в срок на горизонте пяти событий, даже когда итог неизвестен."
      ],
      "metric": [
        "Traces failing without a deadline",
        "Нарушения без срока ответа"
      ],
      "value": 1600,
      "total": 3125,
      "field": "stats.noDeadline.badTraces"
    },
    {
      "id": "contract",
      "title": [
        "Replay",
        "Повторы"
      ],
      "question": [
        "Is the same key always the same request?",
        "Означает ли один ключ один и тот же запрос?"
      ],
      "detail": [
        "Omitting the scope can turn a new command into an apparent replay. The strict version matches the reference on every sequence of three requests in the finite input alphabet.",
        "Без области действия новая команда может выглядеть повтором. Строгий вариант совпал с эталоном на всех последовательностях из трёх запросов в заданном алфавите."
      ],
      "metric": [
        "Mismatches when scope is omitted",
        "Расхождения без учёта области действия"
      ],
      "value": 672,
      "total": 4096,
      "field": "idempotency.stats.omitScope.mismatch"
    },
    {
      "id": "authority",
      "title": [
        "Delegation",
        "Делегирование"
      ],
      "question": [
        "Can a delegated permission outlive its parent?",
        "Что произойдёт после отзыва родительского права?"
      ],
      "detail": [
        "Checking only the child grant can miss a revoked parent. The strict release rule has no observed violations here and assumes an authoritative version and an atomic check at release.",
        "Проверка только дочернего разрешения может пропустить отзыв родительского. В строгом режиме нарушений не найдено при условии актуальной версии прав и атомарной проверки при выдаче."
      ],
      "metric": [
        "Failing traces with child check alone",
        "Нарушения при проверке только дочернего права"
      ],
      "value": 154,
      "total": 32768,
      "field": "stats.leafOnly.badTraces"
    },
    {
      "id": "resource",
      "title": [
        "Budget",
        "Бюджет"
      ],
      "question": [
        "Does a timeout release a reservation?",
        "Освобождает ли тайм-аут резерв?"
      ],
      "detail": [
        "A provider may still charge after timeout. Early release exposes unfunded work. The two-job model assumes a hard upper bound on the eventual bill.",
        "После тайм-аута счёт ещё может прийти. Раннее снятие резерва оставляет работу без покрытия. В модели двух задач итоговая стоимость ограничена сверху."
      ],
      "metric": [
        "Bad transitions with early release",
        "Ошибочные переходы при раннем снятии резерва"
      ],
      "value": 200,
      "total": 332,
      "field": "results.1.badEdges"
    },
    {
      "id": "evolution",
      "title": [
        "Evaluation",
        "Оценка"
      ],
      "question": [
        "Can different test examples share a source?",
        "Могут ли разные примеры иметь один источник?"
      ],
      "detail": [
        "Six traces come from three roots. Splitting by trace ID leaves shared roots across training and testing. Only 216 splits separate the roots. Statistical independence is a separate question.",
        "Шесть записей происходят из трёх источников. Деление по идентификатору допускает общий источник у обучения и теста. Лишь 216 разбиений разделяют источники. Статистическую независимость это не доказывает."
      ],
      "metric": [
        "Splits with shared roots",
        "Разбиения с общими источниками"
      ],
      "value": 386,
      "total": 602,
      "field": "lineage.traceOnlyFalse"
    },
    {
      "id": "physical",
      "title": [
        "Storage",
        "Хранение"
      ],
      "question": [
        "Can a committed update lose its event?",
        "Может ли запись остаться без события?"
      ],
      "detail": [
        "Splitting the record and its outgoing event creates gaps. The guarded catalogue has zero bad edges in 193 transitions. Each variant has its own reachable state space.",
        "Раздельная запись данных и исходящего события допускает разрыв. В строгом варианте нарушений нет на 193 переходах. У каждого варианта своё множество достижимых состояний."
      ],
      "metric": [
        "Gaps in the split-commit variant",
        "Разрывы при раздельной записи"
      ],
      "value": 67,
      "total": 275,
      "field": "results.1.bad"
    }
  ],
  "stops": [
    [
      "Intent",
      "Запрос",
      "Goal and scope",
      "Цель и доступ",
      "Who may ask this question, and for what purpose?",
      "Кто вправе задать вопрос и с какой целью?",
      "architecture/core/trust-boundaries.md"
    ],
    [
      "Data",
      "Данные",
      "Records and time",
      "Записи и время",
      "Which version was available at the decision cutoff?",
      "Какая версия была доступна на момент решения?",
      "architecture/data/temporal-consistency.md"
    ],
    [
      "Ontology",
      "Онтология",
      "Objects and links",
      "Объекты и связи",
      "Do two records refer to the same object? Keep identity separate from the current view.",
      "Относятся ли две записи к одному объекту? Отделите его идентичность от текущего представления.",
      "architecture/semantic/ontology-engine.md"
    ],
    [
      "Context",
      "Контекст",
      "Permitted view",
      "Доступный срез",
      "Which objects can the agent read under the current policy?",
      "Какие объекты агент может прочитать по действующим правилам?",
      "architecture/intelligence/agent-runtime.md"
    ],
    [
      "Plan",
      "План",
      "Compare options",
      "Выбор варианта",
      "What alternatives are admissible, and would another observation change the choice?",
      "Какие варианты допустимы? Изменится ли выбор после ещё одного наблюдения?",
      "architecture/intelligence/active-intelligence-planner.md"
    ],
    [
      "Approval",
      "Разрешение",
      "Separate reviewer",
      "Проверка прав",
      "Who authorized this exact proposal? An expired approval blocks dispatch.",
      "Кто одобрил именно это предложение? Просроченное разрешение останавливает отправку.",
      "architecture/core/trust-boundaries.md"
    ],
    [
      "Execution",
      "Исполнение",
      "Record intent",
      "Запись намерения",
      "Has the request been committed for dispatch? A recorded intent alone cannot confirm an effect.",
      "Зафиксирована ли команда на отправку? Запись намерения ещё не подтверждает исполнение.",
      "architecture/execution/state-machines.md"
    ],
    [
      "Receipt",
      "Проверка",
      "Match the result",
      "Сверка результата",
      "Does the receipt match the request? A missing receipt calls for a status lookup. An unresolved outcome stays unknown.",
      "Соответствует ли подтверждение запросу? Если оно потерялось, проверяем статус. Без ответа результат остаётся неизвестным.",
      "docs/visual-atlas/agent.md#a05"
    ],
    [
      "Evaluation",
      "Оценка",
      "Compare forecast",
      "Сверка прогноза",
      "How does the observed outcome compare with the prediction? Keep synthetic outcomes separate.",
      "Совпал ли результат с прогнозом? Исходы имитации учитываются отдельно.",
      "architecture/assurance/feedback-loops.md"
    ],
    [
      "Memory",
      "Память",
      "Admit evidence",
      "Допуск сведений",
      "What may be retained for a future decision? The demo retains only a local conclusion in memory.",
      "Что можно сохранить для следующего решения? В демо вывод живёт только в памяти текущего запуска.",
      "architecture/data/execution-procedural-memory.md"
    ]
  ],
  "links": [
    {
      "id": "I01",
      "start": [
        "Fictional office inventory operator / external record provider",
        "Fictional office inventory operator / external record provider"
      ],
      "end": [
        "Connectors",
        "Подключения"
      ],
      "status": "ILLUSTRATIVE_ONLY",
      "payload": "Fictional stock record",
      "scope": "Sample business workflow; no deployed connection",
      "refs": [
        "O-070"
      ]
    },
    {
      "id": "I02",
      "start": [
        "Connectors",
        "Подключения"
      ],
      "end": [
        "Datasets",
        "Наборы данных"
      ],
      "status": "HYPOTHESIS",
      "payload": "Ingested record represented by dataset",
      "scope": "Logical composition not universal invocation",
      "refs": [
        "O-069",
        "O-070"
      ]
    },
    {
      "id": "I03",
      "start": [
        "Datasets",
        "Наборы данных"
      ],
      "end": [
        "Pipelines",
        "Конвейеры"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Dataset input and derived data requirements",
      "scope": "Configured transform only",
      "refs": [
        "O-070",
        "O-080"
      ]
    },
    {
      "id": "I04",
      "start": [
        "Pipelines",
        "Конвейеры"
      ],
      "end": [
        "Index coordination",
        "Координация индекса"
      ],
      "status": "HYPOTHESIS",
      "payload": "Derived datasource",
      "scope": "Possible sample composition not mandatory",
      "refs": [
        "O-002",
        "O-087"
      ]
    },
    {
      "id": "I05",
      "start": [
        "Schema & metadata",
        "Схема и метаданные"
      ],
      "end": [
        "Index coordination",
        "Координация индекса"
      ],
      "status": "HYPOTHESIS",
      "payload": "Schema and indexing configuration",
      "scope": "Logical relationship not a protocol",
      "refs": [
        "O-001",
        "O-085",
        "O-087"
      ]
    },
    {
      "id": "I06",
      "start": [
        "Index coordination",
        "Координация индекса"
      ],
      "end": [
        "Backend generation",
        "Генерация сервера"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Indexed representation",
      "scope": "Documented batch pipeline scope, not global switch",
      "refs": [
        "O-002",
        "O-085",
        "O-087"
      ]
    },
    {
      "id": "I07",
      "start": [
        "Backend generation",
        "Генерация сервера"
      ],
      "end": [
        "Object queries",
        "Запросы объектов"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Object query representation",
      "scope": "Functional relationship not physical call",
      "refs": [
        "O-085",
        "O-091"
      ]
    },
    {
      "id": "I08",
      "start": [
        "Object queries",
        "Запросы объектов"
      ],
      "end": [
        "Configured assistant",
        "Ассистент AIP"
      ],
      "status": "HYPOTHESIS",
      "payload": "Configured query context",
      "scope": "Possible assistant workflow only",
      "refs": [
        "O-003",
        "O-063"
      ]
    },
    {
      "id": "I09",
      "start": [
        "Configured assistant",
        "Ассистент AIP"
      ],
      "end": [
        "Retrieval & context",
        "Поиск и контекст"
      ],
      "status": "HYPOTHESIS",
      "payload": "Session and retrieval context",
      "scope": "Separate documented product surfaces, no generic store",
      "refs": [
        "O-061",
        "O-112"
      ]
    },
    {
      "id": "I10",
      "start": [
        "Configured assistant",
        "Ассистент AIP"
      ],
      "end": [
        "Tools & functions",
        "Инструменты и функции"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Configured tool inputs/results",
      "scope": "Supported tool configuration",
      "refs": [
        "O-003",
        "O-063"
      ]
    },
    {
      "id": "I11",
      "start": [
        "Tools & functions",
        "Инструменты и функции"
      ],
      "end": [
        "Object actions",
        "Действия объектов"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Preconfigured allowed action",
      "scope": "Ontology MCP interface only",
      "refs": [
        "O-093",
        "O-094"
      ]
    },
    {
      "id": "I12",
      "start": [
        "Object actions",
        "Действия объектов"
      ],
      "end": [
        "Index coordination",
        "Координация индекса"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "User edits in indexed view",
      "scope": "Documented batch scope, no global transaction",
      "refs": [
        "O-084",
        "O-087"
      ]
    },
    {
      "id": "I13",
      "start": [
        "Stream contracts",
        "Потоки"
      ],
      "end": [
        "Index coordination",
        "Координация индекса"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Configured stream updates",
      "scope": "Arrival ordering scoped, not global",
      "refs": [
        "O-002",
        "O-088"
      ]
    },
    {
      "id": "I14",
      "start": [
        "Compute allocation",
        "Вычислительные ресурсы"
      ],
      "end": [
        "Pipelines",
        "Конвейеры"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Eligible project compute usage",
      "scope": "Queues non-universal, not spending cap",
      "refs": [
        "O-102",
        "O-103"
      ]
    },
    {
      "id": "I15",
      "start": [
        "Identity federation",
        "Федерация идентичности"
      ],
      "end": [
        "Authorization",
        "Авторизация"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Identity/group information",
      "scope": "Authorization model not exact enforcement path",
      "refs": [
        "O-051",
        "O-106",
        "O-107"
      ]
    },
    {
      "id": "I16",
      "start": [
        "Authorization",
        "Авторизация"
      ],
      "end": [
        "Object queries",
        "Запросы объектов"
      ],
      "status": "HYPOTHESIS",
      "payload": "Logical authorization scope",
      "scope": "Not a literal middleware call",
      "refs": [
        "O-001",
        "O-106"
      ]
    },
    {
      "id": "I17",
      "start": [
        "Authorization",
        "Авторизация"
      ],
      "end": [
        "Object actions",
        "Действия объектов"
      ],
      "status": "HYPOTHESIS",
      "payload": "Permission scope",
      "scope": "Not a single IAM server",
      "refs": [
        "O-001",
        "O-106"
      ]
    },
    {
      "id": "I18",
      "start": [
        "Automation effects",
        "Эффекты автоматизации"
      ],
      "end": [
        "Object actions",
        "Действия объектов"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Configured effect/action request",
      "scope": "Partial effects on timeout possible",
      "refs": [
        "O-053",
        "O-054",
        "O-055"
      ]
    },
    {
      "id": "I19",
      "start": [
        "Pipelines",
        "Конвейеры"
      ],
      "end": [
        "Lineage & telemetry",
        "Происхождение и телеметрия"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Build check and lineage metadata",
      "scope": "Visible resource-level scope",
      "refs": [
        "O-072",
        "O-080",
        "O-090"
      ]
    },
    {
      "id": "I20",
      "start": [
        "Datasets",
        "Наборы данных"
      ],
      "end": [
        "Retention & recovery",
        "Хранение и восстановление"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Dataset retention policy",
      "scope": "Policy statement not measured deletion",
      "refs": [
        "O-071",
        "O-104"
      ]
    },
    {
      "id": "I21",
      "start": [
        "Fictional software maintainer",
        "Fictional software maintainer"
      ],
      "end": [
        "Release workflow",
        "Процесс выпуска"
      ],
      "status": "ILLUSTRATIVE_ONLY",
      "payload": "Fictional configuration revision",
      "scope": "Software loop distinct from operations",
      "refs": [
        "O-074"
      ]
    },
    {
      "id": "I22",
      "start": [
        "Release workflow",
        "Процесс выпуска"
      ],
      "end": [
        "Apollo Hub–Spoke",
        "Apollo Hub–Spoke"
      ],
      "status": "UNKNOWN",
      "payload": "Cross-product bridge unidentified",
      "scope": "Context only; no proven direct API/transaction",
      "refs": [
        "O-004",
        "O-074"
      ]
    },
    {
      "id": "I23",
      "start": [
        "Apollo Hub–Spoke",
        "Apollo Hub–Spoke"
      ],
      "end": [
        "Illustrative managed environment",
        "Illustrative managed environment"
      ],
      "status": "ILLUSTRATIVE_ONLY",
      "payload": "Fictional plan/report status",
      "scope": "Scoped software-release example no actual execution",
      "refs": [
        "O-004"
      ]
    },
    {
      "id": "I24",
      "start": [
        "Ontology peering",
        "Связь онтологий"
      ],
      "end": [
        "Illustrative peer enrollment (actual configuration unknown)",
        "Illustrative peer enrollment (actual configuration unknown)"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Mapped source data",
      "scope": "Source data one direction; support conditions apply",
      "refs": [
        "O-005",
        "O-098"
      ]
    },
    {
      "id": "I25",
      "start": [
        "Ontology peering",
        "Связь онтологий"
      ],
      "end": [
        "Illustrative peer enrollment (actual configuration unknown)",
        "Illustrative peer enrollment (actual configuration unknown)"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Configured action-data synchronization",
      "scope": "Potential bidirectional exchange; eventual consistency scoped to action data",
      "refs": [
        "O-005",
        "O-098"
      ]
    },
    {
      "id": "I26",
      "start": [
        "Illustrative peer enrollment (actual configuration unknown)",
        "Illustrative peer enrollment (actual configuration unknown)"
      ],
      "end": [
        "Ontology peering",
        "Связь онтологий"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Configured incoming action data",
      "scope": "Only where bidirectional action peering configured",
      "refs": [
        "O-005"
      ]
    },
    {
      "id": "I27",
      "start": [
        "Embedded/offline",
        "Встроенные и офлайн"
      ],
      "end": [
        "Schema & metadata",
        "Схема и метаданные"
      ],
      "status": "HYPOTHESIS",
      "payload": "Local object subset on reconnect",
      "scope": "Not equivalent to cross-enrollment peer interface",
      "refs": [
        "O-073"
      ]
    },
    {
      "id": "I28",
      "start": [
        "Transport interfaces",
        "Транспортные API"
      ],
      "end": [
        "Object queries",
        "Запросы объектов"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Object set subscription/update",
      "scope": "Subscription contract only, not durable global log",
      "refs": [
        "O-095"
      ]
    },
    {
      "id": "I29",
      "start": [
        "Evaluation surfaces",
        "Оценка и сценарии"
      ],
      "end": [
        "Configured assistant",
        "Ассистент AIP"
      ],
      "status": "HYPOTHESIS",
      "payload": "Evaluation or hypothetical context",
      "scope": "Configured assessment, not proven production evaluator",
      "refs": [
        "O-044",
        "O-096"
      ]
    },
    {
      "id": "I30",
      "start": [
        "Object queries",
        "Запросы объектов"
      ],
      "end": [
        "Fictional office inventory operator / external record provider",
        "Fictional office inventory operator / external record provider"
      ],
      "status": "ILLUSTRATIVE_ONLY",
      "payload": "Fictional inventory query result",
      "scope": "Sample only",
      "refs": [
        "O-091"
      ]
    },
    {
      "id": "I31",
      "start": [
        "Fictional office inventory operator / external record provider",
        "Fictional office inventory operator / external record provider"
      ],
      "end": [
        "Object actions",
        "Действия объектов"
      ],
      "status": "ILLUSTRATIVE_ONLY",
      "payload": "Human reviewed sample stock request",
      "scope": "No external effect or production action",
      "refs": [
        "O-001",
        "O-084"
      ]
    },
    {
      "id": "I32",
      "start": [
        "Ontology peering",
        "Связь онтологий"
      ],
      "end": [
        "Automation effects",
        "Эффекты автоматизации"
      ],
      "status": "HYPOTHESIS",
      "payload": "Possible configured update-driven automation",
      "scope": "Not universal; duplicates possible",
      "refs": [
        "O-005",
        "O-053"
      ]
    },
    {
      "id": "I33",
      "start": [
        "Object identity",
        "Идентичность объектов"
      ],
      "end": [
        "Schema & metadata",
        "Схема и метаданные"
      ],
      "status": "HYPOTHESIS",
      "payload": "Typed identifier or mapped reference",
      "scope": "No real-world identity matching guarantee",
      "refs": [
        "O-009",
        "O-005"
      ]
    },
    {
      "id": "I34",
      "start": [
        "Model development",
        "Разработка моделей"
      ],
      "end": [
        "Configured assistant",
        "Ассистент AIP"
      ],
      "status": "HYPOTHESIS",
      "payload": "Candidate configured model asset",
      "scope": "No proven universal route or fallback",
      "refs": [
        "O-083",
        "O-060"
      ]
    },
    {
      "id": "I35",
      "start": [
        "Developer tooling",
        "Инструменты разработчика"
      ],
      "end": [
        "Release workflow",
        "Процесс выпуска"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Versioned resource packaging",
      "scope": "Supported Foundry tooling only",
      "refs": [
        "O-064",
        "O-075"
      ]
    },
    {
      "id": "I36",
      "start": [
        "Resource catalog",
        "Каталог ресурсов"
      ],
      "end": [
        "Authorization",
        "Авторизация"
      ],
      "status": "DOCUMENT_DESCRIPTION_ONLY",
      "payload": "Project access boundary",
      "scope": "Discretionary grants and mandatory controls distinct",
      "refs": [
        "O-077",
        "O-106"
      ]
    }
  ]
};
