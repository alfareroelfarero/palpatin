# Developer, Application и Product planes

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Developer, Application и Product planes» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация.
Document role: **N2** within developer/application/package scope.

## 1. Developer Plane

PALPATINE является платформой, а не единственным приложением. Один `Canonical Type System` описывает domain types, Ontology, APIs, events, Actions, tools и policy-relevant fields.

Из него производятся:

- `Schema Compiler` output;
- OpenAPI/AsyncAPI-подобные описания;
- typed Python/TypeScript clients;
- Agent SDK и Action Client;
- Subscription API;
- MCP/tool adapters;
- validation schemas;
- Local Emulator fixtures;
- Test Harness cases;
- CLI command contracts.

Generated artifact содержит type-system version, generator version, digest, compatibility range и provenance. Ручная копия схемы не становится второй canonical schema.

### Developer contracts

- `TypedClient` — query/mutation/action/subscription с preservation of IDs, versions, time и policy context.
- `AgentSDK` — сессии, ContextSnapshot, capabilities и proposal APIs без прямого canonical write.
- `ActionClient` — explicit intent, idempotency, effect status и reconciliation.
- `LocalEmulator` — детерминированный semantic emulator для contracts/state machines; не заявляет production equivalence.
- `TestHarness` — запускает verification cases и сохраняет evidence manifest.
- `CLI` — тот же authorization path, что UI/agent; local shell не создаёт обход.
- `ExternalAppAuth` — OAuth/service identity/capability grants с purpose, scope, expiry и revocation.

## 2. Application Plane

`ApplicationDefinition` связывает:

- Ontology/schema compatibility range;
- разрешённые object/property scopes;
- Views, Queries и Subscriptions;
- Actions, Workflows и Automations;
- Agent capabilities и Model egress profile;
- permissions/purpose;
- UI contracts и disclosure rules;
- budget и audit requirements.

`ApplicationRuntime` исполняет определение под runtime identity. Приложение не может расширить права пользователя/агента и не хранит самостоятельную копию canonical permissions.

Operator UI обязан различать: observation/inference, current/stale, authoritative/unverified, recommendation/action, simulated/observed, linguistic confidence/measured calibration, effect confirmed/`EFFECT_UNKNOWN`.

## 3. Product / Package Plane

`SolutionPackage` — подписанный переиспользуемый bundle definitions, а не snapshot полномочий или пользовательских данных. Он может включать schema extensions, views, queries, functions, Action definitions, Workflows, Automations, ApplicationDefinitions, procedures, verification fixtures и documentation.

Объекты:

- `SolutionPackage`
- `PackageVersion`
- `PackageDependency`
- `CompatibilityManifest`
- `Installation`
- `ReleaseChannel`
- `CustomizationOverlay`
- `MigrationPlan`

Package installation проходит signature/provenance, dependency resolution, compatibility, permission diff, migration/rollback, threat/verification и policy review. Package не может включать credentials, implicit grants или auto-enable external Actions.

CustomizationOverlay ссылается на immutable base package version. Upgrade выполняет three-way semantic merge `old base / local overlay / new base`; конфликт не разрешается silent overwrite.

## 4. Версионирование и совместимость

Compatibility оценивается отдельно по:

- type/schema;
- API/event;
- Ontology semantics;
- Action effects;
- policy requirements;
- workflow/automation state;
- storage/migration;
- runtime capabilities.

SemVer может использоваться как внешний label, но не заменяет machine-readable `CompatibilityManifest`.

## 5. Внешние приложения

External app получает stable app identity, redirect/origin binding, scopes, purpose, tenant/zone, capability grants, rate/budget и token expiry. Tokens краткоживущие и audience-bound. App metadata и tool descriptions считаются untrusted supply-chain input до validation.

## 6. Supply-chain boundary

Compiler, generator, SDK, package, container и plugin/tool adapter имеют immutable digest, publisher identity, provenance, SBOM/lock manifest где применимо и revocation status. Runtime не загружает mutable package/tag по имени без digest resolution.

## 7. Проверка

Обязательны: generated schema drift; old client compatibility; property/time metadata loss; CLI authorization bypass; external-app token replay; package dependency confusion; publisher revocation; malicious migration; overlay conflict; package rollback; Action auto-enable attempt; application cross-scope query; UI mislabeling simulated/`EFFECT_UNKNOWN` states.
