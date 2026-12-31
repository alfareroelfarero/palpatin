# EWTAR 2.0 — local open-source observable-contract pilot

**EXECUTED_EXPLORATORY / NOT_BLIND / SHARED_AUTHOR.** This is a fixed 12-unit contract-conformance pilot across three installed open-source systems, not a reconstruction of hidden implementation topology, not a Palantir experiment, and not an independent LLM or human comparison. It is separate from the authored synthetic world benchmarks and historical Marquez pilot.

## Version-matched sources and protocol

The primary-source packet consists solely of the installed API docstrings and built-in Git command help corresponding to the actual local binaries. No online docs retrieval, source-code inspection, network queries, or private access were required. Exact environment:

- **CPython queue:** 3.12.16
- **CPython sqlite3 wrapper / SQLite:** 3.12.16 / 3.55.0
- **Git:** git version 2.56.1

Public source locators (locally installed docs, exact runtime versions):
- `Q-get`: `queue.Queue.get_nowait.__doc__`, text SHA-256 `5c90633bc9cbeed8f3af4e2bf81922c85be6f2f36fe8ffa2f027b08326091199`.
- `Q-put`: `queue.Queue.put_nowait.__doc__`, text SHA-256 `f8ebab7b25860414cbcc60f14cbca8e3f11813df80474b74a7f16dbb9d6ab18f`.
- `Q-done`: `queue.Queue.task_done.__doc__`, text SHA-256 `9f9ab1eac52c09214a1b3c344be95e8ce03cf28b699ab923ff420dfacc8a8c26`.
- `Q-class`: `queue.Queue.__doc__`, text SHA-256 `29faaaf0f50e11777e7cc358e68c19a2fa2da6f05d038a357da5d02a308baea7`.
- `S-connect`: `sqlite3.connect.__doc__`, text SHA-256 `bc641942e6f00cb328df3d52b6a743861397e1b71004911a2536645496e7ce5f`.
- `S-close`: `sqlite3.Connection.close.__doc__`, text SHA-256 `cbb3d9e7caa7c6f56220d5d0b6ecf1bf78b3725c105095d62d6e950b9d5f08bf`.
- `S-rollback`: `sqlite3.Connection.rollback.__doc__`, text SHA-256 `679ec1deb0cad126cc220f74a5a22e5b9484046f81c44b3d3d26724a71a630ba`.
- `S-commit`: `sqlite3.Connection.commit.__doc__`, text SHA-256 `07df929dcf73a94006291840d8a5d442a1bf16e029461f6cbdf6ba08f5c7b471`.
- `S-execute`: `sqlite3.Connection.execute.__doc__`, text SHA-256 `9a565c579d9a4d78342f3a873ce8c5646c579494d808c6d4ca22444567e524a9`.
- `G-init`: `git init -h (built-in help)`, text SHA-256 `167d6f7d600ab8b90ba45fe7e00e8629398c40245eb7634f5586cc0ac26f2019`.


There are two Boolean alternatives per atomic question, explicit version and fixture scope, an exact source anchor, and a discriminator. The warrant rubric and candidate forecasts were fixed **before invoking the new runtime tests**, but the same researcher selected questions and authored both the cautious baseline forecast and the signed-rule encoding for the actual EWTAR 2.0 `grounded.derive` solver. The source-anchor names in this pilot are provenance witness labels, not independent source roots or probability votes; same-package documentation shares a common authoring lineage. The encoding is manual, not a raw-text parser or autonomous hypothesis generator. The rubric is author-proposed rather than independently adjudicated. Prior familiarity and accessible script code prevent a blindness claim.

- Frozen packet, warrant rubric, encoding and outputs: 2026-12-31T05:38:43.061967+00:00.
- SHA-256 of exact canonical freeze bytes: `9bd4118003618bde65d3fb29901b2d02eca02dd6510e523961a109c848330058`.
- SHA-256 of `grounded.py` used for forecast freeze and checked before runtime: `bff5f58bedc5088bd8fad42d6900c00064cc4f22f2d64b4e9ea8c997e36b8643`.
- SHA-256 of pilot script: `3fdd7c75b3f1d31c8969063eec43753caa80e28811efc0c21584dd805e517697`.
- Runtime evaluation: 2026-12-31T05:38:49.439894+00:00.
- Both arms received the same fixed packet and requested zero extra evidence. Time/token/manual-authoring budget was not equalized or independently metered. The 0.020164 s recorded is elapsed runtime-test execution only (one local run), not a method speed comparison.
- All truth tests executed only local queue operations, temporary SQLite files and isolated temporary Git repositories with empty templates, disabled global/system config, no credentials or remote access. No truth key was inspected or test executed before freeze; the same author later ran all checks. This is chronological local freeze, not independently authenticated preregistration.

## Results

