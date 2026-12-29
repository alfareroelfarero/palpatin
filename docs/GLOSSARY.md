# Glossary / Словарь

The terms below distinguish published concepts, analytical abstractions and independent reference-design vocabulary. A label in this glossary does not prove an undocumented implementation.

Ниже разграничены опубликованные понятия, аналитические абстракции и терминология независимой эталонной архитектуры. Наличие термина в словаре не доказывает существование недокументированной реализации.

## Core terminology / Основные термины

| English | Русский | Meaning and scope (EN) | Значение и границы (RU) |
|---|---|---|---|
| Palantir | Palantir | Company and target ecosystem of the investigation; distinct from PALPATINE. | Компания и исследуемая экосистема; не тождественна PALPATINE. |
| PALPATINE | PALPATINE | Independent research project, not the vendor's product or implementation. | Независимый исследовательский проект, а не продукт или реализация вендора. |
| EWTAR | Реконструкция архитектуры с учётом веса свидетельств и временного контекста | Evidence-Weighted Temporal Architectural Reconstruction: collect, qualify, hypothesize, predict, falsify, revise. Evidence quality, origin and time matter; no implied calibrated probability. | Метод квалификации и сопоставления свидетельств, выдвижения гипотез, прогнозирования, проверки на опровержимость и пересмотра. Учитывает качество, происхождение и время получения свидетельства; не подразумевает калиброванную вероятность. |
| Ontology | Онтология (Ontology) | Published operational modeling concept combining semantic data, logic, actions and security (O-001); not synonymous with a particular physical database. | Опубликованная концепция операционного моделирования, объединяющая семантические данные, логику, действия и безопасность (O-001); не означает конкретную физическую БД. |
| OSv2 / Funnel | OSv2 / Object Data Funnel | Published object indexing concepts; Object Data Funnel orchestrates batch/streaming pipelines (O-002). | Опубликованные понятия индексирования объектов; Object Data Funnel координирует пакетные и потоковые конвейеры (O-002). |
| Highbury | Highbury | Reported backend identity under investigation (C-008). The physical engine remains unknown (U-01); not a confirmed implementation identification. | Упоминаемое обозначение серверного компонента, исследуемое в C-008. Физический движок остаётся неизвестным (U-01); идентификация реализации не подтверждена. |
| AIP / agents | AIP / агенты | Operational AI interfaces; pro-code agent publication, binding, tool configuration and scoped authentication are documented (O-003). Generic memory/routing internals are unresolved. | Операционные ИИ-интерфейсы; документированы публикация программно реализуемого агента, привязка, настройка инструментов и аутентификация с ограниченной областью действия (O-003). Внутренние механизмы универсальной памяти и маршрутизации не установлены. |
| Apollo Hub/Spoke | Apollo Hub/Spoke | Published orchestration relationship involving Plans, execution and reported state (O-004). Exact internal deployment and rollback mechanisms remain unknown. | Опубликованная схема координации с планами Plans, исполнением и отчётами о состоянии (O-004). Точные внутренние механизмы развёртывания и отката неизвестны. |
| Ontology peering | Межконтурная синхронизация Ontology (peering) | Published cross-enrollment object/link synchronization and mapping (O-005), not proof of a local offline merge algorithm. | Опубликованные синхронизация и сопоставление объектов и связей между контурами (enrollments) (O-005); не доказательство алгоритма локального автономного слияния. |
| Resource graph | Граф ресурсов | Our analytical organization of identities and ownership. | Наша аналитическая абстракция идентификаторов и отношений владения. |
| Operational graph | Операционный граф | Our analytical organization of objects, relationships and allowed operations. | Наша аналитическая абстракция объектов, связей и допустимых операций. |
| Dependency graph | Граф зависимостей | Our analytical organization of provenance, builds, lineage and releases. | Наша аналитическая абстракция происхождения, сборок, цепочек преобразования данных и релизов. |
| Execution graph | Граф исполнения | Our analytical organization of queries, decisions, action states and effects. | Наша аналитическая абстракция запросов, решений, состояний действий и эффектов. |
| Version lattice | Решётка версий | Reference abstraction for independently advancing versions; not a claim about a hidden implementation. | Эталонная абстракция независимо изменяющихся версий; не утверждение о скрытой реализации. |
| Observation (O) | Наблюдение (O) | Scoped description of a retrieved public document; public contract only. | Описание полученного публичного документа с указанной областью применимости; только публичный контракт. |
| Claim (C) | Утверждение (C) | Hypothesis or unknown recorded with alternatives and falsifiers in the current claim register. | Гипотеза или неизвестное, зафиксированные в текущем реестре утверждений с альтернативами и условиями опровержения. |
| Unknown (U) | Неизвестное (U) | Question for which available public evidence does not distinguish mechanisms. | Вопрос, по которому имеющиеся публичные свидетельства не позволяют различить механизмы. |
| Reference model (M) | Эталонная модель (M) | Independent mathematical abstraction, method or design contract. | Независимая математическая абстракция, метод или проектный контракт. |
| Falsifier | Условие опровержения | An applicable observation that would contradict a specific hypothesis under its stated scope. | Применимое наблюдение, которое противоречило бы конкретной гипотезе в пределах заявленной области применимости. |
| Oracle | Оракул сравнения | A trusted comparison function inside a bounded experiment; not access to the target system. | Доверенная функция сравнения внутри ограниченного эксперимента; не доступ к исследуемой системе. |
| Bounded replay | Ограниченное воспроизведение | Repeatable finite experiment over explicit domains, not proof of unbounded correctness. | Повторяемый конечный эксперимент на явно заданных областях; не доказательство корректности без ограничений. |

