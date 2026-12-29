# PALPATINE — Public Research Edition 2.1 / Evidence guide

**30 December 2026** · [English](README.md) · [Русский](README.ru.md) · [Change history](CHANGELOG.md) · [Previous edition](https://github.com/alfareroelfarero/palpatin/blob/37e79a0d2041b321922f84f9a86cba73a27af30d/RELEASE.md)

## What changed

The [relationship guide](docs/atlas-v2/relations.md) separates the status of each of 36 logical connections from the review of the observations behind it. Of the 18 descriptions, 12 cite only observations awaiting review. A new consistency check compares the guide with the [matrix](reconstruction/system/interface_matrix.json) and [register](evidence/observations.json).

The [decision walkthrough](docs/atlas-v2/walk.md) and [17 finite experiments](docs/atlas-v2/gallery.md) describe PALPATINE’s own work. This edition changes presentation and verification. The model code, simulator, observation register and claim statuses are unchanged.

## Что изменилось

В [карте связей](docs/atlas-v2/relations.ru.md) можно открыть каждое наблюдение и проверить, что именно оно объясняет. Например, I08 и I10 опираются на одну пару записей. Из них следует возможность настроить инструмент, а путь данных до ассистента остаётся гипотезой.

[Путь решения](docs/atlas-v2/walk.ru.md) и [17 экспериментов](docs/atlas-v2/gallery.ru.md) относятся к авторской архитектуре. Эта редакция обновляет представление результатов и их проверку. Код моделей, симулятор и исходные статусы сохранены.

## Scope / Границы

The publication covers public interfaces, a proposed design and local simulations. It establishes neither private vendor behavior nor production readiness. External peer review and a DOI remain unconfirmed. No open-source license has been assigned.

Это исследование публичных интерфейсов, проект архитектуры и локальные симуляции. Закрытая реализация и готовность к эксплуатации не проверялись. Независимая рецензия и DOI не подтверждены. Открытая лицензия не назначена.

[Reproduce / Повторить](docs/repo-engineering/README.md) · [Cite / Цитировать](CITATION.cff) · [Inventory / Состав](repo_manifest.json)
