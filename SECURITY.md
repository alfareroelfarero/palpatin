# Политика безопасности PALPATINE

## Reporting / Как сообщить о проблеме

For suspected sensitive-data exposure or a defect in these research tools, use an existing, verified private channel to the repository owner. No official private-reporting address is designated in this edition, and private vulnerability reporting on GitHub has not been verified. If you have no verified private route, request one from the owner **without describing the issue**. Do not include issue details, credentials, personal data or exploit material in public discussion.

Если обнаружена возможная утечка чувствительных данных или ошибка исследовательской утилиты, воспользуйтесь существующим проверенным личным каналом связи с владельцем. В этой редакции специальный адрес не назначен, а возможность приватного сообщения об уязвимости на GitHub не подтверждена. Если проверенного личного канала нет, запросите его у владельца **без описания проблемы**. Не публикуйте детали проблемы, ключи, персональные данные или материалы, позволяющие эксплуатацию.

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

Не публикуйте эксплуатационные детали, credentials или чувствительные данные в публичном issue. Следуйте порядку [выше](#reporting--как-сообщить-о-проблеме): только в существующем проверенном личном канале опишите затронутый contract/component, предпосылки, последствия, воспроизводимость и безопасный минимальный артефакт. Наличие приватного канала GitHub не предполагается. Отсутствие подтверждённого private channel является release blocker для любого deployable artifact.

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
