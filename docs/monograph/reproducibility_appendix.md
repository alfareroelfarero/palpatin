# Reproducibility appendix / Приложение воспроизводимости

**Input audited:** PALPATINE 1.14, local content snapshot dated 2026-12-29; historical hypothesis cutoff 2026-08-23 and source review 2026-12-27 are separate dates. The public predecessor checked during the editorial programme was repository revision `417b90586fbae7a7ae41c461e974e2668f7adbdf` (1.11), **not** a public revision identifier for local 1.14 or 1.15. This appendix concerns only lawful public-source records and independently authored, bounded civilian models. Neither proprietary vendor execution nor a new empirical comparison is involved.

## A. Frozen inputs and environment

| Input | Exact verification |
|---|---|
| 1.14 inventory, including root lock | 670 regular files; canonical sorted path→SHA-256 map digest `5e0bd6f6eb7efd5ea8b3b43e473f4810788f8a45c30b7c776136d0f0df97c2e9` |
| Content inventory excluding root lock | 669 files; digest `7364a18a5a5330a800723cb4757a03b282f6b4f17efde132a03de181c35591c2` |
| Detached raw root-lock SHA-256 | `58f863c141c616c8503829919a51ac265e2f0515d03b3d461ea08319d3bc58d1` |
| Platform used for the fresh local validation | Debian GNU/Linux 13 (trixie), x86_64; Python 3.12.16; Node.js v24.24.0; jsonschema 4.26.0 |

The inventory digest is SHA-256 of UTF-8 compact JSON (`sort_keys=True, separators=(",",":")`) of the path→SHA-256 dictionary; it is not the raw root-lock file digest, and it is not a Git commit. The input inventory was compared independently with the 1.14 handoff and retained external manifest. Later candidates necessarily have their own digests. The [release integrity procedure](../repo-engineering/README.md) explains the distinction; the [root lock](../../repo_manifest.json) in a later candidate describes that candidate, not the historical input.

Run trusted scripts with reviewed dependencies already present. The only required external Python distribution for schema validation is pinned in [requirements.txt](../../methodology/validator_tests/requirements.txt); install it in a separate environment if necessary. Record runtime versions:

```sh
python3 --version
node --version
python3 -c 'from importlib.metadata import version; print(version("jsonschema"))'
```

## B. Run the integrated local checks

From the repository root, using a fresh temporary directory outside the snapshot:

```sh
work=$(mktemp -d)
python3 scripts/validate_all.py --log "$work/validation.json"
```

This invoker makes a hash-verified disposable copy; executes named, explicit local checks; saves command, outcome and relevant output digests; checks original and temporary copy inventories for mutation. It does not install dependencies, access a real vendor, publish, or run GitHub CI, and is not an OS-level network/sandbox guarantee. Missing prerequisites are reported as NOT_RUN or FAIL, never as success.

For the exact **historical 1.14** snapshot, an independent holder of those pins can additionally reproduce the executed verification:

```sh
work=$(mktemp -d)
python3 scripts/validate_all.py --log "$work/validation.json" \
  --release-content-digest 7364a18a5a5330a800723cb4757a03b282f6b4f17efde132a03de181c35591c2 \
  --release-manifest-sha256 58f863c141c616c8503829919a51ac265e2f0515d03b3d461ea08319d3bc58d1
```

Do not pass 1.14 pins to a newer snapshot: use its independently retained expected digests or first verify its release lock. A self-consistent manifest alone proves neither external truth nor origin. Use the complete runner rather than counted aggregation of overlapping unit checks.

## C. Targeted reproduction on a disposable snapshot

The commands below are diagnostics, not addends to the integrated-test count. Some validators regenerate a file to compare bytes, so run them only in a clean disposable copy. In this example the current directory is the repository root; the source inventory must already have been verified as regular files, without private or untrusted payloads.

```sh
work=$(mktemp -d)
python3 scripts/release_manifest.py zip --output "$work/snapshot.zip"
python3 -m zipfile -e "$work/snapshot.zip" "$work/snapshot"
cd "$work/snapshot"
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/validate-investigation.py
# Schema consistency, temporary sidecar and guards (no original record edits)
python3 methodology/validator_tests/check_rules_schema.py
python3 methodology/validator_tests/migrate.py . "$work/ewtar-sidecar.json"
python3 methodology/validator_tests/validate.py "$work/ewtar-sidecar.json" --baseline .
python3 methodology/validator_tests/test_guards.py . "$work/ewtar-guards.json"
# Original bounded replay, exact byte comparison and nine supplemental replays
node research/unified-core-run-suite.mjs > "$work/model-suite.json"
cmp "$work/model-suite.json" evidence/model-replay-local.json
python3 research/formal-audit/validate_formal_audit.py
python3 research/formal-audit/test_formal_guards.py
# Frozen exploratory comparison: validates/recounts records, not predictions anew
python3 methodology/benchmark-control/validate_benchmark.py
python3 methodology/benchmark-control/test_benchmark_guards.py
# Fully local fictional scenario acceptance
python3 docs/agent-lifecycle/scenario_tests/palp_10_06_oracle.py docs/reader-paths/scenario_fixtures.json
python3 docs/agent-lifecycle/scenario_tests/palp_10_06_acceptance.py .
```