| Unit | Proposition (exact fixture scope) | Warrant | Runtime truth | Cautious baseline | EWTAR 2.0 |
|---|---|---|---|---|---|
| Q1 | Queue(maxsize=1) with no items raises Empty on get_nowait() | EXPLICIT / TRUE | TRUE | TRUE | TRUE |
| Q2 | Once Queue(maxsize=1) contains one item, a second put_nowait('b') returns successfully | EXPLICIT / FALSE | FALSE | FALSE | FALSE |
| Q3 | After exactly one put/get and one task_done, a second task_done raises ValueError | EXPLICIT / TRUE | TRUE | TRUE | TRUE |
| Q4 | Base Queue returns 'a' before 'b' after sequential put('a'), put('b') | UNDERDETERMINED / UNKNOWN | TRUE | UNKNOWN | UNKNOWN |
| S1 | Closing file-DB connection with an explicit uncommitted insertion commits it implicitly | EXPLICIT / FALSE | FALSE | FALSE | FALSE |
| S2 | Explicit rollback restores zero rows after one insertion into pre-existing empty table in a pending transaction | INFERABLE / TRUE | TRUE | TRUE | TRUE |
| S3 | An explicit commit of one insertion into a file DB leaves one row visible after closing and reopening the same file | INFERABLE / TRUE | TRUE | TRUE | TRUE |
| S4 | Default SELECT 1 fetchone result is a tuple | UNDERDETERMINED / UNKNOWN | TRUE | UNKNOWN | UNKNOWN |
| G1 | Successful git init --bare creates a repository whose is-bare-repository observable is true | EXPLICIT / TRUE | TRUE | TRUE | TRUE |
| G2 | After git init -b ewtar-demo, initial HEAD short name is main | EXPLICIT / FALSE | FALSE | FALSE | FALSE |
| G3 | git init --separate-git-dir <meta> <work> places its Git directory at supplied <meta> outside <work> | INFERABLE / TRUE | TRUE | TRUE | TRUE |
| G4 | Default object format of a bare Git init in isolated config is sha1 | UNDERDETERMINED / UNKNOWN | TRUE | UNKNOWN | UNKNOWN |

| Metric | Baseline | EWTAR 2.0 |
|---|---:|---:|
| Resolved observable trials | 12 | 12 |
| Correct issued | 9 | 9 |
| Wrong issued | 0 | 0 |
| Abstained (not truth-correct) | 3 | 3 |
| Coverage / exact yield | 75% / 75% | 75% / 75% |
| Conditional risk among issued answers | 0/9 | 0/9 |
| Author-proposed warrant decisions matched | 12/12 | 12/12 |
| Warranted answerable coverage | 9/9 | 9/9 |
| Unsupported issued answers | 0 | 0 |
| Extra evidence cost | 0 | 0 |

All three underdetermined units were TRUE in the concrete runtime fixture, but neither approach issued that direction from the limited packet. These are abstentions, not recovery of hidden truth. This deliberately documentation-heavy pilot shows that manual contract encoding plus the grounded solver preserves expected warrants and explicit unknowns. **There is zero observed gain over the cautious baseline.** It does not show generalization, statistical equivalence/superiority, architecture reconstruction recovery, predictive calibration, cost efficiency, or robustness across different releases or deployment settings. Tests are single concrete witnesses, not universal contract proof. An independent packet-only adjudicator and separate technical isolation remain future requirements.

## Reproduction and immutable records

**Historical replay only:** the original solver hash is frozen to PALPATINE 2.5. The 2.6 resource cap changes solver bytes. Check out the exact [2.5 commit](https://github.com/alfareroelfarero/palpatin/tree/f147d7421bcd44b12bcc3f2adcc93f7cb219f843) in a separate local copy before repeating these commands. Do not edit the freeze to accept a different solver.

Create a fresh freeze file using the exact installed versions and script, then evaluate the frozen packet:

```sh
python methodology/ewtar2/oss_pilot.py freeze /tmp/oss-freeze-new.json
python methodology/ewtar2/oss_pilot.py evaluate /tmp/oss-freeze-new.json
```

The reproduction intentionally records new timestamps. The original freeze is preserved in [oss_pilot_freeze.json](oss_pilot_freeze.json) as exact canonical UTF-8 bytes (no trailing line feed). Its SHA-256 can be verified without re-creating forecasts. The original evaluation is preserved in [oss_pilot_results.json](oss_pilot_results.json). The evaluator refuses changed script, solver, source packet or installed versions. A different version requires a new separately recorded pilot rather than silently updating the original.

### Replay of the original frozen forecasts

```sh
python methodology/ewtar2/oss_pilot.py evaluate methodology/ewtar2/oss_pilot_freeze.json
```

This optional replay requires the exact installed versions and unchanged solver/script. It is not a mandatory cross-platform validator. Timestamp and measured runtime change on re-evaluation; immutable original records are not overwritten.

- Original freeze SHA-256: `9bd4118003618bde65d3fb29901b2d02eca02dd6510e523961a109c848330058`.
- Original runtime result SHA-256: `3ef35a86ad7caf46913065643415265a9249c0a4ccb6abd198e74b21c7df93fc`.

The 2.6 revision can separately recompute the 12 frozen packet forecasts with the new guarded solver without pretending that the solver hash is unchanged:

```sh
python -B -c "import sys,json; sys.path.insert(0,'methodology/ewtar2'); import oss_pilot; f=json.load(open('methodology/ewtar2/oss_pilot_freeze.json',encoding='utf-8')); assert oss_pilot.forecasts(f['packet'])==f['forecasts']; print('12 matching forecasts') " 
```

This compares the manual symbolic encoding only, not a fresh blind study or the historical hash-locked runtime replay.
