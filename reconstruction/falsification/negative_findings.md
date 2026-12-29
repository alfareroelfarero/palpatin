# Negative findings — documentary scope only

A stronger interpretation can be contradicted by a public document without refuting the actual registered hypothesis. No vendor runtime was exercised and none of these implies the opposite mechanism is deployed. Proposed leads remain unadmitted. All sources share a conservative vendor root.

## N06-01 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Every documented schema replacement must suspend live serving throughout preparation.
- **Counterevidence:** The documented batch replacement may be prepared while live serving continues.
- **Limit:** No proof about atomic reader switch, crash recovery or other modes.
- **Source:** [S-101](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) · Live and replacement Funnel pipelines; rendered L562–575 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-009, U-02

## N06-02 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** All described Apollo environments require a single unique target version.
- **Counterevidence:** The documented general model allows plans constrained by admissible release/configuration states rather than a unique target.
- **Limit:** A particular configuration may permit only one version; no rollout or artifact internals verified.
- **Source:** [S-052](https://www.palantir.com/docs/apollo/core/overview) · Technical overview; Hubs, rendered L185–195 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-019, U-10

## N06-03 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Configured action-data peering universally guarantees immediate cross-enrollment visibility.
- **Counterevidence:** Action-data synchronization is documented as eventually consistent with retry of unacknowledged changes.
- **Limit:** No claim about atomicity of a local action or all other stores.
- **Source:** [S-113](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview) · Action data peering, rendered L1408–1421 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-023, U-04, C-020

## N06-04 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** The described embedded Ontology mode requires deltas in every configuration.
- **Counterevidence:** The document distinguishes default full selected-object sync from optional diff sync.
- **Limit:** No inference about conflict resolution, actual deployment or other offline modes.
- **Source:** [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) · Use application offline/configure sync, rendered L316–353,384–399 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-020, U-09

## N06-05 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** All configured actions in documented embedded Ontology apps can be performed offline.
- **Counterevidence:** The described configuration includes actions requiring online access.
- **Limit:** Not a denial of supported local edits.
- **Source:** [S-087](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application) · Develop application / use offline, rendered L316–353,384–399 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-020, U-09

## N06-06 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Resource queues cover all compute workloads and cap total spending.
- **Counterevidence:** Documented exceptions and scope distinguish queue limits from cost caps.
- **Limit:** No underlying scheduling algorithm established.
- **Source:** [S-119](https://www.palantir.com/docs/foundry/resource-management/resource-queues) · Compute types, rendered L320–330 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-010, C-011, U-03

## N06-07 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** The documented indexing retention mechanism guarantees a fixed hard deletion deadline.
- **Counterevidence:** The FAQ describes a best-effort retention behavior without a time guarantee.
- **Limit:** Not proof deletion never happens or other policies lack deadlines.
- **Source:** [S-100](https://www.palantir.com/docs/foundry/object-indexing/faq) · Indexing FAQ, rendered L594–597 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-021

## N06-08 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Unmigrated workflows universally continue via automatic fallback through model retirement.
- **Counterevidence:** The description says affected unmigrated workflows can fail until changed.
- **Limit:** Conditional or developer-configured fallback remains possible elsewhere.
- **Source:** [L06-04](https://www.palantir.com/docs/foundry/model-catalog/model-deprecation) · Model deprecation, rendered L172–200 · 2026-12-29; PROVISIONAL_NOT_ADMITTED
- **Related subjects, not refuted claims:** C-024, U-06

## N06-09 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Chatbot Studio universally avoids context overflow through seamless compaction.
- **Counterevidence:** The documented overflow mode can require opening a new session.
- **Limit:** No denial of other context assembly mechanisms or products.
- **Source:** [L06-02](https://www.palantir.com/docs/foundry/chatbot-studio/core-concepts) · Context window, rendered L209–211 · 2026-12-29; PROVISIONAL_NOT_ADMITTED
- **Related subjects, not refuted claims:** U-05, C-015

## N06-10 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** The described managed cloud guarantees homogeneous customer-source and platform-metadata backup responsibility.
- **Counterevidence:** The document separates platform metadata recovery and customer source responsibilities.
- **Limit:** No proof of actual restore or global deletion acknowledgement.
- **Source:** [S-121](https://www.palantir.com/docs/foundry/security/disaster-recovery) · Disaster recovery, rendered L175–183,189–203 · 2026-12-29; EXISTING_CONTEXT
- **Related subjects, not refuted claims:** C-021

## N06-11 — REFUTED_SCOPED_DOCUMENTARY_ONLY
- **Stronger proposition:** Every organization's exported audit data necessarily includes all environment events.
- **Counterevidence:** The documented export is attribution-scoped, not synonymous with the full environment archive.
- **Limit:** No conclusion that security logging is absent or about real completeness, tamper evidence or retention.
- **Source:** [L06-07](https://www.palantir.com/docs/foundry/security/audit-logs-overview) · Audit log attribution, rendered L350–354 · 2026-12-29; PROVISIONAL_NOT_ADMITTED
- **Related subjects, not refuted claims:** X13, C-017

## Null results
No visual verification of the Highbury screenshot: root tool returned inaccessible S031, specialist had indexed transcription only and Q2 screenshot failed. Name lead remains provisional. On all 37 subjects mechanism identification remains insufficient. No result is not proof of absence.
