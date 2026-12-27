# Deployment Regulatory / Compliance Baseline

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «Deployment Regulatory / Compliance Baseline»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: универсальная архитектурная схема для сопоставления конкретного deployment с применимыми требованиями. Это не юридическая консультация и не универсальное заявление о compliance.

## Зачем нужен этот файл

PALPATINE — техническая архитектура. Конкретные требования меняются в зависимости от:

- юрисдикции;
- типа организации;
- категорий данных;
- privacy / personal-data режима;
- критичности инфраструктуры;
- требований к data residency;
- классификации информации;
- отраслевого регулирования;
- требований к cryptography, audit, incident response и certification.

Поэтому каноническая архитектура **не должна вшивать одну страну или один правовой режим**. Вместо этого она предоставляет control points и контракт `DeploymentComplianceManifest`.

## Универсальные архитектурные области соответствия

### 1. Information security

Deployment должен определить требования к confidentiality, integrity, availability, identity, authorization, auditability и continuous control.

Архитектурные следствия:
- категории данных и access regime являются явными metadata;
- security controls находятся вне LLM;
- enforcement points проверяемы независимо;
- privileged operations имеют отдельную политику.

### 2. Privacy / personal data

При обработке персональных или чувствительных данных deployment определяет legal basis, purpose, minimization, retention, correction/deletion, residency и допустимые egress paths.

Архитектурные следствия:
- property-level classification;
- purpose binding;
- data-minimized `ContextSnapshot`;
- отдельный model-egress policy;
- corrections/deletions сохраняют обязательный audit/lineage без продолжения запрещённой обработки.

### 3. Critical infrastructure / safety-relevant operation

Для критичных процессов внешняя LLM не должна быть обязательной зависимостью safety/control path.

Архитектурные следствия:
- deterministic/no-LLM degraded mode;
- explicit action preconditions;
- manual operation path;
- independent incident telemetry;
- restore из known-good artifacts;
- advisory/read-only профиль до доказанной action safety.

### 4. Classified / highly restricted information

Классифицированные данные требуют отдельного deployment-профиля с явно разрешёнными инфраструктурой, telemetry, update и model paths.

Архитектурные следствия:
- no implicit external model egress;
- no implicit bridge между trust zones;
- classification не понижается моделью;
- supply-chain/update path контролируется отдельно;
- публичная архитектура не притворяется accreditation guide для конкретной классифицированной среды.

### 5. Data residency / sovereignty

Если deployment требует контролируемого размещения данных или независимости от внешнего SaaS, каноническое состояние, identity, audit и recovery должны иметь переносимый/self-controlled вариант.

Архитектурные следствия:
- provider-neutral interfaces;
- export/migration tests;
- documented storage formats;
- no unique vendor feature как единственное представление memory, policy или lineage.

### 6. Incident response

SecurityEvent и incident lifecycle существуют отдельно от обычного Agent Trace.

Deployment определяет:
- detection/triage/containment/recovery process;
- incident evidence retention;
- escalation/notification requirements;
- интеграции с ответственными SOC/process owners;
- сроки и формат отчётности, если они требуются применимым режимом.

### 7. Supply chain and artifact trust

Deployment может требовать:
- SBOM;
- dependency locking;
- signed artifacts;
- provenance/attestation;
- controlled release channel;
- offline/isolated update path;
- independently verifiable build process.

PALPATINE должен поддерживать эти требования без изменения верхних semantic contracts.

### 8. Human accountability

Для high-impact решений deployment определяет, какие действия могут быть `AUTO`, `REVIEW_REQUIRED`, `HUMAN_ONLY` или `PROHIBITED`.

Модель не является юридическим или организационным владельцем полномочий сама по себе.

## DeploymentComplianceManifest

Каждый реальный deployment формирует отдельный manifest до production approval.

Минимальные концептуальные поля:

```text
deployment_id
owner
system_purpose
jurisdiction_profile
information_categories
privacy_profile
criticality_profile
classification_profile
trust_zones
external_model_policy
data_residency_requirements
required_security_controls
cryptography_requirements
incident_response_profile
assessment_or_certification_requirements
exceptions
compensating_controls
responsible_owners
last_reviewed_at
```

## Правило репозитория

Compliance относится к **конкретному deployment**, а не к репозиторию в абстракции.

PALPATINE обязан быть достаточно конфигурируемым, чтобы поддерживать более строгие профили без ослабления canonical semantics. При этом репозиторий не должен содержать скрытую привязку к конкретной стране и не должен заявлять универсальную сертификацию.
