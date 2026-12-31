# Tool и Capability Plane

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Tool и Capability Plane» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: каноническая security-critical архитектура.

## Принцип

Agent получает typed capability, а не process/network/filesystem authority. Capability advertisement не равна trust, authorization или quality.

## Registry и pinning

ToolManifest адресуется как tool_id@version#digest и содержит publisher/signature, immutable input/output schemas, endpoint digest/allowlist, side-effect class, sandbox profile, NetworkPolicy, filesystem mounts, SecretBindings, resource limits, timeout/cancellation/idempotency и provenance behavior.

Session, ContextSnapshot, ToolCall и ActionIntent pins exact manifest digest. Изменение schema/endpoint/publisher требует новой version, validation и authorization. Name resolution не может shadow approved tool.

## Discovery

Deterministic filtering по compatible schema, permissions, purpose, side-effect class, classification/zone, sandbox availability, cost/latency и health предшествует semantic ranking. Retrieved/malicious tool descriptions не могут изменить permissions.

## Mediator

Путь: resolve pinned manifest → verify publisher/digest/revocation/attestation → validate arguments → IAM/PDP/obligations → atomic budget reservation → issue narrowed RuntimeIdentity/SecretLease → execute in sandbox → validate bounded output → propagate ContentEnvelope/taint → DLP/redact → ToolResult/ToolArtifact → trace/audit/usage settlement.

## Containment

Untrusted parsers/tools/code работают отдельной identity и process/sandbox boundary. Default-deny network; redirects/DNS resolve проверяются повторно; cloud metadata/local addresses blocked. Host filesystem, env, socket, secret и canonical DB недоступны без exact binding. Output size/type/cardinality/time limits предотвращают covert/DoS channels.

## Side effects

READ_ONLY/PURE tool возвращает ToolResult/ToolArtifact. Он становится domain Observation только через отдельный Evidence-linked extraction/promotion transition владельца Observation Ledger. Любая canonical/external mutation проходит Action protocol. Side-effecting remote tool timeout создаёт EFFECT_UNKNOWN, не FAILED.

## Remote agents

Agent-as-tool использует CapabilityCard + local CapabilityAttestation + narrowed Delegation. RemoteArtifact untrusted. Onward delegation запрещена без explicit scope; cancellation/timeout допускают unknown remote state.

## Проверка

Tool shadowing, rug-pull after discovery, schema mutation, publisher/key revocation, artifact substitution, SSRF/DNS rebinding/redirect/cloud metadata, RCE, filesystem/network/secret escape, oversized output, prompt injection in description/output, duplicate effect, cancellation ambiguity и compromised remote agent.
