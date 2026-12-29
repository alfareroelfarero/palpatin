# Visual and accessibility QA / Проверка интерфейса

Checked 29 December 2026 on this research prototype, not on a new deployment.

- Design read-only review of the existing Alfarero root and published stylesheet; two original palette variants, layered stone/copper treatment; 74 solid-color pair checks plus 7 design-rule checks passed. Independent accessibility checker: 24 evaluated static groups, 80 solid-color token checks, no defects in those evaluated groups. User-facing translation keys are paired, while canonical source extracts remain labeled in their original wording.
- 4 local static fallback excerpts rendered through PyMuPDF Story at 360 and 1024 pt, both palettes, 224 text spans, zero horizontal out-of-bounds. This renderer uses an adapted palette and static header/introduction/checkpoint table, not a browser screenshot of the interactive app.
- 22 reducer/structure checks and 14 custom DOM API emulation controls passed, including initialization, 18 navigation steps, stop/reset, theme/language, exact fixture values, record lookup, graph selection without focus theft, explicit drawer focus and Escape return, missing-module fallback. This is JavaScript emulation, not real browser keyboard or visual evidence.
- 1003 simulator assertions, 31 graph query checks, 20 static security groups, four security negative controls. The integrated gate separately verifies exact HTML projection, script hash policy and five rejection controls. One-pass chart timeline replaces 97 repeated prefix computations; all 194 rows match. Node local microbenchmarks, not FPS/CWV.
- Actual browser executable missing from the shell; attempted cloud-browser loopback preview returned connection refused. Therefore viewport matrix for actual Chromium/Firefox/Safari, computed reflow, touch, assistive technology, live reduced-motion and network-offline lifecycle remains NOT_RUN. The local renderer and DOM emulation do not substitute for those checks. No external Site and no server deployment created.

All data remain synthetic or explicitly scoped public research records. Source time is not deployment validity; no vendor mechanism proved by the exhibition.
