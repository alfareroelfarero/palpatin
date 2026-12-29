# PALPATINE — research monograph / Научная монография

**Local manuscript candidate 1.15 (2026-12-29); not an external publication.** Independent public-contract study, proposed EWTAR method, explicit negative method-comparison result and finite independent design models. Historical cutoff 2026-08-23; later public observations are separately dated.

- [English manuscript](manuscript_en.md) — complete research narrative, ten sections, abstract and references.
- [Русская редакция](manuscript_ru.md) — развёрнутая версия, все ключевые результаты, ограничения и ссылки; не дословный перевод.
- [Scientific claim review](scientific_claim_review.md) — 15 groups of major statements and exact evidence/model locators, scope and cautions.
- [Bibliography](bibliography.bib) and [bibliographic verification notes](bibliography_notes.md) — selected, not systematic literature review.
- [Reproducibility appendix](reproducibility_appendix.md), [independent numerical recount](stats_recount.py) and [recorded output](stats_recount.json).
- [Citation metadata](citation_metadata.json) and [publication ethics](publication_ethics.md): attribution by verified public repository handle, AI-assisted work; authorship declarations/rights remain to be confirmed before external deposit. No assigned DOI, licence or peer-review status.

**Главное:** предложенный метод EWTAR не показал выигрыша в выбранном контрольном эксперименте. Измеренные конечные модели относятся к собственным математическим конструкциям. Не утверждаем восстановление закрытой реализации Palantir.

For bibliography rendering with Pandoc (optional, outside the snapshot):
```sh
work=$(mktemp -d)
pandoc docs/monograph/manuscript_en.md --citeproc --bibliography=docs/monograph/bibliography.bib -s -o "$work/manuscript-en.html"
pandoc docs/monograph/manuscript_ru.md --citeproc --bibliography=docs/monograph/bibliography.bib -s -o "$work/manuscript-ru.html"
```
The raw Markdown locators remain the canonical text; a citation renderer is not needed to inspect the core records. For the integrated verification use the [local runner](../../scripts/validate_all.py). The review lock identifies exactly checked files and does not itself establish scientific truth.
