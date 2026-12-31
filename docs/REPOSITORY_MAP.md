# Repository map / Карта репозитория

[Overview · EN](../README.md) · [Обзор · RU](../README.ru.md) / [Guide · Путеводитель](README.md) / **Repository map · Карта**

## Eight areas / Восемь областей

[Folder navigation EN](../README.md#repository-navigation) · [Навигация по каталогам RU](../README.ru.md#repository-navigation)

This map covers every top-level research directory. It is an index, not a new source of architectural or scientific authority.

Карта охватывает все восемь основных каталогов исследовательского репозитория. Это навигация, а не новый источник архитектурных или научных утверждений.

| Where / Каталог | What it holds and what is authoritative / Содержание и статус | Start here / Начать отсюда |
|---|---|---|
| **00 / [docs](README.md)** | Reader guides, figures, exhibits, manuscript, synthetic simulator. Figures and text are projections; active v2 code is local experimental behavior. / Путеводители, схемы, экспозиции, рукопись, симулятор. Схемы и тексты — проекции; активный v2 — локальная модель. | [Architecture atlas / Атлас архитектуры](atlas-v2/README.md) · [Scientific figures / Научные схемы](visual-atlas/README.md) · [Simulator v2](agent-lifecycle/scenario_simulator/simulate_v2.py) |
| **01 / [evidence](../evidence/README.md)** | Original public source pointers, observations and recorded model output. Source and observation registers control their respective IDs and review status; model output is not vendor evidence. / Публичные указатели, наблюдения, сохранённый вывод моделей. Реестры задают ID и статусы; вывод моделей не доказывает архитектуру Palantir. | [Sources / Источники](../evidence/source-index.json) · [Observations / Наблюдения](EVIDENCE_MAP.md) |
| **02 / [reconstruction](../reconstruction/README.md)** | Capability catalog, logical interface matrix, claims, unknowns, alternatives and lineage. Registers define scoped statuses, not internal topology. / Каталог функций, матрица связей, утверждения, неизвестное, альтернативы и происхождение. Реестры задают границы, не закрытую топологию. | [Interfaces / Интерфейсы](../reconstruction/system/interface_matrix.md) · [Alternatives / Альтернативы](../reconstruction/falsification/README.md) · [Applied EWTAR / Применение](../reconstruction/ewtar2-application/README.md) |
| **03 / [methodology](../methodology/README.md)** | Evidence-admission protocol and experimental EWTAR 2.0 kernel. Method rules and executable semantics remain distinct from empirical validation. / Протокол допуска свидетельств и экспериментальное ядро EWTAR 2.0. Правила метода и исполняемая семантика не равны научной внешней проверке. | [Protocol / Протокол](../methodology/PROTOCOL.md) · [Original EWTAR / Исходный метод](../methodology/EWTAR_SPEC.md) · [EWTAR 2.0 kernel / Ядро](../methodology/ewtar2/README.md) |
| **04 / [architecture](../architecture/README.md)** | Independent reference-design specification. Its registered semantic owners govern their defined scopes; this is proposed behavior, not a production service. / Спецификация собственного проекта. Зарегистрированные владельцы семантики задают свой scope; промышленного исполнения нет. | [Overview / Обзор](../ARCHITECTURE.md) · [Document authority / Власть документов](../architecture/core/document-authority-model.md) · [Proposed V0 / Проект V0](../architecture/implementation/v0-profile.md) |
| **05 / [specs](../specs/README.md)** | 67 logical design contracts for domain state, interfaces and failure handling. Normative inside the proposed design, not implemented API endpoints. / 67 логических проектных контрактов для данных, интерфейсов и ошибок. Нормативны в проекте, не реализованные API. | [Contract standard / Стандарт контрактов](../specs/contract-standard.md) · [Domain / Предметная область](../specs/README.md#domain-и-epistemic) |
| **06 / [research](../research/README.md)** | Mathematical foundations, finite-model source, saved results, oracles and historical obligations. Executable bounded results, not production measurements. / Математика, код конечных моделей, результаты, независимые расчёты и исторические обязательства. Ограниченные вычисления, не промышленные измерения. | [Foundations / Основания](../research/FOUNDATIONS.md) · [Reproduction / Воспроизведение](../research/REPRODUCTION.md) |
| **07 / [scripts](../scripts/README.md)** | Actual local entry points, generators, consistency and release checks. Execute after choosing the documented environment; successful checks are not scientific proof. / Локальные команды, генераторы, проверки согласованности и релиза. Запускайте в указанном окружении; PASS не доказывает научный вывод. | [Demo / Демо](../scripts/quickstart.py) · [Full validation / Полная проверка](repo-engineering/README.md) |

## Independent reference design: deep reading

Follow [one decision](atlas-v2/walk.md) through the proposed design, then compare the [active local simulator v2](agent-lifecycle/scenario_simulator/simulate_v2.py), its [guard overlay](agent-lifecycle/scenario_simulator/v2_guards.json) and [active tests](agent-lifecycle/scenario_tests/test_simulator_v2.py). The [frozen original simulator](agent-lifecycle/scenario_simulator/simulate.py), [historical case results](agent-lifecycle/scenario_tests/acceptance_result.json) and [executable subset](agent-lifecycle/executable_subset.json) preserve the earlier baseline.

Проследите [путь решения](atlas-v2/walk.ru.md), затем сопоставьте [18 переходов](reader-paths/scenario_trace.json) с [активной моделью v2](agent-lifecycle/scenario_simulator/simulate_v2.py). Десять этапов схемы раскрывают обязанности проекта; 18 переходов — нормальный путь условного сценария. Исторический набор и активные проверки различаются; ни один не реализует всю проектную архитектуру.

The [document authority model](../architecture/core/document-authority-model.md) resolves disagreements within our proposed architecture; [state ownership](../architecture/core/canonical-state-ownership.md) assigns responsibility for canonical state. Neither can promote a hypothesis or override an external source.

[Модель нормативной силы](../architecture/core/document-authority-model.md) разрешает конфликты собственного проекта; [владение состоянием](../architecture/core/canonical-state-ownership.md) определяет ответственность за канонические данные. Ни один документ не превращает гипотезу в факт о поставщике.

## Verification boundary

[Local checks](repo-engineering/README.md) cover files, links, bounded model results and simulated behavior. [External review](atlas-v2/review.md) is separate. The [documentation source map](documentation_pipeline.md) distinguishes canonical inputs from generated figures and editorial views.

Локальные проверки относятся к файлам, ссылкам, конечным моделям и условным сценариям. Независимая внешняя научная проверка — отдельная задача. [Схема источников документации](documentation_pipeline.md) разделяет исходные записи и производные представления.

## Root files / Файлы верхнего уровня

| Need / Задача | Open / Открыть |
|---|---|
| Research overview / Обзор исследования | [README.md](../README.md) · [README.ru.md](../README.ru.md) |
| Independent design / Собственный проект | [ARCHITECTURE.md](../ARCHITECTURE.md) |
| Reproducibility and version / Состав и версия | [RELEASE.md](../RELEASE.md) · [CHANGELOG.md](../CHANGELOG.md) · [repo_manifest.json](../repo_manifest.json) |
| Citation and reuse / Цитирование и использование | [CITATION.cff](../CITATION.cff) · [Rights boundary / Права](repo-engineering/release_checklist.md#rights-and-provenance-boundary--права-на-материалы) |
| Corrections and private reporting / Исправления и приватные сообщения | [CONTRIBUTING.md](../CONTRIBUTING.md) · [SECURITY.md](../SECURITY.md) |

The GitHub workflow under [.github/workflows](../.github/workflows/validate.yml) is release infrastructure, not a ninth research area. Inventory hashes cover the pinned checkout; citation should use the exact Git commit. Public access does not assign a reuse licence.

Вспомогательный [GitHub workflow](../.github/workflows/validate.yml) — инфраструктура проверки, не девятая исследовательская область. Для цитирования сохраните точный коммит; общий доступ не означает назначения лицензии на повторное использование.

[Reader routes / Маршруты читателей](READING_GUIDE.md) · [Research guide / Путеводитель](README.md) · [Change history / История](../CHANGELOG.md)