## Epistemic terms / Термины достоверности

| English | Русский | Meaning and scope (EN) | Значение и границы (RU) |
|---|---|---|---|
| Public contract | Публичный контракт | Documented capabilities, interfaces and stated behavior; does not establish hidden implementation. | Документированные возможности, интерфейсы и заявленное поведение; не устанавливает скрытую реализацию. |
| Evidence | Свидетельство | A scoped, provenance-bearing item relevant to a claim. Availability or retrieval alone is not admission or corroboration. | Материал с известным происхождением и областью применимости, относящийся к утверждению. Доступность или получение сами по себе не означают принятия в качестве свидетельства или подтверждения. |
| Source pointer (S) | Указатель источника (S) | Locator of a public source, not a standalone proof of a claim. | Указатель местонахождения публичного источника, не самостоятельное доказательство утверждения. |
| Provenance | Происхождение свидетельства | Trace linking an item to its source, origin, scope and relevant dates. | Трассировка, связывающая материал с источником, происхождением, областью применимости и соответствующими датами. |
| Fact (FACT) | Факт (FACT) | Directly supported, scope-matched assertion about a public artifact; review status is separate. | Утверждение о публичном артефакте, непосредственно подтверждённое в пределах указанной области применимости; статус проверки учитывается отдельно. |
| Indirect evidence (INDIRECT_TRACE) | Косвенное свидетельство (INDIRECT_TRACE) | Public trace consistent with a possible mechanism; compatible alternatives may remain. | Публичный технический след, согласующийся с возможным механизмом; могут оставаться совместимые альтернативы. |
| Logical reconstruction (RECONSTRUCTION) | Логическая реконструкция (RECONSTRUCTION) | Bounded explanation of scoped observations; admission as RECONSTRUCTION under the typed protocol requires declared assumptions and alternatives and surviving discriminating tests. Explanatory adequacy is not implementation proof. | Ограниченное объяснение наблюдений; принятие как RECONSTRUCTION по формальному протоколу требует заявленных допущений и альтернатив и прохождения различающих проверок. Объяснительная способность не доказывает конкретную реализацию. |
| Hypothesis (HYPOTHESIS) | Гипотеза (HYPOTHESIS) | Testable possible mechanism or claim with assumptions, alternatives and conditions for falsification. | Проверяемый возможный механизм или утверждение с допущениями, альтернативами и условиями опровержения. |
| UNKNOWN | Неизвестно (UNKNOWN) | Available evidence does not resolve a question; not false, zero or absent. | Доступные свидетельства не разрешают вопрос; не означает ложности, нуля или отсутствия. |
| Review state | Статус проверки | Distinguishes reviewed and proposed observations; retrieval and an epistemic label do not substitute for review. | Различает проверенные и предложенные наблюдения; получение источника и эпистемическая метка не заменяют проверки. |
| Independent design (OWN_DESIGN) | Независимое проектное решение (OWN_DESIGN) | Our design or abstraction, separate from vendor evidence and results. | Наше проектное решение или абстракция, отдельно от свидетельств о вендоре и результатов экспериментов. |
| Model result (MODEL_RESULT) | Результат модели (MODEL_RESULT) | Result of an independent model or experiment under stated assumptions; not a measurement of vendor internals. | Результат независимой модели или эксперимента при заданных допущениях; не измерение внутренних механизмов вендора. |
| Independent measurement | Независимое измерение | An observed result of a specified experiment on its own target and conditions; no transfer to a different target without additional evidence. | Наблюдаемый результат конкретного эксперимента на его собственном объекте и в его условиях; не переносится на другой объект без дополнительных свидетельств. |
| Historical cutoff | Историческая граница | 2026-08-23 for the historical research scope; live observations dated 2026-12-27 are separate and do not retroactively establish availability. | 2026-08-23 — граница исторической части исследования; актуальные наблюдения от 2026-12-27 отделены и не доказывают доступность материалов задним числом. |

[Observation register](../evidence/observations.json) · [Claim register](../reconstruction/CLAIMS.json) · [Unknowns](../reconstruction/UNKNOWNS.md)

## Case vocabulary / Словарь сценария

| EN | Русский | Boundary (EN) | Граница (RU) |
|---|---|---|---|
| stock on hand | текущий остаток | Synthetic fixture F-001, not a real observation. | Синтетический исходный набор F-001, не реальное наблюдение. |
| expected arrival | ожидаемое поступление | Forecast / estimate, not receipt. | Прогноз / оценка, а не факт поступления. |
| proposal | предложение | Does not grant authority. | Не предоставляет полномочий. |
| simulated review | условное согласование | Local example only. | Только локальный пример; не фактическое разрешение. |
| mock receipt | имитация подтверждения получения (условное получение) | Simulator-generated acknowledgement; not an actual external outcome or action. | Созданное симулятором подтверждение; не реальный внешний результат или действие. |
| unknown | неизвестное | Not false, zero or absent. | Не означает ложности, нуля или отсутствия. |
| own design | собственная архитектура | Not vendor internals. | Не закрытая реализация вендора. |

[Current unified case](reader-paths/scenario.md).
