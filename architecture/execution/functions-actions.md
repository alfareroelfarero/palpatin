# Functions и протокол управляемых действий

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Functions и протокол управляемых действий» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая архитектурная спецификация; implementation-blocking.

## Разделение

- `Function` — типизированное вычисление с declared inputs/outputs и без скрытых внешних side effects.
- `Action` — управляемое намерение изменить canonical state или внешний мир.
- `ActionIntent` — immutable committed record того, что именно разрешено попытаться.
- `EffectAttempt` — конкретная попытка выполнить внешний effect.
- `EffectReceipt` — проверяемое свидетельство подтверждённого результата.

`Function result != canonical mutation`

`model output != ActionIntent`

`timeout != failure`

## Почему commit-before-effect недостаточен

Наивная схема `DB COMMIT -> external effect -> hope` создаёт две опасности: canonical state может объявить effect до его фактического выполнения, а timeout может вызвать blind retry и дублирование необратимого действия.

PALPATINE сначала коммитит immutable intent и authorization context, затем отдельно исполняет, подтверждает или reconciles effect.

## Протокол

1. `ActionProposal` создаётся человеком, приложением, Workflow, Automation или Agent Runtime.
2. Runtime нормализует payload, targets и preconditions; вычисляет `normalized_action_hash`.
3. Выполняются schema, purpose, classification, actor/agent/delegation и policy checks.
4. Action входит в `AUTH_PENDING`; если policy требует independent review, он переходит в `REVIEW_PENDING` без права dispatch.
5. После сбора обязательных reviews создаётся короткоживущий `AuthorizationSnapshot`; переход в `AUTHORIZED` всегда выполняет fresh revalidation.
6. Перед consequential commit повторно проверяются actor authentication, delegation/revocation epochs, policy/purpose, classification, target versions, approval digest, branch head, WorldReadFence, budget reservation, expiry и action hash.
7. В одной canonical transaction фиксируются `ActionIntent`, reservation/idempotency record и outbox.
8. Dispatcher создаёт `EffectAttempt` и обращается к pinned endpoint/tool version.
9. Authoritative receipt переводит effect в confirmed или failed. Timeout/ambiguous response переводит в `EFFECT_UNKNOWN`.
10. Reconciler опрашивает endpoint, external ledger или независимый observation path.
11. `COMPLETED` возможен только после принятого конечного статуса и соответствующего canonical-state transition.

## `AuthorizationSnapshot`

Snapshot связывает:

- actor identity и authentication state;
- agent/application/automation version;
- delegation chain и revocation epochs;
- normalized action hash;
- target IDs и versions;
- tool/endpoint definition + digest;
- exact WorldBranch head и coherent WorldReadFence;
- policy version и decision;
- purpose и classification;
- human approval refs + approved digest;
- budget reservation;
- issued_at и expiry.

Snapshot не является вечным capability token. Изменение payload, target, policy, identity, delegation, tool schema или expiry требует новой authorization.

## Состояния Action

`PROPOSED -> VALIDATED -> AUTH_PENDING`

Далее authorization path:

- без review obligation: `AUTH_PENDING -> AUTHORIZED`;
- с review obligation: `AUTH_PENDING -> REVIEW_PENDING -> AUTHORIZED`;
- denial, stale material input или отмена до intent: `REJECTED | CONFLICT | CANCELLED`.

После fresh authorization: `AUTHORIZED -> INTENT_COMMITTED -> DISPATCHING`.

Далее:

- `EFFECT_CONFIRMED -> COMPLETED`;
- `EFFECT_FAILED -> COMPLETED` только при authoritative negative receipt и принятой failure policy;
- `EFFECT_UNKNOWN -> RECONCILING -> EFFECT_CONFIRMED | EFFECT_FAILED | EFFECT_UNKNOWN`;
- `EFFECT_CONFIRMED -> COMPENSATING -> COMPLETED | COMPENSATION_FAILED`, когда recovery policy требует компенсацию до terminal completion; фактическая compensation исполняется отдельным связанным Action.

Дополнительные terminal states до intent commit: `REJECTED`, `CONFLICT`, `CANCELLED`.

После `INTENT_COMMITTED` cancellation означает stop request, а не доказательство отсутствия effect.

## Идемпотентность и retry

Retry разрешён, если доказано одно из условий:

1. endpoint гарантирует идемпотентность для того же externally visible key;
2. reconciliation доказал отсутствие effect;
3. повтор является отдельным осознанным Action с human/policy acceptance duplicate risk.

Новый attempt никогда не переписывает предыдущий. Idempotency scope включает action definition version, normalized hash, target и business-effect key.

**Review candidate UO-017:** the Action contract distinguishes the stable caller-key namespace from the bound semantic fingerprint. A changed fingerprint must not silently escape collision detection simply by forming a different composite key. Version/target/business-effect namespaces and retention/tombstone/reconciliation windows require explicit compatibility and authority review. See [Action contract](../../specs/execution/action.md).

## Внутренняя canonical mutation

Если Action изменяет только state одного canonical owner, `ActionIntent` и mutation могут быть атомарны в одной transaction. Состояние `EFFECT_CONFIRMED` тогда подтверждается commit receipt владельца. Cross-owner или external operation не притворяется атомарной.

## Compensation

Compensation является новым governed Action со своими authorization, preconditions и receipt. Она не стирает исходный effect и не обещает семантическую обратимость там, где её нет.

## Human symmetry

Человек и агент используют одну Action grammar. Human approval показывает normalized effect, target versions, risk, uncertainty, idempotency/compensation и текущий authorization scope, а не только prose summary модели.

## События

`ActionProposed`, `ActionValidated`, `AuthorizationRequested`, `ReviewRequested`, `ReviewRecorded`, `ActionAuthorized`, `ActionIntentCommitted`, `EffectAttemptStarted`, `EffectConfirmed`, `EffectFailed`, `action.effect_unknown`, `ActionReconciling`, `CompensationRequested`, `CompensationFailed`, `ActionCompleted`.

## Проверка

Обязателен crash test на каждой границе; stale approval/policy/target; duplicate dispatch; timeout после реального effect; endpoint idempotency lie; tool schema rug-pull; revoked delegation; parallel budget race; compensation failure; reconciler outage; forged receipt; internal commit conflict; cross-zone partition.
