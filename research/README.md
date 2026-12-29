# Mathematical justification and verification

[17 experiments](../docs/atlas-v2/gallery.md) · [17 экспериментов](../docs/atlas-v2/gallery.ru.md) · [Review protocol / Протокол проверки](../docs/atlas-v2/review.md)

**Start with one counterexample.** Remove the last external reason for a claim. In a cycle, two claims can still support each other if the previous result is reused. Compare the [model](unified-core-epistemic-model.mjs), [saved output](formal-audit/runs/epistemic.stdout.json) and [Python recount](../scripts/recount_atlas.py).

**Начните с контрпримера.** Если удалить последнее внешнее основание вывода и начать пересчёт с прошлого результата, два утверждения в цикле могут сохранить друг друга. [Разбор](../docs/atlas-v2/gallery.ru.md#epistemic) показывает условия эксперимента. Его частоты относятся только к перебранным случаям.

[Public atlas](../docs/ATLAS.md#12--bounded-models) · [Reference design](../ARCHITECTURE.md) · [Reproduction notes](REPRODUCTION.md)

This directory contains independent mathematical experiments and reference-design obligations. It is not primary evidence of Palantir's actual architecture; normative status applies only within our own model.

- [Mathematical justification](FOUNDATIONS.md) — consolidated assumptions, derivations, invariant families, counterexamples and scope limits.
- [Obligations](unified-core-obligations-009.json) — 98 selected records with 45 proposed refinements, re-anchored to a pinned public snapshot by file path, Git blob and 1-based line. 97 source lines match the earlier extracted wording exactly; one is equivalent after the project-name change and is explicitly labelled as such. The public snapshot is the source anchor, not the original historical extraction revision. Historical consolidation provenance is unavailable in this public projection; the proposal and its review status remain unchanged.
- [Recorded replay](unified-core-replay-016.json) — earlier recorded output of 17 finite models.
- [Public replay](../evidence/model-replay-local.json) — reproduced output.
- [Research results](../docs/RESEARCH_RESULTS.md) — measured finite-model scope and limitations.
- [Experimental V0 profile](../architecture/implementation/v0-profile.md) — historical proposed boundary for our independent reference design, not a Palantir implementation plan.

## Run the finite models

```bash
node research/unified-core-run-suite.mjs
python3 scripts/validate-investigation.py
```

All 17 model sources are retained unchanged; local replay passed using Node 24.24.0. Passing checks establish only the specified finite properties and chosen oracles. They are not production benchmarks, proof of hidden implementation, or unbounded correctness. Normative promotion within the reference design requires a versioned decision, compatibility analysis and executable evidence.
