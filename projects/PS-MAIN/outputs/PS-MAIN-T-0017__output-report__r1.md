=== OUTPUT PS-MAIN-T-0017 r1 ===
from: EXEC (Claude Opus, executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-04@1.1.0
refs: BRIEF PS-MAIN-T-0017, DR-0060, DR-0064, DR-0075, DR-0080, PS-MAIN-T-0012 (tools/ps_generate.py)

deliverable (files):
- tools/fetch_drive_review.py (new): read-only Drive fetcher for image A2 audits.
- tools/codex-setup.sh (new, executable): `pip install -r tools/requirements-generate.txt && python3 tools/fetch_drive_review.py` (with `set -euo pipefail` and a `cd` to the repo root first).
- tools/tests/test_fetch_drive_review.py (new): 30 tests, all HTTP mocked, sockets blocked by the existing conftest.py.
- .gitignore: `_review/` added (next to `projects/*/media/`).
- AGENTS.md: new section "Image audits (A2)" appended; nothing else in the file changed.

behaviour of tools/fetch_drive_review.py:
- Queue tools/state/codex-review-queue.txt: one run-folder name per line; blank lines, whole-line and trailing `#` comments ignored; duplicates removed. Names must match `^[A-Za-z0-9][A-Za-z0-9._-]*$` with no `..`, so no path traversal and no Drive query injection is possible. An invalid name means REFUSED (exit 2).
- Empty queue: exit 0 with "nothing to fetch". No secrets are needed and no HTTP call is made.
- Secrets GDRIVE_CLIENT_ID / GDRIVE_CLIENT_SECRET / GDRIVE_REFRESH_TOKEN are read from the environment and registered with the reused `ps_generate.Redactor` before anything else. If one is missing or has internal whitespace: REFUSED (exit 2) with the variable name only, before any call. All output goes through `ps_generate.Log` (redacted). The access token is added to the redactor when it is received.
- Token refresh: POST https://oauth2.googleapis.com/token (config `drive.token_url`). There is one forced refresh on HTTP 401. Up to 2 retries with backoff on 429/5xx or connection errors (config `drive.max_retries`).
- Drive calls are files.list (paginated, `'<parent>' in parents and trashed = false`) and files.get?alt=media only. The run folder is looked up by exact name and folder mimeType under `drive.generated_folder_id` (1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW). Images are files with mimeType image/jpeg or image/png, or extension .jpg/.jpeg/.png. Folders and other files are ignored.
- Each image is saved to _review/<run-folder>/<original name>. It is written to a `.part` file and then renamed. An unsafe or duplicate Drive file name means FAILED.
- Hash checks:
  - If a provenance row exists for (run_id, file_name) in projects/PS-MAIN/runs/*provenance*.csv, the sha256 of the download must equal the row's sha256. If it does not, the file is not saved, the mismatch is counted, and the remaining files continue. At the end the script exits 4.
  - If there is no row, the file is checked against Drive's md5Checksum when Drive provides one. The file is listed in the summary as "without a provenance row".
- Review copies go to _review/<run-folder>/crops/:
  - `<stem>__view.jpg`: the whole image, long side 1600.
  - `<stem>__q1..q4.jpg`: the quadrants top-left, top-right, bottom-left, bottom-right, each with long side ≤ 1600.
  - All are RGB JPEG at quality 90.
- Idempotent: a local file whose hash matches (provenance sha256, else Drive md5, else size) is skipped and its existing crops are kept. A corrupt local copy is downloaded again and its crops are regenerated.
- Summary block `=== SUMMARY fetch_drive_review ===` shows:
  - counts of folders, files, downloaded, skipped, bytes, crops written and mismatches;
  - each mismatch;
  - missing folders;
  - files without a provenance row;
  - provenance rows that have a drive_file_id but no file in the Drive folder (count reconciliation).
- Exit codes: 0 OK · 2 refused (secrets, queue, config) · 3 a queued run folder was not found (the other folders are still fetched) · 4 hash mismatch or unexpected Drive/IO failure (mismatch takes precedence over a missing folder).

criteria:
1 ✓ (applied to a tooling task, with a limitation) RS-PS-04§4.1 "every file has a provenance row; naming consistent; counts reconcile". The script keeps the original Drive names, which are the provenance `file_name` values (DL-PS-1§6.3). It matches each file to its provenance row by (run_id, file_name) and verifies sha256 against it. The summary reports files without a row and rows with a drive_file_id that are missing on Drive.
  - Evidence: tests test_happy_path_downloads_verifies_and_crops, test_file_without_provenance_row_is_reported_not_failed, test_provenance_row_missing_on_drive_is_reported and test_hash_mismatch_exits_4_and_does_not_save.
  - Real data: the existing provenance CSV for PS-MAIN-M-0001-run1-20261116T130618Z has 21 rows, all with sha256 and drive_file_id.
  - Not checked against real Drive, which is out of scope. Reconciliation of the real run happens at the first Codex setup run.
2 ✓ pytest passes. `python3 -m pytest -q tools/tests` → `151 passed in 2.24s` (121 existing + 30 new; new file alone: `30 passed`). Run locally in this session.
3 ✓ Drive writes refused:
  - `ReadOnlyDrive._guard` runs before every request. It allows only POST to the exact token URL and GET to `<api_base>/files` or `<api_base>/files/...`. Anything else raises ReadOnlyViolation without sending.
  - Tests:
    - test_guard_refuses_writes covers POST/PATCH/DELETE/PUT on Drive, the upload endpoint and a foreign host.
    - test_only_reads_drive asserts every recorded call in a full run is a token POST or a Drive GET.
    - test_source_has_no_write_calls checks that the source has no patch/delete/put/upload usage and only 2 `"post"` occurrences (guard rule and token refresh).
- Brief test list covered: happy path ✓, missing folder ✓ (exit 3), hash mismatch ✓ (exit 4, file not saved), secret redaction ✓ (token-endpoint error echoing all three secrets; a connection error carrying the Bearer header), idempotent skip ✓ (second run makes 0 downloads and rewrites 0 crops; crop mtime unchanged), queue parsing ✓ (comments, blanks, duplicates, unsafe names, the real queue file).
- Extra tests: missing secrets refused before any call; empty queue; missing queue file; pagination with non-image entries ignored; re-download of a corrupt copy; unsafe Drive file name; setup script, .gitignore and AGENTS.md content.

decisions taken (with citations):
- Imported `Redactor`, `Log` and `load_config` from ps_generate.py rather than copying them. The brief allows "import or copy". This gives one redaction implementation (L5§6.1). ps_generate.py itself was not modified.
- A separate small `ReadOnlyDrive` client was written instead of reusing `ps_generate.DriveClient`. DriveClient has create_folder/upload, and criterion 3 is easier to prove with a client that has no write paths and an explicit guard.
- `view` images are never upscaled. If the long side is already ≤ 1600 the copy keeps its size. The brief says "long side 1600"; the pilot outputs are 4K (5056×3392 in provenance), so for them the result is exactly 1600. Upscaling a small original would add no review information.
- A file without a provenance row does not fail the run. The brief says "verify sha256 … when a row exists". Such files are reported and checked against Drive's md5Checksum instead.
- A missing queue file means REFUSED (exit 2), and an empty queue means exit 0. The brief does not cover either case. An empty queue is the normal idle state of the Codex environment.
- Requested `includeItemsFromAllDrives`/`supportsAllDrives` on list calls, matching ps_generate.py. These are harmless for My Drive.

facts used: none from FACTS. Drive v3 endpoint shapes (files.list q/pageToken/nextPageToken, files.get alt=media, md5Checksum field) and the token endpoint are taken from tools/ps_generate.py and tools/config/ps-generate.json (derived). They have not been verified against live Drive in this task.   new facts found: none.

self-check: rule set ✓ (as applied above) · L6 ✓ (no third-party code or assets; dependencies are the existing requests/Pillow pins; no content produced) · scope ✓ (only the 5 brief-listed files plus this report were created or changed; no network, no secrets, no commits; governance/ and registers/ untouched).

known limitations:
- Not run against real Drive (out of scope). Whether Codex can view the downloaded images is unverified (DR-0080 already plans a smoke test).
- Because tools/codex-setup.sh uses `&&` and `set -e`, a fetch failure (missing secrets, missing folder, mismatch) makes the setup script exit non-zero. Depending on Codex settings this may abort environment creation instead of leaving `_review/` empty.
- If the Codex environment blocks internet access during setup, the token refresh and downloads will fail.
- Files are held in memory while being verified (about 8–9 MB each for the pilot). This is fine for current sizes.

suggestions (out of scope):
- AGENTS.md rule 8 says "No secrets exist in this environment." Under DR-0080 the Codex environment now holds the three GDRIVE_* secrets. The rule should be reworded, e.g. "secrets may exist as environment variables; never read, print or use them yourself". I did not change it because the brief limited AGENTS.md edits to the new section.
- AGENTS.md rule 1 ("read only the packet…") could explicitly allow `_review/`. The new section implies it but does not amend rule 1.
- Consider `|| true` or a soft-fail flag in codex-setup.sh, so that the audit can report an empty `_review/` instead of the environment failing. This is an orchestrator/Principal choice.

amendment proposals: none
=== END OUTPUT ===
