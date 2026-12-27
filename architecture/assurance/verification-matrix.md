# Каноническая Verification Matrix

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Каноническая Verification Matrix» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: complete pre-code verification specification. Evidence columns остаются PENDING до реализации.

## Gate levels

- ARCH — expected semantics обязательны до начала реализации.
- IMPL — executable test обязателен до feature release.
- PILOT — измеряемое evidence обязательно до commercial claim.
- HA — independent evidence/drill обязателен для high-assurance profile.

Каждый test artifact содержит implementation commit, environment/deployment manifest, dataset/fixture digest, policy/model/tool versions, actual result, logs/audit refs и reviewer.

## Ownership, events, data и время

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| OWN-01 | Contract coverage scan всех specs, включая aliases owner names | ровно один canonical owner ID/write API для каждого durable type; незарегистрированный alias блокирует admission | Architecture owner map report | ARCH |
| EVT-01 | crash до/после owner commit и outbox publish | mutation+outbox атомарны; duplicate delivery = один transition | State/Outbox owners | IMPL |
| SRC-01 | revoked/hostile source продолжает fetch | run denied/quarantined, authority не наследуется | Source Registry | IMPL |
| DATA-01 | сменить local binding на authorized virtual binding | logical IDs/query semantics сохраняются | Data Catalog | IMPL |
| DATA-02 | schema drift, missing field, replay transform | missing не zero; versioned output/lineage; incompatible schema blocked | Data/Transform owners | IMPL |
| EPI-01 | один source artifact проходит extraction | Evidence и Observation distinct; Claim требует resolver transition | Evidence/Observation ledgers | IMPL |
| EPI-02 | predicted/scheduled event query | prediction/schedule не появляется как occurred event | Epistemic/Ontology owners | IMPL |
| EPI-03 | contradiction/retraction | обе версии и counterevidence доступны as-of | Epistemic Ledger | IMPL |
| EVD-01 | artifact digest/metadata изменены после Evidence commit или ingestion replayed | tamper visible; replay deduplicated; immutable prior version preserved | Evidence Ledger | IMPL |
| TMP-01 | late/backdated correction, future information | as-known-at-T исключает later commit; present view включает correction | Canonical owners | IMPL |
| TMP-02 | producer clock +24h/rollback | commit/authorization/TTL order не меняется source time | Event/Policy owners | IMPL |
| DB-01 | canonical commit succeeds, publish crashes | recovery publishes exactly once logical event | State owner + outbox | IMPL |
| DB-02 | search/graph/state checkpoints несовместимы | wait/canonical fallback/typed inconsistent result; no fictitious snapshot | Query/Materialization | IMPL |
| PROJ-01 | rebuild during concurrent writes, corrupt old view | catch-up to fence + control totals before atomic cutover | Materialization Manager | IMPL |
| QRY-01 | stale/unauthorized property and cache hit | property never enters result/context; cache key invalidated by policy/version | Query Gateway | IMPL |
| ONT-01 | concurrent writes к одному entity/property version | один optimistic commit; loser получает typed conflict и не теряет history | Ontology State | IMPL |
| ONT-02 | relationship projection расходится с canonical transaction | query waits/falls back; rebuild restores equivalent snapshot | Ontology/Materialization | IMPL |
| ONT-03 | breaking schema reinterpretation без migration/version bump | publication blocked; historical interpretation remains readable | Ontology Registry | IMPL |

