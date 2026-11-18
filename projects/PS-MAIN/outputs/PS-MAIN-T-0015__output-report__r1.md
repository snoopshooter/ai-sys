=== RECEIPT PS-MAIN-T-0015 ===
type: execution   rule set: RS-PS-04@1.1.0   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-04@1.1.0
deliverable (my words): runner r3 (tools/ps_generate.py + config + tests + README, plus the Generate step timeout in .github/workflows/ps-generate.yml). It adds the strict DR-0058(c) approvals grammar and a single-token gate (N3), the P-OPS§5 RUNLOG fields (N4), separate generated and stored counts (N5), a counter scan limited to provenance CSVs and tools/state/ (N1), a 150-min Generate step timeout (N2) and the pinned 01-generated folder ID (DR-0075). All tests pass.
acceptance criteria: 1 RS-PS-04§4.1: every file has a provenance row, naming is consistent, counts reconcile with the batch · 2 `python3 -m pytest tools/tests -q` passes, with new tests for N3, N4, N5, N1 and the pinned folder · 3 a dry run on the sample manifest and a strict dry run on M-0001 show the expected checks (M-0001 refused as already run).
inputs received: all listed in the brief.   inputs missing: none.
plan: 1 N3 parsing · 2 N1 counter · 3 N5 counts · 4 N4 RUNLOG · 5 config (DR-0075, N1) · 6 N2 workflow · 7 tests · 8 README · 9 pytest + dry runs · 10 report.
questions: none — No questions — starting
=== END RECEIPT ===

=== OUTPUT PS-MAIN-T-0015 r1 ===
from: EXEC (Claude Opus)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-04@1.1.0
refs: PS-MAIN-T-0012 (A1 r2 FND-N1–N5), DR-0058, DR-0060, DR-0062, DR-0071, DR-0075, PS-MAIN-M-0001

deliverable (changed in place, not committed):
- tools/ps_generate.py — r3 runner (+202 / −46 lines)
- tools/config/ps-generate.json — `drive.generated_folder_id` pinned; `paths.id_scan_globs` replaces `id_scan_dirs`; stamp updated
- tools/tests/test_ps_generate.py — 45 new test cases (+ a `fixture_config()` helper, default for every `run()`)
- tools/README-generate.md — updated for N1–N5 and DR-0075
- .github/workflows/ps-generate.yml — `timeout-minutes: 150` on the Generate step (N2)
- git diff --stat: 5 files changed, 556 insertions(+), 64 deletions(-)

criteria:
1 ✓ RS-PS-04§4.1.
  - Provenance: one row is still written for every generated image, including `UPLOAD-FAILED`/`UNKNOWN` rows. File naming is unchanged.
  - Counts: the per-row table and the totals now use the same generated/stored definitions. Tests check the per-row sums against the counts table, the `generated:`/`stored:` lines and the provenance rows, on a complete run, a run with gaps and an upload failure: `test_per_row_table_and_totals_agree` (3 cases) and `test_generated_and_stored_counted_separately_on_upload_failure`.
