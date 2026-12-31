# Reproducible research repository / Воспроизводимый исследовательский репозиторий

[Overview](../../README.md) · [Обзор](../../README.ru.md) · [Commands / Команды](../../scripts/README.md) · [Review / Рецензирование](../atlas-v2/review.md)

## Start here / Запуск

Run from the repository root. The demo uses the Python standard library. The models use Node.js. Tested with Python 3.12.16 and Node.js 24.24.0.

Запускайте из корня репозитория. Для демо достаточно Python, для математических моделей нужен Node.js. Демо работает на условных данных без внешних сервисов.

```sh
python3 scripts/quickstart.py --lang ru
python3 scripts/recount_atlas.py
node research/unified-core-run-suite.mjs
```

By hour 96 the WAIT schedule has 240 sheets of unmet demand. SPLIT has zero. See the [inputs](../reader-paths/scenario_fixtures.json) and [recorded outcomes](../agent-lifecycle/scenario_tests/acceptance_result.json).

К 96-му часу при ожидании не хватило 240 листов. Две поставки покрыли спрос полностью. Сравнивайте накопленный дефицит, поскольку поздняя поставка пополняет склад, но не отменяет прошлый простой.

## Full audit / Полная проверка

For exact reproduction, record `git rev-parse HEAD` and use the exact cited commit. Version 2.5 is [f147d742](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843); a moving main is not a version pin. The 2.6 quickstart launches its unchanged historical simulator explicitly in UTF-8 mode and the locale regression suite checks that path. On a restrictive terminal use UTF-8 output; direct historical simulator commands use `python3 -X utf8`.

Для точного повторения сохраните `git rev-parse HEAD` и используйте коммит, указанный в цитате. Новая проверка учитывает ограничения локали, не меняя зафиксированный исторический симулятор.

The [read-only workflow](../../.github/workflows/validate.yml) is configured for main pushes and manual dispatch, contents-read permission, pinned action commits and no persisted checkout credentials. Its local policy and test command are checked; a successful hosted Actions run is not asserted before observing one. Dependencies are installed before offline testing. / Настроен read-only CI; статус облачного запуска проверяется отдельно.


Use a clean checkout. Put dependencies and logs outside the repository because the manifest checks every file. The install step needs access to the pinned package or a local cache. The checks run offline.

Используйте чистую копию. Окружение и журнал должны находиться за её пределами. Установка требует доступа к пакету или его локальному кешу. Сама проверка работает без сети.

```sh
python3 -m venv ../palpatine-env
../palpatine-env/bin/python -m pip install -r methodology/validator_tests/requirements.txt
../palpatine-env/bin/python scripts/validate_all.py --log ../palpatine-check.json
```

On Windows PowerShell / Для Windows PowerShell

```powershell
py -3.12 -m venv ..\palpatine-env
..\palpatine-env\Scripts\python.exe -m pip install -r methodology\validator_tests\requirements.txt
..\palpatine-env\Scripts\python.exe scripts\validate_all.py --log ..\palpatine-check.json
```

Choose a new log name for each run. Inspect failed checks before regenerating anything. A pass establishes local consistency. It cannot establish external source availability, scientific validity or vendor behavior.

При повторном запуске задайте новое имя журнала. Если проверка не прошла, найдите причину до перегенерации файлов. Успех означает согласованность локальной копии. Доступность внешних ссылок, научную обоснованность выводов и работу систем Palantir проверяют отдельно.

## Research and presentation sources

- [Matrix](../../reconstruction/system/interface_matrix.json) + [observations](../../evidence/observations.json) → [relationship guide](../../scripts/research_guide.py). Use `--write` only to refresh the six generated files.
- [Bilingual text](../editorial/readme_content.json) → [renderer](../../scripts/generate-international-readme.py). Pass `--output-dir ../readme-preview` to render into a fresh directory.
- [Model code](../../research/README.md) → [recorded outputs](../../evidence/model-replay-local.json) → [independent recount](../../scripts/recount_atlas.py).
- [Documentation ownership](../documentation_pipeline.md) · [Registry lock](data_registry_lock.json) · [Link checks](../../scripts/validate_links.py).

## Explicit metadata correction / Исправление исторических ссылок

The [historical note](https://github.com/alfareroelfarero/palpatin/blob/37e79a0d2041b321922f84f9a86cba73a27af30d/docs/repo-engineering/README.md) records why unverified historical revision identifiers were removed from prose and [Replay 016](../../research/unified-core-replay-016.json). The recorded model outputs were preserved.

## Release / Релиз

[Current edition / Редакция](../../RELEASE.md) · [Inventory / Файлы](../../repo_manifest.json) · [Schema / Схема](repo_manifest.schema.json) · [Release checklist / Регламент](release_checklist.md)

The inventory excludes itself from its content digest. Verification of the change list also requires the previous edition’s manifest. Проверка изменений между редакциями требует сохранённого манифеста предыдущей версии.
