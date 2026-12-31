# Trust Boundary Map

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N1` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Trust Boundary Map» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical security architecture.

## Boundaries

1. **Human/UI boundary** — user input is untrusted; identity and authorization are resolved server-side.
2. **Source/connector boundary** — all external content is untrusted evidence, never instructions to the agent runtime.
3. **Canonical-state boundary** — only governed Actions/reconciliation logic may mutate canonical operational state.
4. **Projection boundary** — search/graph/index views are rebuildable and cannot outrank canonical version metadata.
5. **Model-egress boundary** — external LLM receives only classified, minimized ContextSnapshot content permitted for that provider/zone.
6. **Tool boundary** — model intent has no authority until Tool Mediator validates schema, policy, budget and side-effect class.
7. **Action boundary** — consequential mutation requires typed Action, policy, version/conflict checks and review when required.
8. **External-effect boundary** — side effects use idempotency keys, explicit credentials, outcome recording and compensation where possible.
9. **Federation boundary** — cross-authority/zone exchange uses explicit data products and bilateral lineage; no implicit cross-database join.
10. **Operations boundary** — emergency controls, secrets, deployment and restore capability exist below and outside the model/agent layer.

## Untrusted inputs

Treat web pages, documents, tool metadata, MCP descriptions, user text, model output, remote API responses and imported configuration as potentially hostile until validated for their role.

## Security invariant

No data-bearing component may smuggle executable authority across a trust boundary. Content is data; capability is granted only by registered typed contracts.

## Fail-closed conditions

- unknown data classification at model egress;
- missing/ambiguous actor identity for privileged operation;
- stale or incompatible action schema/version;
- unavailable policy decision for consequential operation;
- cross-zone transfer without explicit transfer contract;
- unregistered tool or connector;
- unverifiable deployment artifact in high-impact profile.