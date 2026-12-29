# PALPATINE — offline research exhibition / Локальная интерактивная экспозиция

**Stage 15, revision 1.16.** This is an offline HTML research exhibit for local review. It is not a deployed page on Alfarero, a vendor implementation, a service connected to real systems, or evidence of internal architecture. Open [the standalone HTML](index.html) after downloading the project. GitHub may show its source rather than execute HTML. No public hosting, real order, network connector, credentials, storage or external action is required.

- Follow all 18 T01–T18 steps of the fictional CARTON-DEMO workshop. Stop freezes trace navigation; reset returns to T01. All controls change local in-memory view state only.
- Compare WAIT versus the hypothetical SIMULATED_SPLIT of the same order. At h96 WAIT stock = 960 and accumulated unmet demand = 240; SPLIT stock = 720 and unmet = 0. No cost, supplier feasibility or actual effects asserted.
- Explore all 519 graph records and 526 directed relations by layer, artifact-time scope, epistemic kind, status, claim neighborhood and text. Exact canonical IDs, typed scope, root and locators are shown; public URL fields are omitted in the display projection. Relations are not network calls or hidden mechanism proofs.
- See 17 documentary historical events and 37 canonical/sidecar claim-or-question cards, with alternatives and falsifiers. The displayed selector for the 24 registered claims is complemented by the full text fallback including 12 questions and X13. Date of reported event, artifact publication, and retrieval are not deployment dates.
- Both interface languages and themes; self-contained no-JS text fallback (all steps, checks, typed records and edges), existing atlas G01 SVG retains its original meaning and quality.

## Verification and artistic direction

Original CSS informed by Alfarero's observed dark/light stone and copper palette, with restrained movement and scalable semantic controls. No production site files republished, copied imagery or hosted fonts. See [visual QA](visual_qa.md) and [integration handoff](integration_handoff.md). The inline CSP pins all four script hashes and denies connections and form actions. The data projection copies the existing public research records while omitting external URLs; the source registries remain authoritative and unchanged.

From repository root:

```sh
python3 docs/exhibition/build_preview.py --check
python3 docs/exhibition/validate_exhibition.py
python3 docs/exhibition/validate_exhibition.py --self-test
```

Generate a fresh offline copy for viewing:
```sh
python3 docs/exhibition/build_preview.py --output /tmp/palpatine-exhibition.html
```

The reproducibility checks are Node/std-library Python structural and finite arithmetic checks; they do not establish browser compatibility, field performance, actual source independence, or closed system correctness. Real browser and assistive-device checks remain NOT_RUN in this environment. No modification to alfarero.tech is implied by preserving this local source within the research repository.