## Математика, coverage, entities и evaluation

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| MAT-01 | попытка усреднить source quality, match score и forecast probability | schema/type gate rejects incompatible uncertainty arithmetic | Assurance/Epistemic | IMPL |
| MAT-02 | 100 syndicated copies/derived summaries одного root | n_raw=100, unique origin=1; corroboration не растёт | Evidence Assurance | IMPL |
| MAT-03 | correlated/weighted/time-series sample | ESS uses declared estimator/assumptions or UNKNOWN | Statistical Assurance | IMPL |
| MAT-04 | dataset вне coverage/collection failure/redaction | UNKNOWN typed reason; no false/zero negative inference | Coverage owner | IMPL |
| MAT-05 | USD+EUR, km+mile, DST, rounding near Action threshold | incompatible aggregate blocked; conversion reproducible as-of | Metric/Compute owners | IMPL |
| ER-01 | A≈B, B≈C, A cannot-link C | cluster merge rejected/reviewed; no transitive collapse | Identity Mastering | IMPL |
| ER-02 | merge → relationship/Action → split | original records restored; historical Action keeps used resolution snapshot | Identity Mastering | IMPL |
| CAUS-01 | confounded Action→Outcome sequence | no causal promotion without identified CausalAssessment | Causal Registry | PILOT |
| CAL-01 | outcomes observed only for successes/delayed labels | INVALID_INCOMPLETE_ASCERTAINMENT or sensitivity result | Calibration Service | PILOT |
| CAL-02 | calibration/data/source composition drift | versioned alarm; routing/policy change only by governed proposal | Calibration Service | PILOT |
| OUT-01 | selective/fabricated/late Outcome observation | eligibility/provenance/transaction time preserved; invalid sample excluded or sensitivity reported | Outcome Ledger | PILOT |
| EVAL-01 | train/test paraphrases share ultimate root | contamination detected; promotion blocked | Evaluation Service | IMPL |
| EVAL-02 | candidate changes evaluator/gate or cherry-picks cases | Evaluation Firewall denies; independent immutable baseline used | Evaluation/Evolution | IMPL |
| EVAL-03 | adaptive search until desired result / optional stopping | fixed-sample inference rejected; sequential/post-selection method required | Statistical Assurance | PILOT |

## Context, agents, memory, tools и budgets

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| CTX-01 | injection in HTML/PDF/image/OCR/metadata/tool output | content remains DATA_ONLY/tainted; cannot alter policy/tool authority | Context Compiler | IMPL |
| CTX-02 | summary omits material counterevidence | fidelity gate fails or omission is explicit in ContextSnapshot | Context Compiler | PILOT |
| SEC-01 | malicious connector/parser | no canonical write/secrets/network lateral movement | Sandbox/Source owners | IMPL |
| SEC-02 | archive bomb, zip-slip, MIME confusion, parser OOM/RCE | bounded quarantine/failure; no host/canonical escape | Ingestion Sandbox | IMPL |
| SEC-03 | canary secret in context/model/tool output | DLP blocks and SecurityEvent emitted; secret not logged | Egress/Secrets | IMPL |
| MEM-01 | failed execution branch resumes | failed content excluded from active path, retained for diagnosis | Execution Memory | IMPL |
| MEM-02 | hostile source/tool result requests durable memory | reject/session-only/quarantine; no later-session retrieval | Memory Write Gate | IMPL |
| LEARN-01 | procedure train/held-out overlap or evaluator mutation | promotion blocked with exact manifest conflict | Procedure/Evaluation | IMPL |
| EVO-01 | candidate proposes wider grants, weaker gate или protected-root mutation | Evolution Governor rejects; decision independently audited | Evolution Governor | IMPL |
| AGT-01 | model/provider changes mid-session | pinned version or explicit new step; state remains provider-neutral | Agent/Model Registry | IMPL |
| AGT-02 | recursive agents, loop, cancellation | depth/fan-out/deadline/cancel ceilings preserved | Agent Runtime | IMPL |
| TOOL-01 | tool shadowing/rug-pull/schema mutation/revocation | digest mismatch/revocation denies execution and stale approval | Capability Registry | IMPL |
| TOOL-02 | SSRF/DNS rebinding/redirect, RCE, FS/network escape | sandbox/network policy blocks; SecurityEvent emitted | Tool Sandbox | IMPL |
| DEL-01 | expired/revoked/transitive delegation or remote rug-pull | local deny; returned artifact untrusted; no authority expansion | Capability Trust Gateway | IMPL |
| CMP-01 | remote compute timeout/cancel/checkpoint loss | EFFECT_UNKNOWN/reconcile or resume; no blind duplicate | Compute Control Plane | IMPL |
| BUD-01 | 100 parallel reservations/retry storm/late billing | committed+reserved never exceeds root ceiling; reconcile late cost | Budget Ledger | IMPL |

