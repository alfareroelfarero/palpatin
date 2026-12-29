# Политика безопасности PALPATINE

## Reporting / Как сообщить о проблеме

For exposed private data or a flaw in a repository tool, contact the owner privately through a verified channel. An official private reporting address has not been designated. If no private channel is available, request a contact without including sensitive details. Never paste credentials, personal data or exploit details into a public issue.

Если обнаружены персональные данные или ошибка в утилите, свяжитесь с владельцем по проверенному личному каналу. Специальный адрес для таких сообщений пока не указан. Если личной связи нет, запросите способ связи без раскрытия подробностей. Не публикуйте ключи, персональные данные или детали эксплуатации.

For an ordinary research correction, see [Contributing](CONTRIBUTING.md). This repository contains research files and local simulations. Do not probe third-party systems.

Для обычных исправлений исследования используйте [правила внесения изменений](CONTRIBUTING.md). Приведённые ниже требования описывают проект будущей системы. Их выполнение в промышленной среде не проверялось.

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт security-документа

| Поле | Норма |
|---|---|
| Роль | Repository security policy и disclosure boundary; runtime threat semantics принадлежат canonical security owners |
| Статус | PRE-IMPLEMENTATION POLICY; security qualification pending |
| Что / зачем | Определяет reporting, repository hygiene и release blockers, чтобы архитектурные claims не выдавались за доказанную безопасность. |
| Как | Threat Model, IAM, privacy, Action, supply-chain, audit/recovery и Verification Matrix являются обязательными ссылочными нормами. |
| Остаточный риск | Private reporting channel, signed releases, SBOM/provenance, drills и independent assessment ещё не реализованы. Stage 12 adds a local public-candidate pattern scan only, not a production security control or comprehensive secret discovery. |

PALPATINE находится на стадии **implementation-ready architecture, pre-implementation**. Репозиторий не содержит deployable production service. Security properties ниже являются обязательными контрактами будущей реализации, а не доказательством их фактического выполнения.

## Сообщение об уязвимости

Не публикуйте эксплуатационные детали, credentials или чувствительные данные в публичном issue. До появления формального private reporting channel сообщите владельцу репозитория через приватный канал GitHub и укажите затронутый contract/component, attack preconditions, impact, воспроизводимость и безопасный минимальный artifact. Отсутствие подтверждённого private channel является release blocker для любого deployable artifact.

## Обязательные security properties

- явная user/service/workload identity и least privilege;
- server-side PDP/PEP, независимые от prompt и model refusal;
- purpose-bound data use, minimization, export и deletion evidence;
- authorized sources, immutable provenance и hostile-ingestion isolation;
- taint-preserving ContextSnapshot и model/tool egress control;
- secret isolation: никакого ambient или prompt-visible secret access;
- digest-pinned tools, artifacts, models и deployment manifests;
- fresh authorization, immutable Action intent и EFFECT_UNKNOWN reconciliation;
- atomic hierarchical budgets, cancellation и loop/fan-out ceilings;
- independent tamper-evident consequential audit;
- evaluation firewall для memory/procedure/evolution;
- signed backup generations, isolated restore и external Actions last;
- independent Emergency Control ниже agent layer;
- отдельные identities/process boundaries в action-capable compact profile и отдельные security domains в high-assurance profile.

## Основные документы

- [Threat Model](architecture/assurance/threat-model.md)
- [IAM and Zero Trust](architecture/control/iam-zero-trust.md)
- [Privacy and Abuse Controls](architecture/assurance/privacy-abuse-controls.md)
- [Tool and Capability Plane](architecture/intelligence/tool-capability-plane.md)
- [Functions and Actions](architecture/execution/functions-actions.md)
- [Memory and Learning Security](architecture/assurance/memory-learning-security.md)
- [Audit and Recovery Integrity](architecture/assurance/audit-recovery-integrity.md)
- [Supply-chain Artifacts](architecture/control/supply-chain-artifacts.md)
- [Verification Matrix](architecture/assurance/verification-matrix.md)

## Repository safety

Запрещено commit-ить credentials, tokens, private keys, live production identifiers, unauthorized/private/classified datasets, real secrets в examples или artifacts неизвестного происхождения. Исследования и fixtures используют только lawful material или данные, на обработку которых contributor имеет полномочия.

## Release blockers

До публикации deployable artifact обязательны private vulnerability reporting channel, automated secret scanning, dependency/SBOM and provenance controls, signed releases, protected review workflow, executable adversarial/fault tests и подтверждённые incident/recovery runbooks. Certification или production security не заявляются без deployment-specific independent evidence.
