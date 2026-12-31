# EWTAR 2.0 applied to the PALPATINE public study

**31 December 2026 · exploratory, current public-document verification.** This is a separate evidence overlay, not a promotion of the existing historical registry and not a map of private systems. Scope is general civilian information and workflow contracts. No service access, external execution, security testing, personnel profiling, or private deployment research. The archival historical cutoff is 23 August 2026.

## Результат простым языком

Новая методология выявила три важных разграничения, которые легко пропустить, если читать обзорные страницы:

1. **Решение, изменение объекта и результат исполнения — разные вещи.** Action Log, история правок, метрики действий и журнал процесса предназначены для разных вопросов. Нельзя считать их одной универсальной памятью или доказательством общей транзакции.
2. **Предварительная проверка и компенсация — не абсолютная обратимость.** Документация отделяет проверку предполагаемых изменений от фактического применения; при вычислении результата могут выполняться внешние вызовы после явного подтверждения. Отмена правки объекта не означает автоматическую компенсацию внешних последствий.
3. **Время записи не равно времени видимости.** Описанный timestamp действия не гарантирует момент, когда изменения доступны читателю. Надёжная архитектура должна раздельно учитывать намерение, принятие, наблюдаемый эффект и подтверждение.

Это конкретные ограничения **публично описанных функций**, не обнаружение скрытого исходного кода. Они дают инженерные требования для собственной архитектуры, не доказательства физического устройства Palantir.

## Baseline replay

| Coverage | Result |
|---|---:|
| Canonical source pointers | 129 |
| Canonical observations | 112: 5 reviewed public-contract observations, 107 proposed |
| Historical publication/revision labels | 35; 94 not pinned |
| Sources with both witnessed validity bounds | 0 |
| Historical time guard on 35 pointer candidates | 0 eligible, 35 immutable-revision-unverified in this run |
| Historical claims assessed | 24 |
| Legacy unknowns and additional review-limit case | 12 + 1 (X13) |
| Documented / reconstructive / illustrative / unknown interfaces | 18 / 12 / 5 / 1 |
| Documented interfaces with proposed-only / mixed / reviewed-only evidence | 12 / 5 / 1 |
| Vendor-root source pointers | 120/129 |
| Vendor-root observations | 111/112 |
| Canonical status changes | 0 |

The 37 replays preserve every registered hypothesis ID and use a generic A/B/hybrid/different-profile/OTHER illustrative catalogue, not a fully enumerated case-specific mechanism space. The historical ledger is empty because no applicable evidence is admitted; this verifies abstention, not discrimination between the actual mechanisms. No exact historical/deployment discriminator was admitted. The executable question is whether a unique explanatory class follows in the historical scope; the answer is UNKNOWN in all 37. This does not invalidate conceptual decompositions or narrow current documentation, nor imply that a mechanism is absent. U-12 and X13 remain epistemic limits, not targets of private or security research. For 35 date/revision-labelled pointers, the temporal kernel receives no fabricated publication, availability, review or validity witness; the repeated rejection code means no verified witness was supplied to this particular guard projection, not that any pinned Git object ID is invalid. Missing fields cannot justify a historical claim. The five original reviewed observations are current document-scope records, not dated historical deployment proofs.

## New current-document overlay

Twelve official public pages were retrieved directly with HTTP 200 on the review date. The [packet](packet.json) retains URLs, exact retrieval timestamp, HTTP status, content SHA-256, normalized text digest, sections and paraphrases; it does not redistribute the source documents. Four pages correspond to existing canonical pointers (S-129/S-101/S-087/S-113); one to a previously provisional lead (L06-04); seven URLs were not in that baseline or provisional lead set. Thirteen narrowly scoped document-content propositions were reviewed against their source sections (five yes and eight no). The document semantics were manually encoded; offline replay tests inference consistency, not independent natural-language extraction. Statements 1–8 and 13 are additions to this overlay; 9–12 recheck prior scoped findings or a lead. A date printed on a currently available announcement is stored as a publisher date label, not a witnessed historic snapshot.

