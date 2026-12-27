# Software Supply Chain and Artifact Trust

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2+A1` |
| Статус | ASSURANCE SPECIFIED — executable/pilot/HA evidence pending |
| Что | Определяет проверяемые assurance-обязательства для «Software Supply Chain and Artifact Trust» и условия отклонения claims; не подменяет runtime owner. |
| Semantic authority | не назначается локально; authoritative scope определяется Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает самоаттестацию, непроверяемые claims и подмену design coverage фактической реализацией. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: canonical release-security contract.
Document role: **N2 + A1** within artifact provenance and release-admission scope.

## Purpose and rationale

Документ определяет, как PALPATINE идентифицирует, проверяет, продвигает и отзывает executable/configuration artifacts. Это нужно, потому что корректный runtime contract бессмыслен, если deployment может подменить binary, tool, policy, migration или model adapter после review.

## Mechanism

## Artifact classes
Application image/package, schema/ontology bundle, policy bundle, agent definition, connector/function package, UI asset, migration package, model adapter configuration and offline update bundle.

## Required metadata
`artifact_id, version, digest, build_source_ref, build_time, builder_identity, dependency/SBOM_ref, test/evaluation_refs, signature/attestation_ref, compatible_schema_versions, trust_zone_eligibility, known_vulnerabilities/exceptions, status`.

## Rules
- production references immutable digests, not mutable tags;
- dependencies are pinned/recorded;
- release promotion never changes artifact contents;
- vulnerable/revoked artifact can be denied globally by policy;
- known-good rollback artifact remains available;
- high-impact/offline environments validate provenance before import;
- build system compromise is treated as a first-class threat.

## Separation
Artifact trust proves what is being deployed; DeploymentManifest proves where/with what configuration it is activated. Both are required for reproducibility.
