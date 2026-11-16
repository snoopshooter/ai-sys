=== OUTPUT PS-MAIN-T-0012 r2 ===
from: EXEC (executor subagent, same task chat, L4§7.1)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1   rule set: RS-PS-04@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L5@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-04@1.0.0
refs: PS-MAIN-T-0012, PS-MAIN-T-0012__A1-audit__r1, DR-0058, DR-0060, DR-0062, DR-0064

deliverable — files changed in r2 (all under /home/claude/ai-sys, nothing committed):
- tools/ps_generate.py — runner, largely rewritten
- tools/config/ps-generate.json — drive.file scope, `generated_folder_id`, new guard values, stamp; media-folder ID removed
- .github/workflows/ps-generate.yml
- tools/gdrive_oauth_setup.py — drive.file scope; app-owned folder; gh stderr redacted
- tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md — approver named, DR-0060 wording, checksum recomputed
- tools/tests/conftest.py — autouse socket block
- tools/tests/test_ps_generate.py — 76 tests
- tools/README-generate.md
- Unchanged: requirements files, the sample CSV, the counter (1000, set by the orchestrator per DR-0058(b)).

test results:
- `python3 -m pytest tools/tests -q` → `76 passed in 0.80s`, on Python 3.13 and again on Python 3.11 with the pinned dev requirements. Sockets are blocked by the autouse fixture.
- I also ran a renamed copy of the A1 probes (/tmp/a1probe/test_probe.py; `summary` renamed to `runlog`) against r2:
  - P5 to P10 pass.
  - P1 to P4 fail because they assert the r1 behaviour, which is now fixed:
    - P2: an undated approval is now refused.
    - P3: a future-dated approval is now refused.
    - P4: a provenance row is now written.
    - P1: a PUT that is permanently 401 is refreshed once per call and then halts with an UPLOAD-FAILED row.

dry run (`python3 tools/ps_generate.py --dry-run tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md`, exit 0):
```
DRY RUN — no network calls · run 1 · PS-MAIN-M-0000-run1-20261116T080244Z
manifest: tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md · id PS-MAIN-M-0000 · risk R1 · gate ORCH
prompt batch: tools/samples/PS-MAIN-sample-prompt-batch__r1.csv · revision r1 · sha256 72e8dc92fe96d32f…
model: gemini-3.1-flash-image · imageSize 4K · min MP 4.0 (first 3 images)
rows: 3 · images planned: 5 · price/image USD 0.151 · estimated cost USD 0.755 · cost cap USD 2.00 (safety margin 10%)
drive path: 01-generated = the single app-created '01-generated' folder (created in My Drive root if none) / PS-MAIN-M-0000-run1-20261116T080244Z/ (planned — nothing created in dry run)
files (asset numbers provisional until allocated at run time; extension from the returned image type):
  PS-MAIN-A-1001_s01-va-i1.<ext>  ← S01/a #1 · 16:9 · seed 1234 · pilot
  PS-MAIN-A-1002_s01-va-i2.<ext>  ← S01/a #2 · 16:9 · seed 1234 · pilot
    prompt sent: Surreal still life photograph: … shallow depth of field. Avoid: text, letters, logos, watermark, signature, people, hands.
  PS-MAIN-A-1003_s02-va-i1.<ext>  ← S02/a #1 · 3:2 · seed n/a · pilot
  PS-MAIN-A-1004_s02-va-i2.<ext>  ← S02/a #2 · 3:2 · seed n/a · pilot
    prompt sent: Interior of a vertical farm: … wide angle. Avoid: text, labels, logos, watermark, people.
  PS-MAIN-A-1005_s03-vb-i1.<ext>  ← S03/b #1 · 16:9 · seed n/a
    prompt sent: Abstract iridescent gradient background: … hero backdrop. Avoid: text, logos, watermark, hard edges.
WARNING: approval timestamp missing (DR-0058(c): `APPROVED ORCH-PS-MAIN YYYY-MM-DDTHH:MMZ`) — a real run will refuse
checks:
  [PASS] manifest well-formed — ok
  [PASS] manifest project — PS-MAIN-M-0000
  [PASS] approvals: APPROVED (L5§3) — approvals: APPROVED ORCH-PS-MAIN (SAMPLE — …)
  [PASS] gate and approver match (L5§3.1) — gate ORCH → approver 'ORCH-PS-MAIN' named
  [PASS] risk R1 (RS-PS-04§1.1, L5§3.1) — R1
  [PASS] checksum matches (RS-CORE-08§3.6) — ok
  [PASS] cost cap USD set (DR-0007) — 2.0
  [PASS] model allowed — gemini-3.1-flash-image
  [PASS] imageSize allowed — 4K
  [PASS] price known (F-0044) — USD 0.151/image
  [PASS] prompt batch exists — tools/samples/PS-MAIN-sample-prompt-batch__r1.csv
  [PASS] prompt batch valid (RS-PS-03§3.1) — 3 rows
  [PASS] estimate + 10% margin within cost cap — USD 0.755 (+10% = 0.831) for 5 images vs cap USD 2.00
result: all checks PASS
```
(Prompts are shortened here with "…".)

