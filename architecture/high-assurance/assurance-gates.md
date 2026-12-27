# High-Assurance Acceptance Gates

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `O1` |
| Статус | OPTIONAL/RESTRICTIVE PROFILE — qualification evidence pending |
| Что | Сужает или усиливает базовый профиль для «High-Assurance Acceptance Gates»; overlay не может расширять authority или ослаблять N1/N2-инварианты. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает ослабление базовых ограничений специализированным deployment-профилем. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Статус: обязательный набор gates для deployment-профилей с повышенной критичностью, автономностью, регулируемостью или требованиями к изоляции.

Высокая готовность не подтверждается одним benchmark. Для каждого численного threshold действует academic rule: он должен иметь derivation, normative source, statistical calibration с uncertainty либо явный `HEURISTIC` status.

## H0 — Architecture integrity
Требуются canonical architecture/ownership map, data-flow/trust-boundary diagrams, known/unknown register и отсутствие undocumented bypass. Критерий: каждый material data/action path проходит через именованные enforcement points и имеет академический/verification contract.

## H1 — Data qualification
Для источников/data products: owner/use basis, field/property classification где существенно, observation/coverage model assumptions, freshness/latency, provenance/dependence, retention, privacy/aggregation risk, ER test corpus and correction/mastering procedure.

Fail: неизвестное происхождение; unrestricted collect-everything; смешение Observation/Claim/Prediction; model-generated canonical facts; generic confidence вместо типизированной uncertainty/evidence state.

## H2 — Identity and authorization
Раздельные human/service/agent/workflow identities, least privilege, purpose/context authorization, privileged step-up, separation of duties/dual control where required, break-glass procedure and auditable PolicyDecision. Property test: delegation/child scope never exceeds parent/effective scope.

## H3 — Model isolation
Provider-independent Model Gateway, reproducible ContextSnapshot, model-egress classification check, hard ResourceBudget, deterministic/no-model degraded path, task-specific evaluation, canary/rollback and hostile-content tests.

Hard fail: model directly mutates canonical state; provider memory is required for continuity; policy relies on model refusal.

## H4 — Tool and Action safety
Typed capability registry; server-side authority/policy; idempotency/reconciliation; timeout/cancel; explicit Action classes; deterministic pre/postconditions; review where required.

For deterministic canonical mutation, review may show an exact computed diff. For external/environment-dependent side effects it MUST show intended effect, uncertainty/failure envelope, irreversible aspects and reconciliation/compensation contract. An exact future-world effect is never promised without a contract that actually proves it.

## H5 — Independent security / red team
Test malicious source/prompt/tool metadata, compromised connector/provider/tool, leaked/replayed credentials, poisoning, bulk extraction, privilege escalation, cross-zone leakage, audit tampering and emergency-control bypass. Compromise of an ordinary model/source/connector/tool must not yield universal authority under the declared threat model.

## H6 — Supply chain
SBOM, pinned/versioned dependencies, immutable/signed artifacts where required, provenance/attestation, vulnerability review, migration compatibility, known-good rollback and controlled/offline update path as applicable.

## H7 — Resilience and recovery
Declared RPO/RTO, tested restore, loss-of-provider/connectivity drills, projection rebuild, primary-store/identity outage procedure, signed config restore, manual mode and capacity/admission controls. Backup without verified restore/invariant restoration is not recovery evidence.

## H8 — Human factors and accountability
UI exposes provenance, temporal quality, epistemic type and uncertainty under correct mathematical type; approvals show typed intended effect, not only prose; DecisionRecord has accountable actor; reviewer fallibility/disagreement can be measured. No dark-pattern approval.

## H9 — Deployment compliance qualification
Deployment-specific `DeploymentComplianceManifest`; repository does not claim universal compliance.

## H10 — Independent limited pilot
Scoped population, baseline, predeclared estimands/metrics/protected invariants, uncertainty, stopping criteria, independent evaluator and proven rollback. Repeated looks use a valid sequential rule or remain exploratory.

## H11 — Continuous authorization
Re-run affected gates for new model/provider, high-risk source/Action class, zone routing, security incident, material Ontology/ER change, compliance change, architecture migration or academic-assumption change.

## Emergency controls
`STOP_MODEL_EGRESS`, `STOP_EXTERNAL_ACTIONS`, `ISOLATE_CONNECTOR`, `DISABLE_TOOL`, `REVOKE_AGENT_VERSION`, `FREEZE_POLICY_VERSION`, `FREEZE_WRITES`, `ENTER_DEGRADED_MODE`, `ENTER_READ_ONLY_MODE` operate below the model layer and preserve auditability.

## Acceptance rule
High-assurance deployment must demonstrate **Capability + Control + Recoverability** with evidence appropriate to each claim class. Average utility cannot compensate for failed hard authority/security/recovery invariants.
