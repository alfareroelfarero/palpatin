# International editorial review / Международная редактура

Stage 13 covers the two root README files, the reading guide and glossary. The research project name is **PALPATINE** (repository slug `palpatin`). The 1.11 public README and commit were independently read before this local candidate was prepared. No affiliation, legal author name, assigned licence or publication of local activities is inferred.

## Sources of truth

- [Paired content](readme_content.json) holds 20 stable blocks B01–B20, the two curated narratives and one shared link list. Both root README files are deterministic projections. [Translation parity](translation_parity.json) records each block's numerical metric IDs, original O/C/U/T ID occurrences, common links, and source locators. Each of the 44 metric keys is computed from a manifest, canonical registry, fixture, model replay or prior bounded acceptance record.
- [Scientific assertion audit of the frozen 1.13 input](scientific_facts_1.13.json) contains 27 bounded assertion groups and 82 checked baseline references. Its recorded hashes verify the historical local input, not future versions of files altered by editorial work. Assertions and source links are context only. Source status, epistemic kind, historical applicability, independent design and model result remain distinct.
- [Preserved previous edition](https://github.com/alfareroelfarero/palpatin/blob/17b2b22f21099f2b7150dbc08284edc71f0a4942/docs/editorial/archive/README.md): 1.13 EN/RU root texts retained byte-for-byte in the pinned public 1.16 revision, with all original relative path wording retained as text. Five old root anchor headings per language remain unchanged in current roots. All 12 required legacy cover/map/retraction theme/language images and the shared worked-hypothesis pair are preserved.
- [Reading guide](../READING_GUIDE.md) offers the seven role-specific choices directly; durations remain unmeasured design goals. [Glossary](../GLOSSARY.md) gives paired terminology without promoting private mechanisms.

## Actual editorial acceptance

Seven specialists delivered independent scoped reports. The independent EN/RU reviewer checked all 20 blocks clause by clause against the frozen scientific matrix: **20/20 substantive agreement**, 44 metric keys and 20/20 token/ID parity, the full T01–T18 sequence on each root, 40 stable B anchors, ten preserved old headings, two byte-identical historical archive snapshots (recorded at stage 13). The local checked links resolve to files and anchors. RECONSTRUCTION wording was corrected to distinguish explanatory synthesis from formal admission requirements and vendor proof. These are expert editorial checks, not a population test or automatic semantic guarantee.

The two languages were converted from GFM to HTML with Pandoc, actual theme SVGs rendered using Inkscape and laid out in a local MuPDF document renderer at 320px and 1024px widths, light and dark. Eight runs recovered all 20 section headings, all 18 T IDs and all four figure occurrences per root; no extracted text outside page width. This is not a test of live GitHub CSS, actual mobile web browser, screen reader or human comprehension. No vendor runtime was executed.

## Update rule

Edit the curated paired block source, not generated root pages. Change factual claims only with an explicitly reviewed source and compatible scope. Metrics are derived, not manually updated in separate language files. Regenerate to a new **external** directory, review the differences, and copy approved outputs. The generator never edits the repository or publishes directly:

```sh
python3 scripts/generate-international-readme.py --output-dir /tmp/palpatine-editorial-projection
python3 scripts/generate-international-readme.py
python3 scripts/test-international-readme.py
```

Check the output, including the shared link targets and exact old anchors. Regenerate the release lock last with the previous exact manifest held separately. The [unified local suite](../repo-engineering/README.md) runs the new deterministic checks as well as previous research validations. No public update is made in this stage. Citation must name the exact published revision actually consulted; the local candidate's last verified public baseline is separately stated.

[Current EN](../../README.md) · [Current RU](../../README.ru.md) · [Reader levels](../reader-paths/reader_journeys.md)


## 1.17 entry-page redesign

Compared public READMEs for [Dyadelta](https://github.com/alfareroelfarero/dyadelta), [Marquez](https://github.com/MarquezProject/marquez), [Temporal](https://github.com/temporalio/temporal) and [GraphRAG](https://github.com/microsoft/graphrag) on 2026-12-29 as documentation patterns, not performance or capability comparisons. Their stronger common patterns are a specific purpose, runnable entry point near the top, clear implementation boundary and direct reference to results. The previous PALPATINE entry buried the demonstration at the end and showed a historical maintenance diagram instead of the current scenario.

The new root pages keep all twenty stable B sections and the full eighteen-step trace, but put the demonstration and actual architecture before evidence restrictions. Three explanatory figures are checked against the canonical scenario and source registers; the quickstart invokes the existing simulator instead of a fabricated sample. No new vendor mechanism, independent scientific comparison, or production-readiness claim follows from the presentation. The 1.14 review above is historical; the revised plates and text require their own local checks and are not represented as a new independent human study.


## 1.18 front-page architecture atlas

Four new SVG plates expose the actual research catalogue before the illustrative local scenario. Public capability and interface rows come from the frozen system and interface registries. The separate own-design plate follows ARCHITECTURE.md's normative logical blocks. Full-size links and native descriptions supplement each illustration. The prior 40-figure atlas is retained; no private vendor topology, runtime test, proof relation or claim promotion is introduced. This is a local documentation/visual change, not the independent final scientific audit.

## 1.18.1 decision walkthrough

The bilingual entry now leads with a runnable decision and uses I08 and I10 to explain how to read the public map. The receipt figure reads R06, R13 and R11 from the [local acceptance records](../agent-lifecycle/scenario_tests/acceptance_result.json). It distinguishes calls that apply a change from read-only reconciliation. Regenerate its four variants with `python3 scripts/generate_readme_explainer.py --write` and check them without the flag. Keep the 20 block IDs and previous heading aliases when editing the paired source. The historical review results above apply only to their respective revisions.

## 2.0 architecture atlas

The public map and the independent design precede the simulator. The bilingual [gallery](../atlas-v2/gallery.md) uses curated text and denominators in [models.tsv](../atlas-v2/models.tsv), with numerators extracted from the recorded replay. The [walkthrough](../atlas-v2/walk.md) links design steps to the illustrative trace. Use `python3 scripts/build_architecture_atlas.py --write` from the root to refresh the artwork, walkthroughs, galleries and site data. Run the same command without the flag to verify them. Open [the interactive view](../atlas-v2/index.html) from a checkout in a browser. The GitHub file viewer displays HTML as source.


## 2.7 · Architecture Atlas

The same paired 20-block baseline now has a research-first header and source-anchored native GitHub Mermaid, math, result plates, evidence grades, and a technology/implementation map. New diagrams are supplementary projections from the canonical frozen data; the model count and all original results are retained. The complete logical map uses V01–V28, A01–A04 and I01–I36 with typed relations, not physical network topology. Dense sequence, state, design and full-map diagrams can be expanded inside the README; compact original SVGs and nearby native tables remain available for small screens. Light/dark banner art is unchanged.

Run `python3 -B scripts/readme_atlas_diagrams.py`, `python3 -B scripts/readme_atlas_results.py --check` and the existing paired README projection/guard tests. For exact validation use the versioned release lock and unified suite. Actual hosted GitHub rendering/CI for an unpublished candidate cannot be established; the badge follows public main. No new historical conclusions, independent peer review, or deployment claims follow from the visual presentation.

## 2.8 · Internal audit follow-up

The current bilingual projections distinguish three research outputs at entry: public-document reconstruction, proposed independent reference design, and bounded executable artifacts. The active v2 simulator is distinguished from the frozen historical 31-case baseline. The source ledger, original 17 model outputs, archived simulator, and historical conclusions retain their own revisions; no evidence or license status is promoted by editorial work.

The full logical graph remains available, with additional smaller capability-group diagrams, direct readable tables, full-size vector links, and clearer narrow-screen labels. The approved light/dark throne remains unchanged. The EWTAR equations use portable notation, and the separate pinned [presentation validator](../../scripts/presentation-qa/validate.mjs) checks native diagram syntax and mathematical expression conversion. This checks local rendering, not GitHub's exact host renderer or a human accessibility study. The [research provenance supplement](../../reconstruction/ewtar2-application/README.md) provides additional local record integrity, not new source truth or a reviewer attestation.

The historical 2.7 snapshot is [retained at its exact commit](https://github.com/alfareroelfarero/palpatin/tree/75d4b4ae0b9a67fea6c4791dccd77b5a8a412f69). Remaining external scientific review, independent real-source corroboration, material-rights verification and actual hosted CI/rendering for the candidate are separate from local acceptance.

## 2.9 · Research library

The existing six-chapter root narrative and seven reader routes are retained. The root README links directly to the numbered library entries: 00 documentation, 01 evidence, 02 reconstruction, 03 methodology, 04 architecture, 05 specifications, 06 research and 07 scripts. Each entry explains its authority, scope, current reading or executable paths, and its relationship to the other entries in bilingual navigation. The repository map is the canonical navigation guide, not a new scientific data model.

The approved throne artwork is retained. The three-output overview uses a chamfered composition with A/B/C labels distinct from the folder numbers and chapter numbers. Existing theme-aware scientific plates appear where they clarify a particular section; no duplicate image files or duplicate documentation trees are added. Current local implementation, proposed contracts, historical experiments and public-document observations remain separate.

These editorial changes do not modify scientific source registers or executable research mechanisms, establish external peer review, or validate any private implementation.