The same sample with `--dry-run --strict` exits 2. It fails the manifest location check, the approval timestamp check and the batch location check, as intended, since the sample can never run for real.

findings — each answered FIXED (L4§7.1, P-EXEC§5.1):

- **FND-1 [Major] FIXED.**
  - `DriveClient` tracks `expires_in` against an injectable monotonic clock. It refreshes when fewer than `token_refresh_margin_s` (300) seconds remain.
  - On a 401 it refreshes once and retries the same request, including the resumable init and PUT. A resumable session that returns 404/410 is restarted once.
  - Tests: test_token_refreshed_before_expiry, test_401_refreshes_once_and_retries_put, test_repeated_401_halts_with_row, test_resumable_session_restarted_when_invalidated.
- **FND-2 [Major] FIXED.**
  - The checkout uses `ref: main`, `fetch-depth: 0`, `persist-credentials: false`.
  - The commit step:
    - fetches main;
    - refuses to push if main's counter differs from the counter at job start (`START_SHA`);
    - runs `git rebase origin/main` and, on conflict, runs `git rebase --abort` and fails with "NOTHING PUSHED — file the artifact manually".
  - Choice and reason: I check at commit time instead of reserving the range or adding a runner-side fetch.
    - Runs are serialised by the concurrency group, and the checkout of the tip of main happens when the job starts, after the previous run has pushed. So at generation start the local counter is main's counter.
    - The only remaining overlap is a push to the counter during the run. That push is detected and nothing is pushed over it.
    - A runner-side fetch would have needed the Git token in the Generate step, which you ruled out (FND-11). A reservation commit would need a second token step and would leave reserved numbers unused on every stopped run.
  - Covered by test_workflow_yaml.
- **FND-3 [Major] FIXED.**
  - `approval_time()` accepts only `YYYY-MM-DDTHH:MM[:SS]Z`. Offsets, date-only values, invalid dates and more than one date on the line are refused.
  - Real runs and `--dry-run --strict` refuse an undated approval, one more than `max_approval_future_min` (10) minutes in the future, and one older than `max_approval_age_h` (72) hours. A plain dry run only warns.
  - README §2 updated.
  - Tests: test_real_run_refuses_bad_approval_timestamp (5 cases), test_small_clock_skew_accepted, test_approval_time_parser.
- **FND-5 FIXED.**
  - (a) Drive responses that are not JSON objects raise UnexpectedState. Gemini 200 responses that are malformed or not a dict become billed errors, never a crash. `_store` catches BaseException once a number is allocated: it writes the row with `UPLOAD-FAILED` (UnexpectedState/StopRun) or `UNKNOWN` (interrupt) and re-raises. Tests: test_drive_non_json_upload_response_keeps_row, test_interrupt_during_upload_writes_unknown_row, test_malformed_gemini_200_is_billed_error_not_crash.
  - (b) `read_secrets` strips values and refuses missing ones or any with whitespace inside. The redactor registers the raw value plus its stripped, repr, JSON and URL-quoted forms. Tests: test_secret_with_trailing_newline_is_stripped_and_used, test_secret_with_internal_whitespace_refused, test_redactor_patterns_and_escaped_forms.
- **FND-6 FIXED.**
  - `prior_runs()` reads `generated:` from earlier RUNLOGs of the same manifest.
  - If any earlier run generated images, the runner refuses unless `continuation of run <n>` names the latest such run. This also blocks a second continuation of the same run.
  - Tests: test_second_run_of_same_manifest_refused_unless_continuation, test_earlier_run_without_images_does_not_block, test_continuation_without_earlier_run_refused.
- **FND-7 FIXED (DR-0062).**
  - Gemini: HTTP 429, or `RESOURCE_EXHAUSTED` in an error body, stops the run at once.
  - Drive: 429, or 403 with rateLimitExceeded / userRateLimitExceeded, stops the run at once. A Drive stop still writes the row.
  - Tests: test_gemini_rate_limit_stops_immediately (2 cases), test_drive_rate_limit_stops_with_row.
- **FND-8 FIXED.** The gate must be ORCH or PRINCIPAL, and the approvals line must name `ORCH-PS-MAIN` (exact token) or `Principal` to match. Test: test_gate_and_approver_must_match (6 cases).
- **FND-9 FIXED.**
  - usageMetadata (prompt, candidates and thoughts tokens) is recorded per image in provenance, and total tokens over all calls appear in the RUNLOG.
  - Client timeouts count as billed; connection errors do not.
  - `cost_safety_margin` (0.10) applies to both the preflight and the per-call guard.
  - Tests: test_happy_path…, test_client_timeout_counted_as_billed, test_connection_error_not_billed, both cost-cap tests.
