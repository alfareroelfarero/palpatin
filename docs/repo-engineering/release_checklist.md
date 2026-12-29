# Release-readiness checklist / Контроль готовности релиза

This checklist is a **procedure**, not an assertion that a particular future release passed. The stage-12 report records actual local runs and limitations. The repository currently has no assigned open-source licence; do not infer one from public access.

## Local preparation

- [ ] Pin the exact preceding local candidate archive, external path/hash inventory, detached digest and public main SHA separately. Confirm the latest actual public head using an authorized read and preserve it; never guess a SHA.
- [ ] Work in a separate candidate directory. Confirm all inherited files/IDs/anchors and historical review statuses survive. Document each reviewed change/addition. No raw private dialogue, archive identifier, restricted commercial materials, secrets, cache, temporary report, downloaded external repository or unapproved image/content in candidate.
- [ ] Audit source rights and visual rights; retain primary-source references and access limitations. Do not assign a licence, imply permission, or copy protected vendor code/material. Content redaction and rights audit are separate from file-name/inventory guards and cannot be inferred from hashes.
- [ ] Run the local integrated validation suite; record command, environment, actual results and explicit NOT_RUN where dependencies or permission are absent. Check link targets, fragments, bilingual parity, figure alt/scope/status, JSON/graph contracts, negative controls and exact model replay. Do not describe a local run as GitHub Actions/CI or vendor testing.
- [ ] Ensure generator outputs are deterministic and canonical research files unchanged except for specifically reviewed/approved migrations. No new scientific confirmation inferred from presentation or synthetic proof.
- [ ] Review the delta against the pinned preceding manifest. Generate [repo_manifest.json](../../repo_manifest.json) last using the [release tool](../../scripts/release_manifest.py) and [migration instructions](migration_plan.md); verify it against the retained prior inventory. Re-verify standalone pinned content SHA and detached manifest SHA.
- [ ] If packaging, create ZIP outside the candidate. Confirm members are sorted, exact normal files plus the manifest, no root .git/private/log/temp/backup artifacts, fixed date/mode and CRC validity. Save archive SHA, manifest SHA and full path inventory separately. No self-referential digest. All artifacts must match the candidate subsequently submitted for approval.

## Separate owner-authorized publication (not run by stage 12)

- [ ] Receive explicit permission for the final **exact** candidate to update the verified existing main, not a blanket authorization for subsequent candidates.
- [ ] Read fresh main head, compare to agreed base, inspect all changed paths and modes against the candidate and approval. If changed unexpectedly, stop and resolve rather than overwriting work. Verify the proposed remote tree against the locked candidate byte hashes and complete path set before updating the ref.
- [ ] Commit with existing main as parent, fast-forward only; no force, history rewrite, extra branch, GitHub workflow, tag or GitHub Release unless separately authorized. Do not publish private QA artifacts. Confirm new main head, parent and entire tree after update.
- [ ] Preserve previous SHA and approved release artifact; communicate exact published result. If remediation needed, prepare a new revert/forward commit as described in the migration plan, not an unauthorized restore of the old ref. Revalidate and obtain separate owner approval for that correction.
