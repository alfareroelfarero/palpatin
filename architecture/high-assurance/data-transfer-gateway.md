# High-Assurance Data Transfer Gateway

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «High-Assurance Data Transfer Gateway»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: обязательная enforcement boundary для cross-zone/domain exchange.
Document role: **O1**; semantic owner transfer/federation scope разделён между этим документом и [Authority Federation](authority-federation.md) согласно Document Authority Model.

## Что и зачем

Gateway является единственным путём переноса разрешённых data/evidence packages между trust zones или автономными deployments. Он нужен, чтобы физическая достижимость другой зоны не превращалась в implicit database join, authority inheritance или model-egress обход.

## Как

Путь:

request → identity/purpose/authority → classify/minimize → schema/ontology map → review if required → content scan/taint → package/sign/sequence → transmit → verify/deduplicate/quarantine → local import as Evidence/data product → receipt/lineage.

Запрещены implicit cross-zone database join, automatic classification downgrade через summary/embedding, truth promotion, credential/authority transfer, mutable unsigned packages и model egress как обход gateway.

Correction/revocation создаёт новый signed package, связанный с exact prior package. Receiver не стирает history и выполняет local impact/rematerialization.

Gateway availability не является обязательной для local operation. Queued transfer имеет expiry, budget и reconciliation semantics.

Подробные контракты: [specs/control/federation.md](../../specs/control/federation.md).