- **FND-10 FIXED.** Parts with `thought: true` are skipped and the last non-thought image is kept. Notes record skipped thought images and extra image parts. A response that contains only a thought image counts as no-image. Tests: test_thought_images_skipped_last_final_image_kept, test_only_thought_image_is_noimage.
- **FND-11 FIXED (DR-0062).**
  - The repository secrets are kept. The checkout sets `persist-credentials: false`.
  - `github.token` is passed only to the commit step, as GH_TOKEN, and used through a per-command `http.extraheader`. test_workflow_yaml checks that only that step receives it.
  - `--require-hashes` was not done: it needs pip hashes for the transitive dependencies, which requires network access. See open points.
- **FND-12 FIXED (DR-0062).** The block rate is checked after every call once there have been at least 5 (`block_rate_min_attempts`). Tests: test_one_block_in_first_five_does_not_stop, test_two_blocks_in_first_five_stop.
- **FND-14 FIXED (DR-0062).**
  - The run summary is now `<manifest>__run-<n>-<ts>-runlog__r1.md`, framed `=== RUNLOG <manifest-id> run <n> ===` … `=== END RUNLOG ===`.
  - It has an L3§2.2 header (from, to, project, risk, stamp from config, refs), machine-readable `planned:` and `generated:` lines, and the counts, tokens, per-row, failures and Drive folder IDs.
- **FND-15 FIXED.** gh's stderr goes through the runner's Redactor (the refresh token, access token, client secret and code are registered). Test: test_oauth_gh_failure_stderr_is_redacted. PKCE/state is not added (Note-level): the documented route is now OAuth Playground.
- **FND-16 FIXED.** conftest.py has an autouse fixture that blocks connect, connect_ex, create_connection and getaddrinfo. Test: test_sockets_are_blocked.
- **DR-0060 done.**
  - Scope is `drive.file` in config and in the helper. The config gets an optional `generated_folder_id`.
  - Folder resolution: if `generated_folder_id` is set, it is checked to be a live folder that is not trashed. Otherwise the runner uses the single app-created folder named `01-generated`, or creates one in My Drive root if none exists; two or more such folders → halt before any spend. It then creates `<run-id>` inside.
  - The folder IDs are printed and recorded in the RUNLOG. The media-folder lookup and the old ID are gone.
  - The helper's `--verify` finds or creates the app-owned folder and prints its ID.
  - README: OAuth Playground with a Web client is the documented route (DR-0064); the helper is the alternative.
  - Tests: test_generated_folder_created_in_root_when_none, test_two_generated_folders_halt_before_spending, test_configured_generated_folder_id_is_checked, both OAuth helper exchange tests.
- **Not changed** (not in the r2 list): FND-13 (manifest canary field ignored) and FND-17 (0.5K price present but no 0.5K size; F-0044 expires 2026-12-14, and the runner warns after that date).

criteria:
- 1 ✓ A row is written per file, including on failure and interrupt paths. Naming is unchanged. Planned = generated + unfilled, per row and in total.
- 2 ✓ 76 passed.
- 3 ✓ Dry run shown above.
- 4 ✓ All required columns are present, plus three token columns.
- 5 ✓ YAML parses, uses the four secrets, `workflow_dispatch` only. A strict preflight (APPROVED, dated less than 72 h old, approver, R1, checksum) runs before Generate.
- 6 ✓ README updated.

self-check: rule set ✓ · L6 ✓ · scope ✓
- no network or secrets used;
- governance/ and registers/ untouched;
- `kit.py lint`: 0 errors;
- CI secret-scan pattern is clean on the changed files;
- the /tmp/a1probe files were not modified (I used a renamed copy in /tmp/probe_r2).

known limitations:
- **Overlap still possible:** if main's counter moves during a run, the run is not pushed and must be filed by hand; numbers are protected, but the filing is manual.
- **Lost dispatch:** a third dispatch cancels a queued one (GitHub concurrency behaviour). This is documented in the README, not prevented.
- **Thinking-token cost** is recorded but not priced; there is no per-token price in F-0044.
- **Unverified in the live APIs:** the response shapes for thought parts, usageMetadata, RESOURCE_EXHAUSTED and Drive's reason strings follow public documentation and are mocked here.
- **OAuth Playground steps** in the README are from memory; check them on screen.

open points for ORCH:
- (a) `--require-hashes`: needs a networked `pip download`/`pip hash` step to produce the hashes for requests, Pillow, urllib3, idna, charset-normalizer and certifi. Brief it separately, or accept the version pins.
- (b) The RUNLOG frame follows L3§2.2. P-OPS§5's own RUNLOG fields were not in my load-set, so check the frame against P-OPS§5.
- (c) The runner's RUNLOG stamp comes from `config.stamp`, set to the versions this task was briefed under. Update it after recompilation.
- (d) FND-13 and FND-17 were left as they were.

amendment proposals: none. The auditor's rule-set feedback on RS-PS-04 and RS-CORE-08 (approval timestamp format, gate/approver field) still stands for the Root Orchestrator.
=== END OUTPUT ===