Independent Stage 14 numerical recount (from repository root, copy or original read-only):

```sh
python3 docs/monograph/stats_recount.py . > "$work/monograph-recount.json"
cmp "$work/monograph-recount.json" docs/monograph/stats_recount.json
```

Further raw logs for a new local model invocation can be produced using `python3 research/formal-audit/replay_driver.py . "$work/new-model-run"`. Wall time will vary; it is not a performance benchmark. Do not copy model outputs over canonical saved records.

## D. Exact artifact guide

| What to inspect | Input, output and boundary |
|---|---|
| Documented contracts vs hypotheses | [Source index](../../evidence/source-index.json), [observations](../../evidence/observations.json), [claims](../../reconstruction/CLAIMS.json), [canonical unknowns](../../reconstruction/UNKNOWNS.md). Source-access status, evidence-admission state and claim status are distinct. |
| Review transitions, graph and dates | [EWTAR specification](../../methodology/EWTAR_SPEC.md), [transition rules](../../methodology/claim_transition_rules.json), [provenance graph](../../reconstruction/provenance/evidence_graph.json), [timeline](../../reconstruction/provenance/historical_timeline.json). Edges do not identify a hidden physical deployment. |
| Formal model assumptions | [Audit](../../research/formal-audit/README.md), [model inventory](../../research/formal-audit/model_inventory.json), [replay manifest](../../research/formal-audit/replay_manifest.json), [theorem conditions](../../research/formal-audit/theorem_assumptions.md), [counterexamples](../../research/formal-audit/counterexamples.md), [finite cycle enumeration](../../research/formal-audit/supplemental/lead_cycle_characterization.json). MODEL_RESULT and OWN_DESIGN only. |
| Packet-constrained control | [Protocol](../../methodology/benchmark-control/blind_protocol.json), [frozen questions](../../methodology/benchmark-control/questions_frozen.json), [frozen reader packet](../../methodology/benchmark-control/reader_packet_frozen.json), [warrant rubric](../../methodology/benchmark-control/warrant_key_frozen.json), [frozen predictions](../../methodology/benchmark-control/predictions_frozen.json), [static key](../../methodology/benchmark-control/ground_truth.json), [scored rows](../../methodology/benchmark-control/scored_rows.json), [separate synthetic fixture](../../methodology/benchmark-control/synthetic_truth.json), [reported comparison](../../methodology/benchmark-control/benchmark_report.md). |
| Fictional carton workshop | [Fixture](../../docs/reader-paths/scenario_fixtures.json), [18-step trace](../../docs/reader-paths/scenario_trace.json), [local acceptance result](../../docs/agent-lifecycle/scenario_tests/acceptance_result.json), [subset](../../docs/agent-lifecycle/executable_subset.json). No real order, external effect, production authorization or LLM call. |
| Editorial integrity | [Public candidate scan](../../scripts/repository_engineering/scan_public_candidate.py), [strict local links](../../scripts/validate_links.py), [frozen data locks](../repo-engineering/data_registry_lock.json), [paired README parity](../editorial/translation_parity.json). Pattern checks and local syntax are not a complete rights, secrecy, or semantic translation audit. |

## E. Observed verification and negative cases

A fresh run on 29 December 2026 using the exact 1.14 pins above completed with **42/42 named checks PASS, 0 FAIL, 0 NOT_RUN** (31.192239 s observed wall duration; not a benchmark). Original and disposable-copy inventories both remained unchanged, matching all 670 input hashes. Runtime matched the recorded Node and jsonschema versions. The runner verified 129 source pointers, 112 observations (5 reviewed, 107 proposed), 24 claims and 12 canonical unknowns; migration reports zero new review events. These counts describe the corpus, not independently verified mechanisms.

