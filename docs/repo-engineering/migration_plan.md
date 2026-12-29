# Local candidate migration and integrity lock / Локальная миграция и контроль целостности

## Scope

Stage 12 is an additive engineering candidate against local research edition 1.12. The last **verified public** main before this work was `417b90586fbae7a7ae41c461e974e2668f7adbdf` (edition 1.11). The 1.12 candidate inventory (641 files) had canonical digest `ae88da2f18b60a7d7ca91161eaa70ddf98df9448fc4c02408ee174dd8efb6cf0`. These are different identifiers: the first is a public Git commit; the second hashes a local file inventory, not a commit or proof of publication. No public update is made here.

## Migration invariants

1. Keep all existing relative paths, including the root entry pages, earlier figures, registries and research modules. Do not remove historical evidence or overwrite previously frozen decisions. Additive indexes and presentation generators may reference existing authoritative records. The review ledger, observation status and hypothesis status retain their existing semantics; this release manifest does not authorize or invent a review.
2. Before editing, retain the exact approved prior candidate archive and its external manifest/lock in a separate work or archival location. Do not keep private work artifacts, raw chat exports, experimental external checkouts, report bundles or release ZIPs inside the public candidate. This is a path/inventory boundary, not a replacement for content redaction, licence review or owner approval.
3. Work in a fresh candidate copy. Run integrated validation, compare the pinned baseline and current delta, and review each new/changed path and required acceptance check. No deleted path is permitted by the lock builder. This guard is intentionally conservative; if a future, explicitly approved migration requires deletion, review the policy and keep the old path as a redirect/alias where possible rather than bypassing it silently.
4. Generate the final [root integrity lock](../../repo_manifest.json) **last**, after documentation, tests, and generated files are finalized. The [manifest schema](repo_manifest.schema.json) describes structure; [release manifest script](../../scripts/release_manifest.py) checks actual semantics. Build explicitly writes only the lock, while verify is read-only. Exact original bytes, not timestamps, executable permissions or platform file metadata, are hashed. If code needs deliberate executable permissions in a future release, review the Git mode diff separately.
5. Save the externally reported manifest SHA-256 and content SHA-256 alongside the candidate archive. The root lock file cannot contain its own byte hash recursively; its content digest excludes exactly `repo_manifest.json`. If a ZIP is made, that lock **is included**, with a fixed date, normalized mode 0644 and deterministic uncompressed ZIP records. The external archive's SHA-256 is distinct again. Local hashes do not authenticate the author, establish licence rights or verify vendor implementation.

## Stage 12 commands

Run from the candidate directory, with the frozen 1.12 flat inventory in a location **outside** this tree. Use the actual path to it in place of the illustrative shell variable; the publisher must independently verify its digest and retained candidate archive. No downloads or Git mutations take place.

```sh
python3 scripts/release_manifest.py build \
  --version 1.13 --date 2026-12-29 \
  --public-main 417b90586fbae7a7ae41c461e974e2668f7adbdf \
  --baseline-version 1.12 --baseline-manifest "$BASELINE_MANIFEST" \
  --baseline-digest ae88da2f18b60a7d7ca91161eaa70ddf98df9448fc4c02408ee174dd8efb6cf0
python3 scripts/release_manifest.py verify --baseline-manifest "$BASELINE_MANIFEST"
python3 scripts/release_manifest.py zip --baseline-manifest "$BASELINE_MANIFEST" \
  --output "$EXTERNAL_ARCHIVE_PATH"
```

Optional verification arguments `--expect-content-digest` and `--expect-manifest-sha256` bind the current lock to independently retained values. Verifying a tree against its self-contained lock without a pinned value checks consistency, **not authenticity**. The baseline-manifest flag additionally recomputes the prior-file delta, including unchanged count and the old/new hashes. The tool does not verify a remote ref; `--public-main` is an externally checked reference supplied by the release owner. The Git tree/mode comparison is still required before public release.

## Regeneration on the next authorized stage

Save the prior lock outside the candidate, and use that file as `--baseline-manifest` with its exact `content.sha256` as `--baseline-digest`. Alternatively retain a flat external manifest of the entire prior candidate, including the prior lock byte digest, and supply that flat map's canonical digest. Either input is accepted; the previous root lock itself is excluded only from the content path comparison, not lost from the external archive. Explicit `--replace` allows authorized regeneration in a fresh candidate after reviewing the delta; it is not permission to change source/claim status or to publish. Verify the new lock against its prior retained snapshot and pin the new detached checksums before any subsequent stage.

The builder enumerates normal files only and refuses symlinks, special files, path/case collisions, unapproved top-level paths, private/cache-like names, other hidden entries, empty directories, and unsupported extensions. Root `.git` metadata alone is ignored, never traversed, read or placed in the archive. No cache or private files are silently added to the manifest. A new approved format or namespace requires reviewing/updating the allowlist and schema; that is a deliberate release-policy decision. Unknown files added after lock generation fail verification. Content redaction checks remain separate.

## Rollback and recovery

Do not rewrite history, force-push, move tags, or create a release/branch here. The prior exact public reference recorded above and every approved new publish commit must be retained by the release operator. If a later publicly approved update fails, prepare a **new forward commit** reverting only that published change (or applying a corrected tree) from the current main head. First preserve intervening owner commits, compare the expected current head, obtain the owner's separate approval and verify the resulting tree before any fast-forward update. If the head diverged, stop and reconcile. An old candidate archive is a recovery input, not authorization to reset main. No rollback has been executed by this stage.