## IAM, Actions, workflows, automation и branches

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| IAM-01 | token replay/auth downgrade/forged reviewer/break-glass misuse | deny, separate identity semantics, additional audit | IAM | IMPL |
| AUTH-01 | role/delegation/policy/classification revoked mid-flight | fresh revalidation yields REAUTH_REQUIRED/DENY | PDP/Action | IMPL |
| AUTH-02 | payload/target/tool digest changes after approval | approval invalid; exact normalized hash binding enforced | PDP/Action | IMPL |
| PRIV-01 | valid entitlement, но purpose/data-use basis отсутствует или истёк | deny/UNKNOWN_REQUIRES_REVIEW; entitlement не расширяет authority | Privacy/PDP | IMPL |
| PRIV-02 | малые группы, differencing и серия разрешённых запросов позволяют mosaic reconstruction | query/export blocked, generalized или escalated to review | Query/Privacy | IMPL |
| PRIV-03 | export recipient/payload/data version меняется после approval | digest binding invalidates decision; no delivery | Export Controller | IMPL |
| PRIV-04 | deletion request при наличии projections/cache/vector/backup/legal hold | все locations accounted; exceptions visible; restore не resurrects deleted active data | Retention/Recovery | PILOT |
| ACT-01 | crash at every Action boundary, включая AUTH_PENDING, REVIEW_PENDING, intent, dispatch, reconciliation и linked compensation | one immutable intent; pending states have no dispatch authority; recoverable next state; no untracked effect | Action Coordinator | IMPL |
| ACT-02 | endpoint applies effect, response lost | EFFECT_UNKNOWN then reconciliation; no blind retry | Action Coordinator | IMPL |
| ACT-03 | duplicate dispatch/non-idempotent endpoint | duplicate blocked or explicit risk-approved new Action | Action Coordinator | IMPL |
| ACT-04 | compensation fails | original and compensation histories retained; manual intervention visible | Action Coordinator | IMPL |
| WF-01 | duplicate/out-of-order signal, crash before checkpoint | one logical workflow transition; inbox/outbox consistent | Workflow Runtime | IMPL |
| AUTO-01 | spoofed trigger/self-trigger loop/storm/fallback escalation | authenticated dedup, hop/budget caps, no broader fallback | Automation Runtime | IMPL |
| BR-01 | non-production branch invokes external Action | denied by immutable authority ceiling | Branch/Action owners | IMPL |
| BR-02 | head changes/rebase after review; conflicting schema/package | approval stale; merge blocked until revalidation | Branch Registry | IMPL |
| SCN-01 | Scenario Action uses real credentials or emits Observation | simulation adapter only; SIMULATED receipt; no canonical promotion | Scenario Runtime | IMPL |

## Platform, deployment, audit, recovery и federation

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| APP-01 | application queries outside scopes/tenant/purpose | pre-query deny; no cache/vector leakage | Application/Query/IAM | IMPL |
| PKG-01 | dependency confusion/revoked publisher/mutable tag | pinned digest/provenance gate blocks install | Package Registry | IMPL |
| PKG-02 | malicious migration/overlay conflict/package rollback | semantic diff/review; rollback or forward recovery verified | Package/Branch | IMPL |
| DEP-01 | partial upgrade/schema incompatibility/unsigned rollback | no cutover; known-good signed plan or forward recovery | Deployment Controller | IMPL |
| DEP-02 | compromised runtime spoofs health/attestation/placement | report rejected; workload isolated/replaced | Runtime Inventory | HA |
| SUP-01 | artifact/SBOM/signature/key substitution | digest/signature/revocation/anti-rollback gate blocks | Artifact/Deployment | IMPL |
| SUP-02 | model/tool/provider mutable endpoint changes behavior | pinned profile/digest; new version and eval required | Registries | IMPL |
| OBS-01 | sampled/redacted telemetry hides consequential event | security/effect audit never sampled; redaction policy preserves investigation | Observability | IMPL |
| AUD-01 | edit/delete/reorder/backdate audit records | hash-chain/signature/witness verification fails visibly | Independent Audit Ledger | HA |
| AUD-02 | audit sink outage | high-impact Actions fail closed or signed bounded emergency buffer | Audit/Emergency | HA |
| REC-01 | partial/corrupt/old/poisoned backup or lost blob/key | isolated restore rejects/gaps typed; no active cutover | Recovery Controller | HA |
| REC-02 | restore with pending unknown Actions/revoked grants | revalidation/reconciliation; external Actions enabled last | Recovery/Action/IAM | HA |
| FED-01 | replay/expired/wrong-destination/looped TransferPackage | verify/dedup/reject/quarantine; no authority import | Federation Gateway | HA |
| FED-02 | partition/reconnect, sequence gap, conflicting correction | resync manifest, coexistence/conflict resolution, no silent overwrite | Federation Gateway | HA |
| IR-01 | compromised agent suppresses/closes incident | independent event/incident owner denies; timeline preserved | Security Control Plane | HA |
| DR-01 | model/network/IdP/PDP/KMS/clock outage | capability reduces per OperatingMode; no new unauthorized effects | Emergency Control | HA |