| Selected executed check family | Observed result / scope |
|---|---|
| Epistemic transition rules and guards | 49 conditional pairs represented; 31/31 fixture controls (9 allowed, 22 invalid rejected). |
| Provenance and timeline | 519 nodes, 526 edges, 36 explicit gaps and zero direct vendor-mechanism proofs; 16 graph and 9 temporal negative controls; 3 overlay controls. |
| System representation and falsification | 15/15 and 18/18 negative guards respectively; no claim promoted. |
| Bounded model replay | 17/17 original suite results, exact stored stdout SHA-256 `09f83000ef33049dc194010c41b7ef45cdf8a3c8ee4f13ba7e5b22559f0a6904`; 19 declared integrity checks; nine supplemental parsed replays; 12/12 negative integrity/scope guards. |
| Comparator record preservation | 16 frozen hashes, 50 scored rows, 910 independently recomputed fields, four separate toy fixture records; 12/12 invalid record changes rejected. |
| Fictional scenario | 18 transitions, 27 negative rules represented, 34 proposed alternatives; 31/31 local acceptance cases with 421 protected files unchanged, 25 malformed tool-schema cases rejected; 194 arithmetic oracle states/50 checkpoint values. |
| Editorial, release and data locks | 158 protected records (157 byte-identical with one explicitly recorded historical metadata redaction), zero new canonical review events; 34 invalid lock changes rejected; 32 release-lock fixtures (8 accepted, 24 rejected); 20 bilingual blocks and 44 metrics, 10 invalid projections rejected. |

The full run log belongs to the stage audit bundle rather than the canonical evidence register. It records individual subprocess status, command, duration, output digest and tails; these numbers are overlapping diagnostics, not a sum of independent empirical tests.

The inherited bounded four-literal study exhaustively enumerates 4,096 loop-free directed graphs, 65,536 initial graph/seed cases, 131,072 single-seed retractions (196,608 comparisons), 17,668 unsupported warm results, and zero recorded cold-oracle mismatch. These counts apply to the finite positive-unary-rule problem, not vendor incident rates. The model rereplay is exact, not an independent external scientific validation.

The comparator was Marquez 0.50.0 at pinned public revision `4984ca939b3a6f59e1092c6397702eb1e53ff1cc`; the [existing report](../../methodology/benchmark-control/benchmark_report.md) describes the 21 selected OSS units (20 known static key entries, one unresolved P18). All 25 predictions per reader (including four separate synthetic controls) were frozen previously. The fresh validator recounts 50 rows and recomputes 910 independent metric fields; it also reruns the toy synthetic fixture. It does not elicit fresh model predictions or execute Marquez. Both arms have 14 correct issued known-key answers, zero wrong issued answers, six known-key abstentions plus one unresolved key, 14/20 correct among known keys, 14/14 among issued known-key answers, and 21/21 warranted regarding the visible packet (7 warranted UNKNOWN). The four synthetic units are separate (2/4 correct, two warranted UNKNOWN). `PACKET_CONSTRAINED_NOT_BLIND`: no verified technical isolation, comparable time/token budgets or naïveté; no observed gain, no inferred equivalence/superiority. The denominator for conditional accuracy among issued answers differs from all-known-key exact accuracy.

A passing negative guard means **expected rejection or containment occurred for a constructed invalid case**: e.g., altered historical claim/source status; illegal promotion; unsupported root or backdated scope; mutated packet, prediction freeze or key; malformed tool shape; forbidden production effect; release lock mismatch; missing local anchor. This is a local implementation verification, not evidence that the actual vendor has those safeguards.

## F. Limits and next replication

NOT_RUN in this replication: new predictions/independent adjudication of comparator items, truly blinded study, new multiple-control-system benchmark, live proprietary runtime, real human usability, live GitHub/CSS, independent external CI and external links re-fetch. No new canonical observation is admitted. No external publication, DOI assignment or rights clearance is inferred. Matching execution and hashes are necessary for reproducibility of the represented artifacts, not sufficient for the truth, novelty, deployment, independent origin, legal use or general validity of their content.

**Русское резюме.** Для точной воспроизводимости сохраняются версия входа, независимый SHA-256-манифест, окружение, исходники экспериментов, зафиксированные данные и отчёт запуска. Проверка выполняется только локально на одноразовой копии. Отрицательный тест успешен, если ошибочный случай отклонён/локализован ожидаемым образом. Результаты эксперимента на Marquez пересчитаны по уже зафиксированным ответам, это не новый слепой эксперимент и не доказательство превосходства. Синтетические и OSS-единицы не объединяются; математические выводы относятся к явно ограниченной модели. Для следующего независимого исследования нужно заранее закрепить несколько контрольных систем, критерии кодового ключа и обоснованности, технически изолировать роли, сравнять бюджеты и отдельно учитывать ошибки и воздержания.
