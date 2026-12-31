# Reproducible research repository / Воспроизводимый исследовательский репозиторий

[English](../../README.md) · [Русский](../../README.ru.md) · [Repository map / Карта](../REPOSITORY_MAP.md) · **Engineering / Инженерия**

> **From a research claim to a checkable result.** This guide describes the actual local execution, the frozen content inventory and independent presentation checks. No production service or external scientific certification is involved.
>
> **От научного утверждения к проверяемому результату.** Здесь описано реальное локальное исполнение, неизменный состав файлов и отдельная проверка оформления. Промышленная система и внешняя научная сертификация не подразумеваются.

| If you want to… / Если вы хотите… | Start / Начните |
|---|---|
| Run a fictional decision / Запустить учебное решение | [Quickstart](#start-here--запуск) |
| Repeat local scientific checks / Повторить локальные проверки | [Full audit / Полная проверка](#full-audit--полная-проверка) |
| Validate diagrams and math / Проверить схемы и формулы | [Presentation gate / Проверка оформления](#independent-presentation-gate--отдельная-проверка-оформления) |
| Verify the precise edition / Проверить точную редакцию | [Release / Релиз](#release--релиз) |

## Start here / Запуск

**Python standard library only** for the demo. No npm, Python package installation or internet required. Run from repository root. / Для демо достаточно стандартной библиотеки Python, внешних пакетов и сети не нужно.

```sh
python3 -B scripts/quickstart.py --lang ru
```

**Read the result / Как читать результат**

| Fictional schedule / Условная поставка | Stock at h96 / Остаток к h96 | Accumulated unmet demand / Дефицит |
|---|---:|---:|
| WAIT / Ожидание | 960 | 240 |
| SPLIT / Две поставки | 720 | 0 |

An eventual receipt increases stock, but cannot undo previously unmet demand. The scenario is illustrative; supplier feasibility and economic gain are not established. / Поздняя поставка пополняет склад, но не отменяет накопленный дефицит. Это иллюстрация, а не доказанная экономическая выгода.

[Inputs / Входы](../reader-paths/scenario_fixtures.json) · [Archived recorded outcomes / Исторические результаты](../agent-lifecycle/scenario_tests/acceptance_result.json) · [Current v2 simulator / Актуальный симулятор](../agent-lifecycle/scenario_simulator/simulate_v2.py) · [More commands / Все команды](../../scripts/README.md)

**Read-only mathematical entry points / Запуск конечных моделей**

```sh
python3 -B scripts/recount_atlas.py
node research/unified-core-run-suite.mjs
```

The Python recount and Node suite are distinct. The Node suite replays seventeen finite models, not seventeen production trials. / Пересчёт и запуск моделей — разные проверки. Семнадцать конечных моделей не являются семнадцатью промышленными испытаниями.

## Full audit / Полная проверка

### 1. Prepare an exact environment / Подготовьте точное окружение

| Dependency / Зависимость | Scientific runner / Проверка исследования |
|---|---|
| Python | **3.12.16** |
| Node.js | **24.24.0** |
| Git | Used for the local byte-preserving checkout test / Нужен для локального теста сохранения байтов |
| Python validators | [Six wheel-hash-locked packages](../../scripts/validator-requirements.lock.txt) |

For the exact edition, record `git rev-parse HEAD` and use the exact cited commit. A moving main branch is not a version pin. The [edition metadata](../../RELEASE.md) and [content lock](../../repo_manifest.json) describe the snapshot, not an external attestation.

Сохраните точный SHA коммита, а не только имя ветки. Манифест показывает состав локального снимка; он сам по себе не подтверждает публикацию или научную достоверность.

Git preserves LF and historical CRLF bytes via [attributes](../../.gitattributes). For an older checkout without that policy, clone using `git -c core.autocrlf=false clone …`. Do not normalize research artifacts manually. The regression exercises three autocrlf settings locally, not a physical Windows device.

Git сохраняет исходные байты, включая исторический CRLF. Не меняйте окончания строк вручную: это нарушит контрольные суммы. Установка зависимостей требует доступа к закреплённым пакетам или их кешу.

> **Keep dependencies, output and logs outside the repository.** The manifest checks every tracked file and rejects new files inside the snapshot. / **Храните окружение и журналы за пределами репозитория.** Манифест отклоняет неожиданные файлы.

### 2. Install and run / Установите зависимости и запустите

Linux / macOS (with the specified runtime versions available):

```sh
python3 --version
node --version
python3 -m venv ../palpatine-env
../palpatine-env/bin/python -m pip install --require-hashes --only-binary=:all: -r scripts/validator-requirements.lock.txt
../palpatine-env/bin/python -B scripts/validate_all.py --log ../palpatine-check.json
```

Windows PowerShell (with exact Python patch installed / с установленной точной версией Python):

```powershell
py -3.12 --version
node --version
py -3.12 -m venv ..\palpatine-env
..\palpatine-env\Scripts\python.exe -m pip install --require-hashes --only-binary=:all: -r scripts\validator-requirements.lock.txt
..\palpatine-env\Scripts\python.exe -B scripts\validate_all.py --log ..\palpatine-check.json
```

The runner records runtime/package versions and executes trusted local validators in a disposable copy. It makes no external source fetch; this is not an OS-level network sandbox guarantee. The historical schema requirements remain unchanged. Choose a new log filename for every run. Do not repair a failure by regenerating protected scientific data.

Валидатор фиксирует версии и выполняет проверки во временной копии. Внешние источники не загружает; это не гарантия изоляции сети операционной системой. Для каждого запуска используйте новое имя журнала. Не устраняйте ошибку перезаписью исторических результатов.

### 3. Interpret the report / Прочитайте отчёт

| Status / Статус | Meaning / Значение |
|---|---|
| **PASS (exit 0)** | The declared local checks passed in the exact pinned environment. / Локальные проверки пройдены в точном окружении. |
| **FAIL (exit 1)** | A validator, orchestration step or content check failed. / Ошибка валидатора, запуска или состава файлов. |
| **PARTIAL (exit 2)** | Some checks did not run or runtime/package versions differ. / Часть проверок не выполнена или версии отличаются. |

A check count describes named runner tasks, not the number of cases or peer-reviewed experiments. The result cannot establish source availability, scientific correctness, closed vendor behavior or production readiness.

Число проверок — число заданий валидатора, а не количество отдельных тестовых сценариев или научных испытаний. Успех не доказывает достоверность источников, реализацию закрытой системы или готовность к промышленной эксплуатации.

The [read-only workflow](../../.github/workflows/validate.yml) checks the exact triggering commit on main pushes and manual dispatch, with contents-read permission, pinned action commits and no persisted checkout credentials. Its hosted result must be observed separately for the exact commit. / Облачный запуск проверяется отдельно, на том же SHA.

### Independent presentation gate / Отдельная проверка оформления

The [presentation validator](../../scripts/presentation-qa/validate.mjs) uses pinned Mermaid and MathJax dependencies to parse native diagrams and convert math. It rejects malformed diagrams/formulas and nonportable dynamic or HTML macros. It does **not** establish live GitHub rendering, visual layout correctness, accessibility or mathematical validity.

Проверка синтаксиса схем и формул не равна проверке их художественного качества, доступности, научного смысла или реального отображения в GitHub. Зависимости устанавливаются отдельно от научного запуска.

Linux / macOS:

```sh
mkdir -p ../palpatine-presentation
cp scripts/presentation-qa/package.json scripts/presentation-qa/package-lock.json scripts/presentation-qa/validate.mjs ../palpatine-presentation/
(cd ../palpatine-presentation && npm ci --ignore-scripts --no-audit --no-fund)
node ../palpatine-presentation/validate.mjs .
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force ..\palpatine-presentation
Copy-Item -Path scripts\presentation-qa\package.json,scripts\presentation-qa\package-lock.json,scripts\presentation-qa\validate.mjs -Destination ..\palpatine-presentation
Push-Location ..\palpatine-presentation
npm ci --ignore-scripts --no-audit --no-fund
Pop-Location
node ..\palpatine-presentation\validate.mjs .
```

Installation may use the npm registry (or a suitable cached lock resolution). The actual parsing/conversion is local. CI runs this gate independently of the scientific runner. No node_modules or generated presentation output belongs in the snapshot.

После установки проверка выполняется локально. CI запускает её отдельно от научного валидатора. Не добавляйте node_modules и результаты генерации в репозиторий.

### Browser review / Проверка в браузере

Download the complete repository and open [the offline exhibition](../exhibition/index.html) and [the architecture explorer](../atlas-v2/index.html) in a browser. GitHub may display these files as source. Try language and theme selection, scenario navigation and relationship filters; compare the values with the recorded local inputs and outputs. No account or real action is required.

Скачайте репозиторий и откройте локальные HTML-файлы. Проверьте переключатели языка и темы, шаги сценария и фильтры связей. Никаких внешних действий при этом не выполняется.

```sh
node scripts/test_atlas_browser.mjs
```

This command executes the atlas JavaScript in a deterministic DOM harness. It does **not** launch a browser or prove browser CSP enforcement. Actual browser, responsive and accessibility checks are separate. / Команда проверяет JavaScript на модели DOM, не запускает браузер; проверки CSS, реальной навигации и доступности проводятся отдельно.

## Research and presentation sources

Read a source, verify its generated projection, then compare the result. / Выберите исходный файл и проверьте его проекцию.

- **Relationship atlas / Атлас связей:** [Matrix](../../reconstruction/system/interface_matrix.json) + [observations](../../evidence/observations.json) → [relationship guide](../../scripts/research_guide.py).
- **Bilingual README / README на двух языках:** [Source blocks](../editorial/readme_content.json), [chapters](../../scripts/readme_chapters.py), [native diagrams](../../scripts/readme_atlas_diagrams.py) and [EWTAR text](../../scripts/readme_atlas_ewtar.py) → [renderer](../../scripts/generate-international-readme.py).
- **Experiment plates / Графики экспериментов:** [Model code](../../research/README.md) → [recorded outputs](../../evidence/model-replay-local.json) → [independent recount](../../scripts/recount_atlas.py) and [result plate generator](../../scripts/readme_atlas_results.py).
- **Integrity / Целостность:** [Documentation ownership](../documentation_pipeline.md) · [Registry lock](data_registry_lock.json) · [Link checks](../../scripts/validate_links.py).

Default checks are read-only. For a deliberate README preview, use a fresh destination outside the repository with `python3 -B scripts/generate-international-readme.py --output-dir ../readme-preview`. A `--write` operation on a generator changes the corresponding generated files; review sources first and never run it on a sealed release just to make a check pass.

По умолчанию проверки не изменяют файлы. Предпросмотр README создавайте во внешнем пустом каталоге. Режим `--write` предназначен для осознанной генерации, а не для исправления уже запечатанной редакции.

## Explicit metadata correction / Исправление исторических ссылок

The [historical note](https://github.com/alfareroelfarero/palpatin/blob/37e79a0d2041b321922f84f9a86cba73a27af30d/docs/repo-engineering/README.md) records why unverified historical revision identifiers were removed from prose and [Replay 016](../../research/unified-core-replay-016.json). Recorded model outputs were preserved. The historical [2.5 snapshot](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843) remains a separately cited artifact.

## Release / Релиз

```sh
python3 -B scripts/release_manifest.py verify
```

This verifies the current local bytes against the checked-in content inventory, which excludes the manifest itself from its content digest. To compare the declared release delta, supply the independently retained previous manifest with `--baseline-manifest`; optional `--expect-content-digest` and `--expect-manifest-sha256` compare independently retained digests. A manifest stored in the same checkout is an integrity record, not a signature, publication proof or rights audit.

Команда сверяет локальные байты с манифестом и сама не публикует проект. Для точной сверки изменений между редакциями нужен сохранённый манифест предыдущей версии; для независимого подтверждения контрольных сумм — сохранённые значения SHA-256.

[Current edition / Редакция](../../RELEASE.md) · [Inventory / Файлы](../../repo_manifest.json) · [Schema / Схема](repo_manifest.schema.json) · [Release checklist / Регламент](release_checklist.md) · [Commands / Команды](../../scripts/README.md)
