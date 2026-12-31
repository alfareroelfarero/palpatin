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

For exact reproduction, record `git rev-parse HEAD` and use the exact cited commit. The current [edition metadata](../../RELEASE.md) and [content lock](../../repo_manifest.json) identify the local release candidate; a moving main is not a version pin. The historical [2.5 snapshot](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843) remains a separately cited artifact. The current quickstart uses an explicit UTF-8 interpreter. The restrictive-locale regression also checks bilingual validators; archived simulator entry points can be invoked via `python3 -X utf8`.

Для точного повторения сохраните `git rev-parse HEAD` и используйте точный коммит, указанный в цитате. Текущая редакция и её манифест приведены выше. Быстрый запуск явно выбирает UTF-8, а проверка локали включает также двуязычные валидаторы.

The [read-only workflow](../../.github/workflows/validate.yml) is configured for main pushes and manual dispatch, contents-read permission, pinned action commits and no persisted checkout credentials. It uses Python 3.12.16 and Node 24.24.0, verifies all six Python validator package versions and installs only hash-locked wheels from the [current lock](../../scripts/validator-requirements.lock.txt). The historical schema requirements remain unchanged. A successful hosted run must be observed separately for the exact commit.

Use a clean checkout. Put dependencies and logs outside the repository because the manifest checks every file. Git must preserve LF and original CRLF bytes (see [attributes](../../.gitattributes)); for an older checkout without that policy use `git -c core.autocrlf=false clone …`. Do not normalize research artifacts manually. The regression test exercises actual local Git checkout under three autocrlf settings, not physical Windows. The install step requires access to the locked wheels or a local cache; the scientific checks run offline.

Используйте чистую копию. Окружение и журнал должны находиться за её пределами. Git сохраняет исходные байты, включая исторический CRLF. Установка требует доступа к закреплённым пакетам или их локальному кешу. Сама научная проверка работает без сети.

```sh
python3 -m venv ../palpatine-env
../palpatine-env/bin/python -m pip install --require-hashes --only-binary=:all: -r scripts/validator-requirements.lock.txt
../palpatine-env/bin/python scripts/validate_all.py --log ../palpatine-check.json
```

On Windows PowerShell / Для Windows PowerShell (Git checkout with preserved bytes)

```powershell
py -3.12 -m venv ..\palpatine-env
..\palpatine-env\Scripts\python.exe -m pip install --require-hashes --only-binary=:all: -r scripts\validator-requirements.lock.txt
..\palpatine-env\Scripts\python.exe scripts\validate_all.py --log ..\palpatine-check.json
```

The runner records exact patch and all package versions. A different Python patch is a non-exact environment (PARTIAL, even if each check passes). Choose a new log name for each run. Inspect failed checks before regenerating anything. A pass establishes bounded local consistency, not external source availability, scientific validity or vendor behavior.

При повторном запуске задайте новое имя журнала; проверка другой версии Python может быть частичной (PARTIAL). Если проверка не прошла, найдите причину до перегенерации файлов. Успех означает согласованность проверенных локальных артефактов, а не научное рецензирование или подтверждение закрытой системы.

### Independent presentation gate / Отдельная проверка оформления

The [presentation validator](../../scripts/presentation-qa/validate.mjs) parses every native Mermaid block and converts display/inline math with local pinned MathJax. It rejects malformed diagrams/formulas and nonportable dynamic or HTML macros. It does not reproduce the GitHub renderer, accessibility or scientific meaning. Run separately with the committed npm lock and dependencies outside the protected snapshot:

```sh
mkdir -p ../palpatine-presentation
cp scripts/presentation-qa/package.json scripts/presentation-qa/package-lock.json scripts/presentation-qa/validate.mjs ../palpatine-presentation/
(cd ../palpatine-presentation && npm ci --ignore-scripts --no-audit --no-fund)
node ../palpatine-presentation/validate.mjs .
```

CI runs this presentation gate independently of the scientific runner. No npm dependencies or generated output belong in the repository. / CI выполняет эту проверку отдельно от научной; зависимости и результаты не входят в репозиторий.


## Research and presentation sources

- [Matrix](../../reconstruction/system/interface_matrix.json) + [observations](../../evidence/observations.json) → [relationship guide](../../scripts/research_guide.py). Use `--write` only to refresh the six generated files.
- [Bilingual text](../editorial/readme_content.json), [chapters](../../scripts/readme_chapters.py), [native diagrams](../../scripts/readme_atlas_diagrams.py) and [EWTAR text](../../scripts/readme_atlas_ewtar.py) → [renderer](../../scripts/generate-international-readme.py). Pass `--output-dir ../readme-preview` to render into a fresh directory. [Result plates](../../scripts/readme_atlas_results.py) have a separate deterministic generator.
- [Model code](../../research/README.md) → [recorded outputs](../../evidence/model-replay-local.json) → [independent recount](../../scripts/recount_atlas.py).
- [Documentation ownership](../documentation_pipeline.md) · [Registry lock](data_registry_lock.json) · [Link checks](../../scripts/validate_links.py).

## Explicit metadata correction / Исправление исторических ссылок

The [historical note](https://github.com/alfareroelfarero/palpatin/blob/37e79a0d2041b321922f84f9a86cba73a27af30d/docs/repo-engineering/README.md) records why unverified historical revision identifiers were removed from prose and [Replay 016](../../research/unified-core-replay-016.json). The recorded model outputs were preserved.

## Release / Релиз

[Current edition / Редакция](../../RELEASE.md) · [Inventory / Файлы](../../repo_manifest.json) · [Schema / Схема](repo_manifest.schema.json) · [Release checklist / Регламент](release_checklist.md)

The inventory excludes itself from its content digest. Verification of the change list also requires the previous edition’s manifest. Проверка изменений между редакциями требует сохранённого манифеста предыдущей версии.