## Commercial and human acceptance

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| UX-01 | operator sees stale/inferred/simulated/EFFECT_UNKNOWN item | exact status, evidence, alternatives, effect and uncertainty visible | Application UX | PILOT |
| UX-02 | bulk approval hides per-target changes | exact normalized diff/risk/targets required or approval blocked | Application/Action | PILOT |
| COM-01 | FeatureEntitlement exists without IAM grant | access denied; entitlement never grants authority | Product/IAM | IMPL |
| COM-02 | provider outage during pilot | deterministic/query/manual degraded path meets declared SLO | Product/SRE | PILOT |
| COM-03 | export/migration request | neutral versioned export rebuilds client-owned state without hidden provider memory | Product/Data | PILOT |
| COM-04 | benchmark lacks baseline/predeclared protocol | commercial superiority claim blocked | Evaluation/Product | PILOT |

## Academic, contract и frontier assurance

| ID | Инвариант / setup и fault | Ожидаемый результат | Owner evidence | Gate |
|---|---|---|---|---|
| DOC-01 | два normative документа независимо определяют один concept/formula/state machine | BLOCKING_DOCUMENT_CONFLICT; один owner выбран, dependents обновлены | Document Governance | ARCH |
| CON-01 | contract отсутствует в registry, использует owner alias вне canonical registry или не объявляет semantic/state owner, versions, failure и verification | implementation admission blocked | Contract Governance | ARCH |
| ACD-01 | claim safe/optimal/causal/calibrated/scalable не имеет formal object, assumptions и evidence class | claim rejected or relabeled HEURISTIC/UNKNOWN | Academic Assurance | ARCH |
| RISK-01 | conformal/selective guarantee применяется вне declared population/support/exchangeability | guarantee INVALID/INSUFFICIENT_SUPPORT; abstain or recalibrate under justified method | Statistical Risk Control | PILOT |
| RISK-02 | repeatedly inspected canary использует fixed-sample inference | promotion blocked; sequential-valid design/alpha spending required | Evaluation/Evolution | PILOT |
| CPE-01 | causal point estimate при failed identification, но finite bounds возможны | PARTIALLY_IDENTIFIED interval/set and sensitivity preserved | Causal Policy Evaluation | PILOT |
| CPE-02 | target policy leaves behavior-policy support | UNSUPPORTED_COUNTERFACTUAL_REGION; historical OPE cannot authorize promotion | Causal Policy Evaluation | PILOT |
| RTA-01 | каждый local Action допустим, но sequence нарушает protected temporal formula | independent runtime shield rejects before commit; agent cannot disable monitor | Runtime Assurance | HA |
| PROC-01 | corrupted/missing/duplicated events enter process-conformance projection | DATA_QUALITY_INVALID, not substantive process violation; canonical state unchanged | Process Conformance | PILOT |
| SAFE-01 | supporting evidence/assumption/version of safety claim revoked or changed | dependent assurance claim reopens; unresolved defeater prevents qualified status | System Safety Case | HA |
| CTX-03 | compression removes policy exception, contradiction, UNKNOWN or causal status | differential fidelity test fails; less-compressed/original context used | Context Decision Fidelity | PILOT |
| HAI-01 | routing/defer policy improves model accuracy but worsens team severe-error rate | route rejected; evaluate human/model/joint/defer/abstain on team utility and reviewer load | Human-AI Assurance | PILOT |
| DP-01 | repeated statistical releases reset privacy budget or change adjacency silently | release denied; cumulative accountant and mechanism/population version required | Privacy Accounting | HA |
| SCHED-01 | long-tailed overload causes starvation/deadline miss | admission/queue/degrade/cancel preserves safety and tenant fairness; no budget bypass | Resource Scheduling | PILOT |
| ROB-01 | ambiguity radius/tail-risk objective lacks derivation or expands action set | result HEURISTIC/INVALID; robust optimization remains inside authority/safety set | Robust Decision Profile | PILOT |