| ID | Public source and finding | Boundary |
|---|---|---|
| P2-O01 | [Action log](https://www.palantir.com/docs/foundry/action-types/action-log): successful decision submissions are recorded; failures are not in the same log | Not a completeness guarantee |
| P2-O02 | [Action log timestamps](https://www.palantir.com/docs/foundry/action-types/action-log): commit time does not certify exact read visibility | No cross-store timing claim |
| P2-O03 | [User edit history](https://www.palantir.com/docs/foundry/object-edits/user-edit-history): distinct from upstream data updates | Not full operational history |
| P2-O04 | [Action reverts](https://www.palantir.com/docs/foundry/action-types/action-reverts): object reversion does not itself compensate external effects | Other compensation may exist |
| P2-O05 | [Test run](https://www.palantir.com/docs/foundry/action-types/test-run): proposed Ontology changes are not applied, but outcome-related external calls can proceed after acknowledgment | No runtime probe; do not infer a fully isolated sandbox |
| P2-O06 | [Action metrics](https://www.palantir.com/docs/foundry/action-types/action-metrics): separately reports success and failure | Metric completeness/performance not tested |
| P2-O07 | [Machinery process log](https://www.palantir.com/docs/foundry/machinery/core-concepts): tracks process state changes involving source data and actions | Not universal event-store topology |
| P2-O08 | [Agent Stack](https://www.palantir.com/docs/foundry/aip/agent-stack): session-scoped task continuity | Not generic cross-session memory |
| P2-O09 | [Funnel batch pipelines](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines): replacement preparation can coexist with live serving | Not atomic cutover/recovery proof |
| P2-O10 | [Embedded applications](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application): complete refresh and optional incremental modes | No internal merge algorithm inferred |
| P2-O11 | [Ontology peering](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview): action-data sync is described as eventual | No universal local/global ACID assertion |
| P2-O12 | [Model deprecation](https://www.palantir.com/docs/foundry/model-catalog/model-deprecation): migration remains necessary for affected workflows | Does not exclude configured fallback elsewhere |
| P2-O13 | [October 2022 announcements](https://www.palantir.com/docs/foundry/announcements/2022-10): current page labels Action Log introduction October 26, 2022 | Date label only, not immutable historical availability or deployment |

For each reviewed proposition the finite document-only binary catalogue replays the manually encoded answer (TRUE/FALSE refers to the document question, not the platform). The signed closure independently reproduces that scope. A matching live-document observation still leaves an actual implementation question open. Every document-level answer depends on the same declared publisher root; the root-cut test returns one and withdrawal reopens each. Adding a same-root duplicate does not change it. This is a sensitivity demonstration, not a probability that the document is true or false. No synthetic results are entered as vendor facts.

## Acquisition planner

The focused six-question document set was retrospectively encoded as 64 possible answer vectors and five page reads, each priced at one abstract unit. Under a budget of three **modeled** readable pages, the exact policy chooses the action-log document first because it covers two registered questions, then two other pages, reducing worst residual documentary vectors to four. With failure/unavailability possible for all pages, the worst-case objective cannot guarantee progress and correctly returns STOP (64 candidates, zero cost). Actual retrieval was a batch of twelve pages; no speedup, saved time, measured cost improvement, blindness or generalization claimed. This is a planning replay, not an experiment proving EWTAR superiority.

## Consequences for independent PALPATINE design

These are proposed requirements, not additional implemented runtime features:
- Keep decision records, state history, attempt/outcome telemetry and process transitions logically distinct, linked via explicit correlation IDs and scoped versions.
- Treat preview as a separate evaluation mode, enforce an explicit side-effect policy, and retain separate external-effect/compensation records as appropriate for benign operational workflows.
- Record intended, submitted, acknowledged, observed and reconciled states separately; never infer exact visibility from a commit timestamp alone.
- Keep session context distinct from durable independently governed knowledge; unknown provenance or conflicting events must not silently become facts.
- Determine next evidence by an explicit question and expected discriminator. Acquire only authorized public artifacts. A reported feature name, dated release note or shared vendor-root document cannot alone identify a private implementation.

## Reproduce

From repository root:

```sh
python3 -B reconstruction/ewtar2-application/replay.py --check
```

[Packet](packet.json) | [Exact results](results.json) | [EWTAR 2.0 kernel](../../methodology/ewtar2/README.md) | [Original claims](../CLAIMS.json) | [Original source registry](../../evidence/source-index.json).

A second review agent independently replayed the stored result byte-for-byte, checked the five frozen input hashes, and re-read the timestamp, reversion and preview contract distinctions in their public primary documents. It found no status promotion or substantive mismatch in the reviewed scope. This is separate internal review, not external peer review. This exploratory application is not the independent final program review. It does not complete Stage 16 or establish a real-world EWTAR performance advantage. Prior canonical data, old 17 models and existing review status are preserved. Future investigation should focus on immutable publication versions, exact validity and independently generated observable contracts, not on private systems.

## 2.8 append-only provenance supplement / Дополнение о происхождении

The historical `packet.json` and `results.json` remain byte-identical to public 2.7. The [versioned receipt](provenance_receipt_v1.json) fixes both file digests, the canonical packet digest and the complete canonical record/source digest pairs for five inherited reviewed observations and thirteen overlay observations. It separately binds each overlay question, stated scope and paraphrase. The [guard](provenance_guard.py) checks exact frozen bytes and exact receipt fields, including record revisions; dictionary key ordering is normalized only for these JSON records. The callable historical replay rejects altered input as well as a changed file. Both default and `--check` invocations now verify rather than overwrite frozen results. This is a byte-identity and lineage check, not an external attestation, a proof of document truth or an independent source reread.

Each receipt preserves the recorded date, capture metadata and locator where known, publisher root and reported source/marker digests. The historic capture-normalization procedure and original reviewer or review-event identifiers were not recorded in these fields; the supplement explicitly records those gaps rather than fabricating identities. The underlying source bytes are not reproduced here. For subsequent newly reviewed records, assign an authentic reviewer/event ID (a stable pseudonym or role-bound identifier if appropriate), dated exact artifact/version and access method, explicit scoped proposition/question, canonical observation and source digests, normalization algorithm/version and byte domain, and predecessor/supersession references. Append a new record for corrections; never silently replace a historical packet or a reviewer receipt. A missing lawful source copy, unavailable stable version or unknown review identity must remain explicitly unavailable. The receipt is linked to the published [2.7 revision](https://github.com/alfareroelfarero/palpatin/tree/75d4b4ae0b9a67fea6c4791dccd77b5a8a412f69), not a newly created source review.

**P2-O01 scope clarification (internal public-document recheck, 31 December 2026).** The [Action Log primary documentation](https://www.palantir.com/docs/foundry/action-types/action-log), sections “When to use the action log”, “Where to configure the action log” and “Limits and constraints”, distinguishes successful submissions through configured action types from edits made outside the action-type path; logging is not retroactive. The precise positive paraphrase is therefore: *an enabled/configured action log records eligible successful action-type submissions from the point of configuration*. It does not record every edit, prior submissions, or unsuccessful actions. The original narrow negative answer (failed submissions are not in the same log) is unchanged. The external source recheck used a search-rendered public page from the same vendor root, with no immutable historic snapshot, raw-byte verification or external human reviewer. This qualification is appended without changing P2-O01's original record, digest or inference result.

**Научные ограничения остаются открытыми.** В исходном наборе 120/129 указателей и 24/24 зарегистрированных наборов источников гипотез относятся к одному консервативному корню издателя; 0 исторических наблюдений допущено для установления уникального механизма. Из 18 связей категории DOCUMENTED_CONTRACT двенадцать основаны только на предложенных наблюдениях (не независимая проверка). Неблайнд-контроли дали одинаковый результат для EWTAR и базового подхода: 14/20 Marquez и 9/12 точных контрактных вопросов. Следующие научные этапы требуют независимого датированного источника там, где он законно доступен и соответствует вопросу, и заранее зарегистрированного слепого сравнительного испытания на нескольких известных системах с технически разделёнными ролями, одинаковым бюджетом и измерением точности, покрытия и затрат. Это не выполненные внешние исследования; ни преимущество метода, ни закрытая реализация не установлены.

Verify locally (read-only; tests use temporary directories only):

```sh
python3 -B reconstruction/ewtar2-application/provenance_guard.py --selftest
python3 -B reconstruction/ewtar2-application/replay.py --check
```
