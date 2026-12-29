# Reproducible research repository / Воспроизводимый исследовательский репозиторий

This is stage 12, an additive local engineering layer for PALPATINE. The public main is still the previously verified 1.11 commit. The input is the exact local 1.12 candidate; the new 1.13 candidate is not yet a public release. The system references published civilian material, bounded reconstruction, independent mathematical models and our own toy design. It does not certify external truth, private implementation, or real performance.

## Start here / Запуск

From the repository root, with the dependencies already installed (the tested environment uses Python 3.12.16, Node v24.24.0, jsonschema 4.26.0):

```sh
python3 scripts/validate_all.py --log /tmp/palpatine-test-log.json
```

Choose a fresh output filename outside the repository. The command creates a hash-verified disposable copy, runs explicit local checks and detects mutations in the copy and original. Prerequisite failures are NOT_RUN or FAIL, never represented as success. The only required external Python distribution for the schema checks is specified in [requirements.txt](../../methodology/validator_tests/requirements.txt); install it in a separate environment as needed. The runner does not install dependencies, contact a real system, change Git or use GitHub CI. Do not execute arbitrary unreviewed code.

## Research and presentation sources

- [Documentation pipeline](../documentation_pipeline.md) and [machine-readable dependency graph](../documentation_graph.json): where edits originate, which projections are generated and which are curated.
- [Typed EWTAR projection](../../methodology/validator_tests/README.md): the original public source, observation and claim registries are not rewritten. Stage12 [data registry lock](data_registry_lock.json) anchors the existing history and model data to the retained baseline; no new review events were manufactured.
- [Current visual atlas](../visual-atlas/README.md): the master catalogue is authoritative for 40 editable exhibit projections and 12 generated Markdown pages. Preserve IDs and scope; regenerate both themes and compare the isolated copies. Original 13 charts are separately preserved.
- [Link and parity checks](../../scripts/validate_links.py): offline local paths/anchors, bilingual structural parity and SVG links. External URLs are counted, not fetched.
- [Public candidate scan](../../scripts/repository_engineering/scan_public_candidate.py): pattern and file-structure check of public candidate only, not a proof of absence of secrets or rights.

## Explicit metadata correction / Исправление исторических ссылок

Previously published historical revision strings in three prose locations and the legacy Replay 016 metadata were not retrievable as commit objects from the public repository (the authorized public-repository reads returned HTTP 404). This does **not** establish that the identifiers belonged to any private source. The current candidate removes these unverified textual identifiers and nulls only the root revision field of [Replay 016](../../research/unified-core-replay-016.json). The original snapshot is retained in the previous release; no Git history is rewritten. All 17 legacy result records, model source blob hashes, outputs and the execution description remain identical. [Current reproducible model replay](../../evidence/model-replay-local.json) remains byte-identical. The previously recorded initial public claim-history revision was separately found in the repository and remains unchanged. This remediation is not a new evidence admission, status change, or proof of historical archive completeness.

## Release / Релиз

[Migration plan](migration_plan.md) · [Release checklist](release_checklist.md) · [Root integrity lock](../../repo_manifest.json) · [Manifest schema](repo_manifest.schema.json).

The lock excludes itself from its content digest and is verified against the retained external previous manifest. Record the lock's detached SHA-256 separately. No assigned open-source licence; public availability does not confer rights. The scope of the local tests is documented in the stage report. A future publication or rollback remains separately authorized; never force-push or rewrite history.

## Кратко

Единая команда собирает воспроизводимые проверки: точные файлы и ссылки, реестр данных и историю, генерацию схем, математические модели, локальный агентный сценарий, отрицательные тесты и проверку целостности релиза. Файлы проверяются в изолированной копии. Внешние ссылки, закрытая архитектура, реальная эксплуатация, живой GitHub и тесты с людьми этой командой не проверяются.

Stage13 adds [paired international README data](../editorial/editorial_review.md) and two deterministic editorial checks to the unified local suite; the previous stage12 result remains a historical 40-check run. Generate the 1.14 lock after content updates.
