# PALPATINE
## Evidence-weighted temporal architectural reconstruction of Palantir

**Исследовательская редакция 1.0 · 27 декабря 2026 г.**  
**Временной срез исходных свидетельств: 23 августа 2026 г.** · Публичная исследовательская редакция.

PALPATINE — независимое исследование архитектуры закрытой программной системы Palantir (Foundry, AIP, Apollo и связанные контуры). Цель — восстановить максимально глубокую проверяемую модель механизмов, используя доступные публичные технические следы, косвенные свидетельства, абдуктивное выдвижение догадок и формальную проверку их последствий. Это **не исходный код Palantir, не клон, не продукт и не заявление о доступе к закрытой инфраструктуре**.

### Начать здесь

| Раздел | Содержание |
| --- | --- |
| [Методология EWTAR](methodology/README.md) | Полный цикл расследования: свидетельства → гипотезы → следствия → противоречия → пересмотр |
| [Протокол исследования](methodology/PROTOCOL.md) | Приём, проверка и независимость свидетельств, фальсификация, temporal scope |
| [Схема записей](methodology/SCHEMA.md) | Машиночитаемые утверждения и источники |
| [Досье свидетельств](evidence/README.md) | Публичный индекс источников, проверенные контракты и манифест |
| [Реконструкция системы](reconstruction/README.md) | Четыре графа, пять контуров, логический и физический уровни |
| [Реестр утверждений](reconstruction/CLAIMS.json) | Публичные указатели, эпистемический статус, альтернативы и планы проверки |
| [Реестр неизвестного](reconstruction/UNKNOWNS.md) | 12 нерешённых архитектурных вопросов |
| [Архив и наследие веток](research/HISTORY.md) | История исследовательских редакций, границы публикации |
| [Воспроизводимость](research/REPRODUCTION.md) | 17 исполняемых ограниченных моделей и границы доказательства |
| [Релиз](RELEASE.md) | Состояние, ограничения и критерии приёмки |

### Как читать старые разделы

[architecture/](architecture/) и [specs/](specs/) — унаследованная **самостоятельная эталонная архитектура** и контракты PALPATINE, предложенные для формального изучения. Они не являются подтверждённым устройством Palantir и не являются планом коммерческой разработки. [research/](research/) содержит математические модели; их свойства относятся к явно заданным абстракциям. При расхождении статусов главенствует новый реестр и протокол, а исходный закрытый корпус не входит в публикацию.

### Проверка

```sh
python3 scripts/validate-investigation.py
node research/unified-core-run-suite.mjs
```

Первая команда проверяет целостность публичных реестров, статусы и привязку моделей; вторая воспроизводит конечные модельные проверки. Ни одна не проверяет производственную систему Palantir.

### English abstract

PALPATINE is an independent, evidence-weighted temporal architectural investigation of Palantir. It conserves the research corpus, separates public-source reports from inference and conjecture, tracks competing explanations and falsification criteria, and tests independent mathematical abstractions. The consolidated edition is final as a repository snapshot, not as a claim of complete or verified knowledge of proprietary internals. Five public documentation pages were checked at publication; other source pointers remain unverified. Private archival materials and conversations are excluded.
