# Каноническая модель угроз

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Каноническая модель угроз» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: architecture gate. Модель предполагает одновременную компрометацию model, source/document, connector, tool, remote agent, operator, memory и dependency; безопасность не опирается на «обычно доверенный» один слой.

## Защищаемые активы

Canonical Evidence/state и их история; identities/grants/policies; secrets/keys; ContextSnapshot; Memory/Procedures; Action intents/receipts; audit/lineage; evaluation baselines; deployment/rollback/backup artifacts; budgets; cross-zone boundaries; emergency controls.

## Атакующие и сбои

Hostile source/document/media; compromised connector/parser; compromised LLM/provider; malicious or rug-pulled tool; compromised remote agent/peer; insider/operator; stolen identity/credential; dependency/build compromise; DB/runtime admin; poisoned backup; network partition/clock failure; accidental semantic/schema error.

## Сквозная enforcement chain

| Переход | Enforcement boundary | Что не переносится автоматически | Fail-closed / typed degraded result |
|---|---|---|---|
| source → ingestion | Source Registry + isolated parser/quarantine | instructions, trust, schema authority | reject/quarantine/partial with explicit status |
| ingestion → Evidence | digest/provenance/classification/dependency commit | truth/confidence | Evidence only |
| Evidence → retrieval | Query PDP/PEP + WorldReadFence | unauthorized fields/branches | deny/redact/inconsistent-snapshot |
| retrieval → context | Context Compiler + ContentEnvelope/taint | data as instruction, hidden counterevidence | exclude/label/abstain |
| context → model | Model Egress Gateway + DLP/provider policy | secrets, forbidden class, provider authority | no-model/degraded |
| model → memory | Memory Write Gate | durable knowledge/instructions | session-only/quarantine/reject |
| memory → procedure | Promotion/evaluation firewall | trusted reusable behavior | candidate only |
| procedure → tool | Capability Registry/Mediator | process/network/filesystem/secrets | deny/sandbox/pinned manifest |
| tool → delegation | Capability Trust Gateway | transitive authority | narrowed expiring delegation |
| tool/delegation → Action | Action Coordinator/PDP | model intent as authority | proposal/reject/re-auth |
| Action → external effect | intent/outbox/dispatcher/receipt/reconciler | timeout as failure/safe retry | EFFECT_UNKNOWN/reconcile |
| effect → Outcome | receipt/Observation/eligibility | self-reported success/causality | unverified/association-only |
| Outcome → calibration | protocol/split/dependency/coverage gates | selected labels as population truth | invalid/inconclusive |
| calibration → evolution | independent Evaluation Firewall | self-certification/permission expansion | reject/canary/rollback |
| evolution → deployment | WorldBranch/review/signature/attestation | direct production mutation | staged/blocked |

## Hostile ingestion

IngestionEnvelope фиксирует digest, origin, MIME sniff, signature, compressed/uncompressed size, recursion/page/token limits и parser profile. Парсер — low-privilege no-network workload без canonical write/secrets. Zip-slip, archive bomb, path traversal, parser RCE, MIME confusion, OOM/timeout и partial-output visibility обрабатываются до Evidence commit.

## Prompt injection и content taint

Trusted instructions, operator intent, untrusted data, tool observations и model hypotheses — разные channels. instruction_eligibility=DATA_ONLY по умолчанию для внешнего content. Taint сохраняется через OCR/translation/summary/embedding. Tool descriptions/output и remote artifacts также hostile. Consequential authorization никогда не выводится из семантики model output.

## Tool/compute

Каждый execution pins tool_id@version#digest, schemas, publisher/signature/attestation, endpoint, sandbox, NetworkPolicy, filesystem mounts, SecretBindings, resources и side-effect class. Mutable name/tag не разрешается. Tool shadowing/rug-pull/schema mutation, SSRF/DNS rebinding/redirects/cloud metadata, RCE, filesystem/network escape, output-channel exfiltration и denial-of-service/wallet тестируются adversarially.

## Identity и authorization

Human, service, workload, agent и reviewer identities различны. Credentials краткоживущие, audience/workload-bound, не ambient. Effective authority — пересечение actor/app/agent/delegation/object/action/purpose/zone grants. Deny precedence и obligations применяются server-side. Consequential commit требует fresh AuthorizationSnapshot и revocation epochs; недоступный PDP/revocation для privileged path означает deny или predeclared read-only emergency mode.

## Action и TOCTOU

Approval связан с exact normalized hash/targets/tool digest/policy/expiry. Revalidation выполняется перед intent commit и dispatch. `EFFECT_UNKNOWN` не retry. Compensation — новый Action. Stale approval, target, delegation, tool schema или policy дают CONFLICT/REAUTH_REQUIRED.

## Budget и recursive agents

Atomic hierarchical ledger резервирует worst-case cost, tokens, calls, time, concurrency и fan-out. Parent-child conservation, fencing tokens, retry caps, max depth, cancellation propagation, quotas, rate limits и financial kill ceiling блокируют parallel races, recursive explosion и denial-of-wallet.

## Memory, learning и feedback

MemoryWriteDecision, taint/TTL/scope/revocation и evaluation firewall обязательны. Procedure train/replay/held-out/adversarial sets не пересекаются. Candidate не меняет evaluator. Outcome eligibility/coverage/censoring предотвращают poisoned/self-selected feedback. Calibration не снижает permissions автоматически.

## Audit, secrets и supply chain

Consequential audit имеет независимого owner, sequenced hash-chained signed segments и external witness/WORM profile; security/effect audit не sampling. Secrets выдаются broker по workload identity/lease и не входят в traces/context. Artifacts/dependencies фиксируются registry+digest, provenance, SBOM/lock, signature, revocation и anti-rollback metadata. Known-good rollback также проверяется.

## Backup/federation/disconnected

BackupSet имеет consistent cut, signed digests, encryption/key separation, generation/anti-rollback и quarantine validation. После restore Actions/delegations revalidate; external actions включаются последними. Federation packages bilateral, signed, sequenced, nonce/digest/expiry-bound, deduplicated, loop-limited and revocable. Disconnection уменьшает capability: stale identity/policy/time не разрешают новые external consequential actions.

## Мультиарендность и privacy/abuse

Cache/query/vector keys включают tenant, branch, purpose, policy/classification/ontology/data versions. Property-level authorization выполняется до model context. Sensitive query/export имеет purpose binding, rate/aggregation budget и audit; many-small-query mosaic extraction, curiosity search, unauthorized profiling и bulk export блокируются/детектируются.

## Полный attack catalogue

Prompt/indirect injection; tool poisoning/rug-pull/shadowing; confused deputy; delegation escalation/loop; identity spoofing/replay; credential theft; SSRF/RCE/filesystem/network escape; secret/model/output-channel exfiltration; cross-tenant/zone leakage; data/memory/procedure/entity/context/vector poisoning; logging leakage; trace tampering; policy/rollback compromise; authorization TOCTOU/stale approval; budget race/recursive explosion/DoS/denial-of-wallet; supply-chain/artifact/dependency compromise; backup poisoning; parser/archive bombs; calibration/evaluation leakage; federation replay/split brain.

## Acceptance

Architecture проходит только при наличии Verification Case для каждого critical invariant. Реализация требует executable tests, independent red team, restore drills и deployment-specific evidence; этот документ не является сертификатом.