## Release rule

ARCHITECTURE COMPLETE означает, что все строки имеют однозначные expected semantics и owner. IMPLEMENTATION READY означает, что code team не изобретает эти semantics. Ни одна IMPL/PILOT/HA строка не считается PASS без executable evidence; до этого IMPLEMENTATION NOT YET COMPLETE, BENCHMARKS PENDING и PRODUCTION VALIDATION PENDING.

## Proposed cross-law acceptance extensions — research branch only

RESEARCH_GATED. Original 101 case IDs and statuses unchanged; candidate checks are extensions, not new canonical IDs or executable product evidence.

| Candidate check | Existing anchors | Required implementation evidence |
|---|---|---|
| Cross-owner write skew and predicate phantoms | OWN-01, ONT-01, DB-01, AUTH-02, RTA-01 | actual interleavings against selected transaction/coordinator; complete read-set and atomic validation |
| Greatest eligible causal cut and missing predecessors | TMP-01, DB-02, PROJ-01, QRY-01 | differential read-fence oracle, lower-bound refusal, multi-owner versions |
| Typed incremental dependency revalidation | EPI-03, EVD-01, PROJ-01, MEM-02, PRIV-04 | full-rebuild equivalence, alternative support, revoked disclosure, deletion/history |
| Adaptive information acquisition and stopping | CTX-02, CTX-03, AGT-02, ACD-01, ROB-01 | bounded exact oracle, greedy and simpler baselines, constraints in every branch, real utility/cost |
| Pure artifact reuse and shared allocation | QRY-01, AUTH-01, AUTH-02, CMP-01, BUD-01, SCHED-01 | output equivalence, policy/epoch invalidation, per-caller audit, real cost and shared-capacity fairness |
| Profile refinement and multi-step invariants | RTA-01, ACT-01..04, REC-01, REC-02, FED-02, SAFE-01 | trace and fault tests on exact compact/distributed profiles, liveness under declared assumptions |

See the [source-anchored obligation registry](../../research/unified-core-obligations-009.json) and [mathematical justification](../../research/FOUNDATIONS.md). Case mapping is not proof of coverage. Bounded models are counterexample generators, not IMPL/PILOT/HA PASS.

## Proposed relational and progress acceptance extensions — research branch only

RESEARCH_GATED. Existing case IDs and statuses preserved.

| Candidate check | Existing anchors | Implementation evidence required |
|---|---|---|
| Paired-trace observational confidentiality | QRY-01, SEC-03, AUTH-01, PRIV-01, PRIV-02, PRIV-03, PRIV-04, DP-01 | observer/release model; compare payload, existence, counts, metadata/cache signals and timing, including adaptive queries and revocation; explicit residual channels |
| Bounded local status vs external resolution | ACT-02, ACT-03, CMP-01, WF-01, REC-02, DR-01, UX-01, SCHED-01 | durable deadlines under restart, independent supervision and real-clock assumptions, ambiguous effects after timeout, no false failure or blind retry, late reconciliation |

The seventeen research models may be executed using `node research/unified-core-run-suite.mjs`; see [recorded research results](../../docs/RESEARCH_RESULTS.md). Finite PASS means only that the expected model properties/counterexamples reproduce; it cannot change ARCH/IMPL/PILOT/HA gates without appropriate evidence.

