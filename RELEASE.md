# PALPATINE — Public Research Edition 1.4 / Formal EWTAR

**Release 2026-12-27.** Historical hypothesis cutoff: 2026-08-23; public evidence review dated 2026-12-27.

## Presentation

The [evidence map](docs/EVIDENCE_MAP.md) links five reviewed and 107 proposed source observations to the research register. The two overviews explain an illustrative maintenance case and a finite support-retraction experiment. All 13 diagrams include light and dark variants.

- English-first [README](README.md), complete [Russian overview](README.ru.md), [reading guide](docs/READING_GUIDE.md), [glossary](docs/GLOSSARY.md) and [repository map](docs/REPOSITORY_MAP.md).
- [13 editable block diagrams](docs/ATLAS.md) with a consistent O/H/U/M legend and explicit record references; deterministic generator and validator.
- Public evidence and reconstruction are clearly separated from our independent mathematical reference design.
- 129 public source pointers (126 original classified, three new); five reviewed and 107 proposed scoped observations; 24 registered hypotheses/unknowns; 12 open architectural questions.
- 17 bounded models, original model sources and replay retained.

## Formal EWTAR

- [Operational specification](methodology/EWTAR_SPEC.md), [source admission](methodology/source_admission.md), [machine-readable schema](methodology/epistemic_schema.json) and [guarded transitions](methodology/claim_transition_rules.json).
- Five epistemic kinds, seven assessment statuses and separate origins; 49 conditional status pairs, not 49 unconditional promotions. Explicit modality, quantifier, scope, temporal witness and append-only review history.
- [Schema migration and validator instructions](methodology/validator_tests/README.md): the public 1.3 source/observation/claim records are mapped losslessly without a new real review event. Synthetic positive and negative controls test the represented guard semantics only.
- Existing provenance guards now reject inconsistent root aliases/observation roots and historical backdating. No claim has been promoted. A future blinded method benchmark is still required.

## Audit results

- [Evidence audit](evidence/README.md): 126/126 baseline pointers classified, 17 public Git commits matched, 16 patent publications in 14 families, 73 official documentation pages read. Three new sources added; no claim promoted.
- Obligation source locators refer to the public projection; mathematical obligation wording remains independent design, not vendor evidence.
- Original source identifiers and public claim IDs are preserved. No license or source rights are inferred.

## Scope and acceptance

1. No private dialogue, raw archive or closed file identifier is published.
2. Public pointers, retrieved contracts, hypotheses, unknowns and formal results are distinguished.
3. Hypotheses keep alternatives, temporal scope and falsification criteria.
4. Diagram references resolve to public records; SVGs are deterministic and editable.
5. Existing reference-design contracts retain their original semantics. Their normative statements concern that design only.
6. Replay and integrity validators pass locally; external production architecture is not certified.

## Limits

No access to Palantir's private systems is claimed. The 2026-12-27 observations do not retroactively date historical hypotheses. Full private-source replication is not possible with this public release. Four original pointers are restricted and eleven were read only as indexed excerpts; their access limits remain explicit. The current tree excludes closed identifiers from the obligation register; this does not rewrite already published Git history. No license was assigned: public visibility is not an open-source license. PALPATINE is independent and unaffiliated with Palantir Technologies.
