# Release-readiness checklist / Контроль готовности релиза

This checklist is a **procedure**, not an assertion that a particular future release passed. The stage-12 report records actual local runs and limitations. The repository currently has no assigned open-source licence; do not infer one from public access.

## Rights and provenance boundary / Права на материалы

**Public research, not a licensed open-source distribution.** No project-wide reuse licence has been assigned by the owner. Public access and byte-integrity checks do not grant rights to redistribute, relicense or extract third-party material. This is a status inventory, not a completed legal clearance.

**Публичное исследование, а не дистрибутив с открытой лицензией.** Владелец не назначал единой лицензии на повторное использование проекта. Общедоступность и проверка целостности не дают разрешения распространять, перелицензировать или извлекать чужие материалы. Это инвентаризация статусов, а не завершённая юридическая проверка.

| Artifact / Материал | Provenance and current status / Происхождение и статус |
|---|---|
| Research models, diagrams and independently proposed contracts / Модели, схемы и авторские проектные контракты | Generated or authored project artifacts; see [editorial review](../editorial/editorial_review.md) and [repository engineering](README.md). Their reproducibility and declared origin are traceable; rights clearance and a reuse licence are not established. / Происхождение и воспроизводимость прослеживаются; правовая проверка и лицензия на повторное использование не установлены. |
| Light/dark throne artwork / Обложки с троном | Two approved local WebP assets are described in [editorial review](../editorial/editorial_review.md); [hygiene scanner](../../scripts/repository_engineering/scan_public_candidate.py) checks file structure, not creative provenance or permission. Art rights are unverified. / Проверены структура файлов и их сохранность, а не происхождение изображения и права; права не подтверждены. |
| Third-party document-derived observations and citations / Наблюдения и ссылки на внешние документы | [Source index](../../evidence/source-index.json) and [observations](../../evidence/observations.json) retain locators, scope and access status; these are not a permissions register. Preserve citations and bounded paraphrases; do not infer a licence from access. / Реестры фиксируют источники, границы и доступ, но не права. Сохраняйте ссылки и ограниченные пересказы; не выводите лицензию из доступности. |
| External repositories used for comparison / Внешние репозитории в сравнении | [Editorial comparison](../editorial/repository_comparison.md) cites pinned public READMEs; [Marquez control](../../methodology/benchmark-control/freeze_manifest.json) records the inspected project's Apache-2.0 licence only. Neither implies PALPATINE is licensed under those terms. / Цитируемые редакции закреплены; лицензия Marquez относится только к исследованному проекту, а не к PALPATINE. |

Before granting reuse rights or distributing third-party content, establish ownership and permission separately; record source, author/publisher, licence or permission basis, attribution, material scope and unresolved questions. Do not silently add a licence or invent ownership. / Перед предоставлением прав или распространением чужих материалов отдельно подтвердите правообладателя и разрешение, зафиксируйте источник, автора/издателя, условия и ограничения, атрибуцию и неизвестное. Не добавляйте лицензию и не приписывайте права без подтверждения.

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