2 ✓ `python3 -m pytest tools/tests -q` → **121 passed in 0.78s** (r2: 76 passed). The 76 r2 tests pass. The only change to them: `run()` now passes a fixture config with `generated_folder_id` set explicitly (DR-0075), and `test_configured_generated_folder_id_is_checked` uses that helper. No r2 assertion was edited.
  New tests:
  - N3: `test_approvals_grammar_exact` (15 lines, including "pending — to be APPROVED …"; also asserts that the compiled pattern is literally the brief's regex), `test_refuses_pending_to_be_approved_in_every_mode` (2), `test_trailing_text_refused_for_real_but_only_warned_in_plain_dry_run`, `test_gate_must_be_a_single_token_in_every_mode` (5, including "ORCH | PRINCIPAL"), `test_conflicting_gates_refused`, `test_principal_gate_with_seconds_runs`.
  - N4: `test_runlog_has_pops_fields_on_complete_run`, `test_runlog_pops_fields_when_halted_name_state_left_in`, `test_runlog_halted_before_any_allocation`, `test_canary_verdict_fail_and_incomplete`, `test_canary_verdict_pass_for_batch_smaller_than_three`, `test_code_version_reads_git_or_unknown`.
  - N5: `test_generated_and_stored_counted_separately_on_upload_failure` (also checks that the prior-run check still reads `generated`), `test_per_row_table_and_totals_agree` (3).
  - N1: `test_counter_scan_ignores_documents`, `test_counter_scan_sees_provenance_and_state`, `test_shipped_scan_globs_are_limited_to_provenance_and_state`, `test_counter_scan_globs_must_be_repo_relative` (2).
  - Pinned folder: `test_shipped_config_pins_generated_folder`, `test_pinned_folder_used_without_lookup_or_root_create`, `test_pinned_folder_missing_halts_before_spending`, `test_dry_run_shows_pinned_folder`.
  - N2: `test_generate_step_timeout_leaves_time_for_commit`.
3 ✓ Dry runs, executed locally in this session with no secrets in the environment and no network calls:
  - `python3 tools/ps_generate.py --dry-run tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md` → **exit 0**, "result: all checks PASS".
    - 3 rows, 5 images, estimated USD 0.755, cap USD 2.00.
    - Drive path `01-generated = 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW / PS-MAIN-M-0000-run1-…/`.
    - Provisional assets PS-MAIN-A-1027…1031, directly after counter 1026, so N1 leaves no gap.
    - Two warnings: "approvals line is not in the exact form … — a real run will refuse" and "approval timestamp missing … — a real run will refuse".
  - The same sample with `--strict` → **exit 2**. FAIL on: manifest filed in projects/PS-MAIN/manifests, approvals grammar, approval timestamp, and prompt batch filed under projects/PS-MAIN.
  - `python3 tools/ps_generate.py --dry-run --strict projects/PS-MAIN/manifests/PS-MAIN-M-0001__canary-generation__r1.md` → **exit 2**. The only FAIL is "no earlier run of this manifest generated images (FND-6) — run(s) [1] already generated images; needs a re-approved manifest with 'continuation of run 1'", which is expected. These checks PASS:
    - approvals grammar: `approvals: APPROVED ORCH-PS-MAIN 2026-11-16T13:05Z`;
    - gate ORCH → approver 'ORCH-PS-MAIN' named;
    - approval 55.2 h old;
    - checksum: matches `tools/kit.py checksum`, sha256:f72dcd45…;
    - R1, 21 rows, USD 3.171 (+10% = 3.488) within the USD 5.00 cap.
  - A plain `--dry-run` on M-0001 → exit 2, with the same single FAIL.
  - tools/state/ps-main-asset-counter.txt is unchanged (1026).

decisions taken (with citations):
- D1 (N3, DR-0058(c), L5§3.1/§3.3): approvals grammar.
  - `approvals_grammar(project)` compiles the brief's regex, with `ORCH-<project>` (literally `ORCH-PS-MAIN`). Matching is case-sensitive and nothing may follow the timestamp.
  - The approver token of the grammar must match the gate: ORCH → ORCH-PS-MAIN, PRINCIPAL → Principal. The old free-text search is removed.
  - The project code is validated as `[A-Z0-9]+(-[A-Z0-9]+)*` so it can go into the pattern unescaped.
- D2 (N3): gate parsing.
  - The `gate:` value is the rest of its line and must be exactly `ORCH` or `PRINCIPAL`.
  - Each failure gets its own message: "must be exactly one token", "R1 needs ORCH or PRINCIPAL", "gate missing", or "conflicting values" (also reported under manifest well-formed).
  - Gate problems refuse in every mode, including a plain dry run.
- D3 (N3; keeps r2 behaviour, brief CONSTRAINTS last bullet): plain dry-run preview.
  - Real runs and `--dry-run --strict` require the full grammar.
  - A plain `--dry-run` passes the approvals check when the line starts `approvals: APPROVED <ORCH-PS-MAIN|Principal>` and the rest breaks the grammar. In that case it prints a "a real run will refuse" warning. This is the same preview rule r2 already used for timestamps, and it keeps the r2 sample dry run (exit 0, `test_dry_run_on_samples_makes_no_calls`) unchanged.
  - Lines without that prefix ("pending — to be APPROVED …", "NOT APPROVED …") FAIL in every mode.
- D4 (N5): generated vs stored.
  - `generated` is counted when Gemini returns an image (paid). `stored` is counted only after Drive returns a file ID. Per-row entries are [planned, generated, blocked, stored].
  - unfilled = planned − stored, and the exit code is computed from the same per-row values.
  - Upload failures and interruptions are added to the Failures table.
  - `prior_runs` still reads the `generated:` line (brief).
  - To keep the r2 assertion substrings valid, the `stored` column is appended at the end of both tables, and a `stored:` line follows `generated:`.
- D5 (N4, P-OPS§5): RUNLOG fields. A `## Run (P-OPS§5)` section is added with:
  - started/ended;
  - environment: GitHub Actions OS/arch + workflow URL, or local platform; targets Gemini + Drive production;
  - operator model `tools/ps_generate.py@<git sha12>`, from `git rev-parse HEAD` of the checked-out code, or `unknown`;
  - per action: names the provenance CSV as the per-action table;
  - canary verdict: the first-3 min-MP check as PASS / FAIL / INCOMPLETE / NOT REACHED, with asset IDs and MP;
  - totals ok/failed/skipped over planned slots: ok = stored, failed = blocked + generated-not-stored, skipped = the rest;
  - deviations;
  - halted: yes/no + reason + state left in: Drive run folder ID and last asset ID;
  - rollback performed: always `no`, because rollback is manual per the manifest.
  The existing header lines and tables are kept.
- D6 (N1, DL-PS-1§6.3, DR-0058(b)): counter scan.
  - Config `paths.id_scan_globs` = `["projects/PS-MAIN/runs/*provenance*.csv", "tools/state/*"]`, and the runner scans only those files. Absolute or `..` patterns are refused.
  - `AssetCounter` keeps the `scan_dirs` parameter for direct callers; the r2 counter test still uses it.
  - The counter file stays authoritative: next = max(counter, scanned max) + 1.
- D7 (N2): Generate step timeout.
  - `timeout-minutes: 150` on the Generate step, inside the 180-min job. The artifact, commit and fail steps already run on `always() && steps.gen.outcome != 'skipped'`. A timed-out step has outcome `failure`, so they run, and the empty exit code fails the last step.
  - .github/workflows/ps-generate.yml is not in the brief's INPUTS list, but the FND-N2 constraint can only be met in that file. The edit is limited to the Generate step plus the header comment.
- D8 (DR-0075): pinned folder.
  - `generated_folder_id` = 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW. The runner code path (live-folder check, no lookup, no root create) is unchanged from r2.
  - Tests use `fixture_config()`, which sets the ID explicitly. Only `test_shipped_config_pins_generated_folder` reads the shipped value, and that check is the deliverable itself.
- D9: config `stamp` (written into every RUNLOG) updated from the r2 set to `K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-OPS@1.0.0 RS-PS-04@1.1.0 RS-CORE-08@1.0.0`. These are the versions in force for this brief (K§5.4), with P-OPS added because the RUNLOG now follows P-OPS§5. If the orchestrator wants a different set, it is a one-line config edit.

facts used: none new. F-0044 (prices) is unchanged in config; its `_expires` is 2026-12-14. new facts found: none.

self-check: rule set ✓ (RS-PS-04§4.1, see criterion 1) · L6 ✓ (no content, IP or claims involved; no prompts edited) · scope ✓ (only the 5 runner files above changed; no governance/, registers/, manifests, runs or counter touched; no commits, no network, no secrets) · K§2.2: everything stated as executed was run in this session, and the git status / diff stat above came from this session.

known limitations:
- L1: On a GitHub step timeout, the runner is expected to receive SIGINT/SIGTERM and write a `CANCELLED` RUNLOG. Both signals are already handled in r2. This is **assumed** from GitHub Actions' documented cancellation behaviour and was not observed; only the YAML structure is tested.
- L2: `operator model` reads `git rev-parse HEAD` at runner start. Uncommitted local edits are not flagged (CI always runs a clean checkout). The test only covers the "unknown" path and the 12-hex format.
- L3: If a run stops between Gemini returning an image and the asset allocation (e.g. the counter file is unreadable), that image counts as generated but has no provenance row. It does show in totals as failed, so failed = generated − stored. I know of no path to this in practice.
- L4: Older RUNLOGs (M-0001 run 1) have no `stored:` line or P-OPS section. Nothing reads those fields from old logs.
- L5: FND-N6 (resumable PUT retried without a status query), N7, N8 and the N2 note "no-push leaves main stale" are not addressed. They are not in the brief's CONSTRAINTS.

suggestions (out of scope):
- S1: When a full-batch manifest needs it, add a `continuation of run` or new manifest ID (M-0002) for the 224 remaining prompts. The runner already refuses to repeat M-0001.
- S2: FND-N6. Query the upload status (`Content-Range: bytes */<len>`) before re-PUTting a resumable session after a transient error, so a duplicate Drive file cannot occur.

amendment proposals: none
=== END OUTPUT ===
