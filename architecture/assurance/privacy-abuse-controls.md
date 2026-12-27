# Privacy and Abuse Control Plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Privacy and Abuse Control Plane» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: implementation-blocking control contract.
Document role: **N2 + A1** within purpose/data-use/export/deletion scope.

## Цель

Privacy не сводится к шифрованию. Любое чтение, вычисление, обучение, экспорт и внешнее действие должны быть связаны с допустимой целью, субъектом полномочий, классификацией данных, сроком хранения и проверяемым решением политики.

## Enforcement chain

1. Data Catalog регистрирует классификацию, происхождение, владельца, разрешённые цели, территории/зоны, retention и deletion semantics.
2. Query или job предъявляет ActorContext, PurposeBinding и точный набор запрошенных полей/вычислений.
3. PDP оценивает grant, purpose, consent/legal basis reference, tenant/zone, minimization, aggregation threshold и obligations.
4. Query/Compute PEP применяет field/row policy до materialization и ContextSnapshot.
5. Export/Egress PEP повторно проверяет получателя, формат, объём, mosaic/re-identification risk, watermarking и expiry.
6. Audit Ledger получает решение, policy/data versions, фактически раскрытые поля и export digest без записи запрещённых payloads.
7. Retention/Deletion Controller исполняет policy по canonical stores, projections, caches, vectors, backups и exported-package revocation notices с доказательством охвата.

## Запрещённые сокращения

- Feature entitlement, model output или human approval сами по себе не создают data-use authority.
- Деидентификация не предполагается необратимой; риск повторной идентификации оценивается на конкретном release.
- Удаление canonical row без invalidation projections, caches, embeddings и restore manifests не считается выполненным.
- Sensitive aggregate не публикуется, если малые группы, differencing или несколько запросов позволяют восстановить данные.
- Purpose не расширяется транзитивно через workflow, tool, delegation, package или federation.

## Abuse cases

Контроль обязан покрывать enumeration, bulk scraping, stalking/targeting, discriminatory ranking, credential or secret extraction, prompt-assisted policy bypass, cross-tenant inference, mosaic reconstruction, malicious insider export и repurposing ранее законно собранных данных.

## Управление жизненным циклом

Privacy-impacting schema, source, model, Action, export или federation route требует impact assessment, independent review для high-risk use, canary, revocation/rollback plan и обновления Verification Matrix. Невозможность доказать основание, цель или deletion coverage даёт deny/UNKNOWN, а не разрешение по умолчанию.

## Связанные контракты

- [Data-use contracts](../../specs/control/data-use.md)
- [IAM and zero trust](../control/iam-zero-trust.md)
- [Data lifecycle](../data/data-lifecycle-retention-deletion.md)
- [Threat model](threat-model.md)
- [Verification Matrix](verification-matrix.md)
