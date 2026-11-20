=== OUTPUT PS-MAIN-T-0017 r2 ===
from: EXEC (Claude Opus, executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-04@1.1.0
refs: BRIEF PS-MAIN-T-0017, OUTPUT r1, A1 PASS-WITH-MINORS (FND-1..FND-11, as relayed by ORCH-PS-MAIN), DR-0060, DR-0064, DR-0075, DR-0080, DR-0081

This report describes the final state of every deliverable file. It includes the orchestrator's edits made after r1, which are kept unchanged.

## Deliverable: final state

**tools/fetch_drive_review.py**

Read-only Drive fetcher for image A2 audits.

Queue and secrets:
- The queue tools/state/codex-review-queue.txt holds one run-folder name per line. Blank lines and `#` comments are ignored, and duplicates are removed.
- Names must match `^[A-Za-z0-9][A-Za-z0-9._-]*$` and contain no `..`. Otherwise the run is refused.
- An empty queue gives exit 0 with no secrets needed and no HTTP call.
- The secrets GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET and GDRIVE_REFRESH_TOKEN are read from the environment. They are registered with the reused `ps_generate.Redactor` first, and all output goes through `ps_generate.Log`.

Pinned endpoints (FND-3):
- `PINNED_TOKEN_URL = https://oauth2.googleapis.com/token` and `PINNED_API_BASE = https://www.googleapis.com/drive/v3` are fixed in code. The client always uses these constants.
- `check_endpoints` refuses the run (exit 2) before any call if `drive.token_url` or `drive.api_base` in the config differs from them.

Read-only guard:
- `_guard` runs before every request. It allows only POST to the pinned token URL and GET on `<api_base>/files[/...]`.
- Everything else raises ReadOnlyViolation without being sent.

Error text (FND-1):
- `_err()` returns `redact(full_text)[:300]`, so the whole text is redacted before it is truncated.

HTTP retries:
- On 401 the token is refreshed once and the call retried.
- On 429/5xx or a connection error there are up to 2 retries, with backoff of 2 s then 4 s.

Fetching each run folder:
- The folder is looked up by exact name under `generated_folder_id`.
- The image listing is validated before any download. The checks are: safe names, no duplicate names, and no duplicate stems (FND-9, because crops would collide).
- These folder-level problems skip the whole folder and the other folders continue. The same applies to duplicate folders (FND-8, documented in the module docstring).
- Each image is downloaded to `_review/<run>/<original name>`. It is written to a `.part` file first and then renamed.

Hash checks:
- The sha256 is checked against `projects/PS-MAIN/runs/*provenance*.csv` when a row exists. Otherwise Drive's md5Checksum is used.
- On a mismatch the downloaded bytes are not saved (FND-2). Any earlier local copy is moved to `_review/<run>/_rejected/`, and its crops to `_rejected/crops/`.

Crops (FND-9):
- Crops are written to `_review/<run>/crops/`: `<stem>__view.jpg` (long side 1600, never upscaled) and `<stem>__q1..q4.jpg` (long side ≤ 1600).
- `ImageOps.exif_transpose` is applied first, and any alpha is composited onto white.

Idempotency:
- A file is skipped if a local copy with a matching hash already exists, and its existing crops are kept.
- A freshly downloaded file has its crops regenerated.

Status file and summary (FND-4(b)):
- `_review/FETCH_STATUS.txt` is written on every run, including refusals and failures. It is redacted.
- It records the start and end UTC timestamps, outcome and exit code, the message, and the queued folders.
- It lists the folders fetched, missing folders and folder errors.
- It lists files verified, skipped, rejected, moved to `_rejected/`, without a provenance row, and missing (a provenance row with a drive_file_id but no file on Drive). It also gives bytes and crop counts.
- The console summary carries the same counts.

Exit codes: 0 OK / empty queue · 2 refused · 3 a run folder is missing · 4 hash mismatch, folder-level error, or unexpected failure (4 takes precedence over 3).

**tools/codex-setup.sh**

The orchestrator's soft-fail fetch is kept: `python3 tools/fetch_drive_review.py || echo "WARNING: Drive review fetch failed (exit $?) …"`. My r2 changes (FND-6):
- `python3 -m pip install -r tools/requirements-generate.txt || echo "WARNING: pip install failed"`, so pip also soft-fails.
- `cd "$(dirname "$0")/.."` is kept.
- A comment says the Codex setup command must be exactly `bash tools/codex-setup.sh`.

**AGENTS.md**

The orchestrator's rewording of rule 1 (`_review/` may be read) and rule 8 (secrets are used by setup only) is kept. My r2 changes to the "Image audits (A2)" section (FND-5):
- Originals are "sha256-checked where a provenance row exists; files that failed the check are not present — see `_review/FETCH_STATUS.txt`".
- Read FETCH_STATUS.txt first, and ignore `_rejected/`.
- The not-judged rule now also covers an image the packet names that is missing.

**tools/tests/test_fetch_drive_review.py**

- The 30 r1 tests are kept. The orchestrator's update of `test_codex_setup_script_and_gitignore` is kept and extended: it now also asserts the soft pip line, the `cd` line and the `bash tools/codex-setup.sh` comment.
- r2 adds 16 test functions (46 functions / test cases in total). Each A1 finding is covered:
  - FND-1: secret straddling the truncation cut, checked at 22 offsets in both stdout and FETCH_STATUS.
  - FND-3: wrong token_url or api_base is refused with no calls made; the client uses the pinned URLs.
  - FND-2: mismatch moves the earlier copy and its crops to `_rejected/`.
  - FND-4: status file on success and re-run, and on refused / missing / failed runs, without secrets.
  - FND-9: EXIF rotation, alpha on white, duplicate stems refused with no download.
  - FND-11: 401 refresh and retry; 5xx backoff [2, 4] then success; 5xx exhausted; duplicate folders skip only that folder.

**.gitignore**

`_review/` (unchanged since r1).

## Findings: response

- **FND-1 FIXED.** Redaction now runs before truncation. As a check, I temporarily reverted the fix to `redact(full[:300])`: the new test failed, and with the fix restored it passed.
- **FND-2 FIXED.** On a mismatch any earlier copy and its crops are moved to `_rejected/`.
- **FND-3 FIXED.** Both endpoints are pinned in code, and a differing config is refused with exit 2.
- **FND-4(b) FIXED.** FETCH_STATUS.txt is written on every run.
- **FND-5 FIXED.** The AGENTS.md section wording is updated as requested.
- **FND-6 FIXED.** pip soft-fails, the `cd` line is kept, and the setup-command comment is added.
- **FND-8 FIXED.** Duplicate folders are documented and skip only that folder (exit 4). r1 stopped the whole run instead.
- **FND-9 FIXED.** Crops use exif_transpose, alpha is composited on white, and duplicate stems are refused.
- **FND-10 FIXED.** This report.
- **FND-11 FIXED.** The tests listed above.
- FND-4(a) and FND-7 were not in the relayed fix list, so they were not acted on.

## Criteria

1 ✓ with a limitation (RS-PS-04§4.1 applied to a tooling task):
- Original names are kept, and files are matched to provenance rows by (run_id, file_name) with sha256 verified.
- Files without a row, and rows missing on Drive, are reported in the summary and in FETCH_STATUS.
- The real CSV for PS-MAIN-M-0001-run1-20261116T130618Z has 21 rows, all with sha256 and drive_file_id. Reconciling them against Drive happens at the first real Codex setup run, because running against real Drive is out of scope.

2 ✓ `python3 -m pytest -q tools/tests` → `167 passed in 3.13s` (121 existing + 46 in test_fetch_drive_review.py). Run locally in this session.

3 ✓ The guard plus `test_guard_refuses_writes`, `test_only_reads_drive` and `test_source_has_no_write_calls`. The endpoints are now also pinned (FND-3).

## Decisions taken
- Folder-level errors (duplicate folder, unsafe name, duplicate stem) now skip only the affected folder and still give exit 4. This keeps other queued audits usable and never guesses between duplicates (FND-8, K§2.1).
- Endpoint check: an empty or absent `token_url`/`api_base` in the config falls back to the pinned value. Only a different value is refused.
- FETCH_STATUS.txt is written to the output root (default `_review/`), including on refusals. It holds names, counts and messages only, all redacted.
- The Redactor and Log are still imported from ps_generate.py. That file is unchanged.

## Facts used
None from FACTS. The Drive v3 and OAuth endpoint shapes come from the existing runner and config (derived) and have not been verified against live Drive.

## Self-check
rule set ✓ · L6 ✓ · scope ✓
- Files changed in r2: tools/fetch_drive_review.py, tools/codex-setup.sh, tools/tests/test_fetch_drive_review.py, AGENTS.md (A2 section only), and this report.
- No network, no secrets, no commits. governance/ and registers/ untouched.

## Known limitations
- Not run against real Drive, and whether Codex can view the images is still unverified (DR-0080 plans a smoke test).
- If pip fails, the fetch fails and records that in FETCH_STATUS.txt.
- If Codex blocks internet access during setup, the fetch fails the same way.
- Files are held in memory during verification (about 9 MB each for the pilot).

## Suggestions (out of scope)
None new.

## Amendment proposals
none
=== END OUTPUT ===
