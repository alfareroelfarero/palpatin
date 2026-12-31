# Running PALPATINE / Запуск и проверка

[English](../README.md) · [Русский](../README.ru.md) · [Repository map / Карта](../docs/REPOSITORY_MAP.md) · **Commands / Команды**

**07 / Scripts · Команды**

> **Run the research, not a production service.** These entry points execute the local fictional scenario, finite mathematical models, EWTAR example and reproducibility checks. No closed platform, supplier or external model is invoked.
>
> **Запустите исследование, а не промышленную систему.** Команды выполняют учебный сценарий, конечные математические модели, пример EWTAR и проверки воспроизводимости. Реальные поставщики, закрытые системы и внешние модели не подключаются.

## 01 / Start here · Начните здесь

Run the following commands at the repository root. / Выполняйте команды из корня репозитория.

```sh
python3 -B scripts/quickstart.py --lang ru
```

By hour 96 the fictional WAIT schedule has 240 sheets of unmet demand; SPLIT has zero. You can trace the same synthetic calculation rather than take a claim on trust. / К 96-му часу при ожидании накопленный дефицит составляет 240 листов, при разбитой поставке — 0. Это условная модель, которую можно повторить и проверить.

- [Follow the scenario / Сценарий](../docs/reader-paths/scenario.md)
- [Recorded historical results / Исторические результаты](../docs/agent-lifecycle/scenario_tests/acceptance_result.json)
- [Current v2 simulator / Актуальный симулятор](../docs/agent-lifecycle/scenario_simulator/simulate_v2.py)
- [Setup and full verification / Настройка и полная проверка](../docs/repo-engineering/README.md)

## 02 / Choose an executable entry point · Выберите команду

**Scenario and models / Сценарий и модели**

| Command | Result / Результат |
|---|---|
| `python3 -B scripts/quickstart.py` | English summary / Результат на английском |
| `python3 -B scripts/quickstart.py --json` | Current v2 synthetic trace / Трасса учебного сценария v2 |
| `node research/unified-core-run-suite.mjs` | Replay 17 finite models / Повтор 17 конечных моделей |
| `python3 -B scripts/recount_atlas.py` | Independent recount of three experiments / Независимый пересчёт трёх экспериментов |
| `python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json` | EWTAR tutorial packet / Учебный пакет EWTAR |

**Evidence and presentation / Данные и оформление**

| Command | Result / Результат |
|---|---|
| `python3 -B scripts/research_guide.py` | Check 36 relationships and diagrams / Сверка 36 связей и схем |
| `python3 -B scripts/generate-international-readme.py` | Check both generated root documents / Сверка обеих версий README |
| `python3 -B scripts/readme_atlas_results.py --check` | Verify scientific SVG plates / Проверка научных SVG |
| `python3 -B scripts/release_manifest.py verify` | Verify exact tracked content / Проверка точного состава файлов |

Use [the engineering guide](../docs/repo-engineering/README.md) for the full suite, pinned dependencies, Windows and the separate Mermaid/MathJax gate. Full tests are more than the quickstart; the offline runner requires the six Python validator packages, the pinned Python and Node versions, and Git.

Полный набор проверок, фиксированные зависимости, Windows и отдельная проверка Mermaid/MathJax описаны в [инженерном руководстве](../docs/repo-engineering/README.md). Для полного запуска нужны шесть Python-пакетов, закреплённые версии Python и Node, а также Git.

## 03 / Results and limits · Результаты и границы

- **PASS** describes the exercised check only. It does not assert a real platform, source truth or peer review. / Успех относится только к выполненной проверке.
- Keep generated previews, dependency environments and test logs **outside** the checkout. The content lock rejects extra files. / Храните окружение, журнал и сгенерированные превью за пределами рабочей копии.
- Want to interact rather than read JSON? Download the repository and open [the offline exhibition](../docs/exhibition/index.html) or [the architecture explorer](../docs/atlas-v2/index.html) in your browser. GitHub may show HTML source rather than execute it. / Для интерактивного просмотра откройте локальные HTML-файлы после скачивания репозитория.

[Engineering guide / Полная проверка](../docs/repo-engineering/README.md) · [Release / Редакция](../RELEASE.md) · [Repository map / Карта](../docs/REPOSITORY_MAP.md)
