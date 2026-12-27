# Федерация ограниченных полномочий

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «Федерация ограниченных полномочий»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: canonical high-assurance overlay.

## Принцип

Knowledge может передаваться; authority остаётся локальной и явно делегируемой. Каждый FederationNode владеет local canonical state, keys, policy, connectors и Action authority.

## Bilateral trust

Peer relationship bilateral, versioned, purpose/classification/schema-bound и revocable. Никакого transitive trust. Одинаковый label/identifier из разных nodes не означает identity equality; receiving node выполняет local EntityResolutionDecision.

## Протокол

TransferPackage содержит origin/destination, bilateral relationship ID, sender epoch/sequence, nonce, payload digest, schema/ontology mapping, classification, purpose/use/retention, provenance, created/expiry, correction/supersession chain и signature.

Receiver:

1. проверяет peer/key/revocation/expiry/destination/purpose/classification;
2. блокирует replay по bilateral sequence + package ID/digest;
3. помещает payload в quarantine;
4. проверяет schema/content/taint;
5. импортирует как Evidence/data product, не truth/authority;
6. выдаёт signed FederationReceipt;
7. хранит provenance и correction mapping.

## Loops, partition и reconnect

visited_domain_ids/hop limit предотвращают циклы. Transfer не re-exported автоматически. Partition не создаёт common authority; conflicts coexist. Reconnect выполняет sequence gap detection, resync manifest, correction/revocation replay и explicit conflict resolution.

## Delegated remote Actions

Remote Action требует отдельной narrowed DelegationProof target-domain authority. TransferPackage не содержит credentials/grants. Cancellation acknowledgement может быть lost; remote task/effect остаётся UNKNOWN до reconciliation.

## Disconnected mode

Node использует signed local policy/key/revocation snapshot с freshness ceiling, trusted local clock quality и offline allowlist. При просрочке identity/policy/revocation запрещены новые external consequential Actions. Offline packages, updates и rollback подписаны, anti-rollback versioned и проверяются в quarantine.

## Проверка

Replay, delayed/expired package, sequence gap, loop/double import, compromised peer/key revocation, wrong destination, classification downgrade, schema mismatch, correction/supersession, identical cross-domain names, partition/reconnect conflict, stale CRL/policy/clock и remote cancellation ambiguity.
