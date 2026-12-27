# PALPATINE High-Assurance / Sovereign Deployment Profile

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «PALPATINE High-Assurance / Sovereign Deployment Profile»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: обязательный архитектурный overlay для развёртываний с повышенными требованиями к изоляции, критичности, регулируемости, автономности, устойчивости или контролю данных.

Этот каталог **не меняет** базовую логическую архитектуру PALPATINE. Он добавляет дополнительные требования к trust boundaries, sovereignty, resilience, governance, assurance и восстановлению для сред, где ошибка, утечка или потеря внешнего провайдера могут иметь высокий ущерб.

## Главный принцип

PALPATINE в high-assurance профиле — не один всевидящий агент и не одна универсальная база. Это федерация явно ограниченных trust zones, работающих поверх типизированных, версионированных и атрибутируемых данных.

Знание может федеративно объединяться. Полномочия — нет.

## Обязательные документы

- [Architecture readiness](../assurance/architecture-readiness.md) — критерии независимой междисциплинарной проверки и допуска;
- `deployment-zones.md` — trust zones, model-egress policy, data-sovereignty boundaries и правила межзонового обмена;
- `assurance-gates.md` — release, red-team, resilience, accountability и acceptance gates;
- `regulatory-baseline.md` — юрисдикционно нейтральная схема сопоставления архитектуры с требованиями конкретного deployment.

## Жёсткие инварианты

1. Чувствительные или классифицированные данные не передаются внешнему model provider без явного разрешения конкретного deployment-профиля.
2. Ни модель, ни агент, ни оператор не получают универсальный доступ только потому, что технически способны обработать данные.
3. Высокорисковые решения и необратимые действия не становятся автоматическими лишь на основании generative output.
4. Платформа сохраняет полезный режим работы при недоступности всех внешних model providers.
5. Canonical state, identity, audit, signing roots, deployment manifests и recovery data должны иметь контролируемый deployment-владельцем вариант размещения.
6. Любое межзоновое перемещение данных является явной governed operation, а не неявным database join.
7. Policy enforcement, safety controls и audit находятся вне prompts и вне доверия к model provider.
8. Компрометация model provider не должна означать компрометацию canonical state или action authority.
9. Компрометация connector не может переписать исторические Evidence и lineage.
10. Система должна поддерживать controlled shutdown, isolation, degraded mode и recovery без уничтожения audit history.

## Compliance boundary

PALPATINE не содержит жёстко зашитой юрисдикции. Конкретный deployment обязан отдельно определить применимые правовые, отраслевые, privacy, critical-infrastructure, cryptographic, data-residency и certification requirements через `DeploymentComplianceManifest`.

Репозиторий описывает архитектурные control points и не заявляет универсальную сертификацию или соответствие какому-либо режиму по умолчанию.
