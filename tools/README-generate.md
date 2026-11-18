# PS-MAIN generation runner — how to use it

`tools/ps_generate.py` runs an approved generation manifest on GitHub Actions (`.github/workflows/ps-generate.yml`).
- It sends each prompt to the Gemini API (DR-0052).
- It saves every image exactly as Gemini returned it to Google Drive `01-generated/<run-id>/` (DR-0055, DR-0060).
- It commits a RUNLOG and a provenance CSV to `projects/PS-MAIN/runs/` (RS-PS-04§3.1, L5§8.1).

Images are never committed to Git.

## 1. One-time setup (Principal) — done (DR-0064), kept here for re-issue

**Drive access uses the `https://www.googleapis.com/auth/drive.file` scope (DR-0060).**
- It is non-sensitive, so no Google app verification is needed and the app can be published. Refresh tokens of published apps do not expire after 7 days.
- With this scope the runner sees only files and folders it created itself.

1. **Gemini API key.** Create it in Google AI Studio on the billing-linked project and save it as the repository secret `GEMINI_API_KEY`.
2. **OAuth client.** In Google Cloud Console → APIs & Services:
   - enable the *Google Drive API*;
   - publish the consent screen with the scope `.../auth/drive.file`;
   - create an OAuth client of type **Web application**, with authorised redirect URI `https://developers.google.com/oauthplayground`.

   Save the client ID and secret as the repository secrets `GDRIVE_CLIENT_ID` and `GDRIVE_CLIENT_SECRET`.
3. **Refresh token, documented route: Google OAuth Playground.** Steps (UI wording as remembered, check on screen):
   1. Open https://developers.google.com/oauthplayground.
   2. Open the gear icon, tick *Use your own OAuth credentials*, and enter the Web client ID and secret.
   3. In *Step 1*, enter the scope `https://www.googleapis.com/auth/drive.file` → *Authorize APIs* → sign in as the account that owns the PS-MAIN Drive tree.
   4. In *Step 2*, click *Exchange authorization code for tokens*.
   5. Copy the **refresh token** straight into the repository secret `GDRIVE_REFRESH_TOKEN` (GitHub → Settings → Secrets and variables → Actions). Do not paste it anywhere else (L5§6).

   The token belongs to the client that issued it, so `GDRIVE_CLIENT_ID` and `GDRIVE_CLIENT_SECRET` must be that same Web client.
4. **Alternative route: `tools/gdrive_oauth_setup.py`.** This needs a *Desktop app* client, `gh` logged in, and `pip install -r tools/requirements-generate.txt`.
   - Run `python3 tools/gdrive_oauth_setup.py url --client-id <ID>`, open the printed URL, approve, and copy the `http://localhost/?code=…` address from the browser bar. That page does not load, which is expected.
   - Then run `python3 tools/gdrive_oauth_setup.py exchange --client-id <ID> --repo <owner>/<repo> --verify`. It pipes the refresh token into `gh secret set GDRIVE_REFRESH_TOKEN` without showing it.
   - `--verify` finds or creates the app-owned `01-generated` folder and prints its ID.
   - With this route, `GDRIVE_CLIENT_ID` and `GDRIVE_CLIENT_SECRET` must be the Desktop client.
5. **The `01-generated` folder.** `drive.generated_folder_id` in `tools/config/ps-generate.json` is pinned to `1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW` (DR-0075): the app-created folder from the canary run, now under `AI Agents System / PS-MAIN / media`. The app keeps access after a move (DR-0060).
   - With an ID set, the runner checks at preflight that it is a live folder, not trashed. If it is missing or trashed, the run halts before spending anything. It never searches by name and never creates a folder in My Drive root.
   - With the ID empty (r2 behaviour), it looks for the single folder named `01-generated` that the app created. If there is none, it creates one in My Drive root and records its ID in the RUNLOG. If two exist, the run halts before spending anything.

The workflow uses exactly the four secrets `GEMINI_API_KEY`, `GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET` and `GDRIVE_REFRESH_TOKEN`. Leading and trailing whitespace in a secret is stripped. A secret with whitespace inside it is refused.

## 2. Running a generation (Operator, after approval)

1. The manifest is `projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md`, written in the RS-CORE-08§4 template. The runner reads these fields:
   - **`risk:`** must be `R1`.
   - **`gate:`** must be exactly one token, `ORCH` or `PRINCIPAL`, as the rest of its line (FND-N3). The template text `ORCH | PRINCIPAL` is refused, in every mode.
   - **`approvals:`** must match this grammar exactly (DR-0058(c), FND-N3):
     ```
     ^approvals:\s*APPROVED\s+(ORCH-PS-MAIN|Principal)\s+\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z\s*$
     ```
     For example `approvals: APPROVED ORCH-PS-MAIN 2026-11-15T21:00Z`. The approver must match the gate: `ORCH` → `ORCH-PS-MAIN`, `PRINCIPAL` → `Principal`. Nothing may follow the timestamp. Lines such as `pending — to be APPROVED …` are refused, in every mode.
     - Real runs and `--dry-run --strict` also refuse an approval older than 72 hours (L5§3.4), or more than 10 minutes in the future.
     - A plain `--dry-run` previews a line that starts `approvals: APPROVED <approver>` but breaks the rest of the grammar. It prints a `WARNING … a real run will refuse` instead of a FAIL, as it does for timestamp problems.
   - **`checksum: sha256:…`** must equal `python3 tools/kit.py checksum <manifest>`. Editing any line other than `checksum:`/`approvals:` invalidates it.
   - **`actions:`** must name exactly one prompt-batch CSV whose file name carries its revision, e.g. `projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch__r1.csv`.
   - **`extra stop conditions:`**, for example `cost cap USD 10; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K`:
     - `cost cap USD` is required, and the estimate plus a 10% safety margin must fit under it;
     - `min MP` defaults to 4.0;
     - `model` defaults to `gemini-3.1-flash-image`;
     - `imageSize` defaults to `4K`.
   - **One run per manifest.** If an earlier run of the same manifest generated any images, the runner refuses. To continue, re-approve the manifest with `continuation of run <n>` in `extra stop conditions`, where `<n>` is the latest run that generated images.
2. The prompt-batch CSV uses the RS-PS-03§3.1 columns: `shot ID, variant, prompt, negative prompt, parameters, aspect ratio, image count, pilot flag`.
   - `parameters` accepts only `seed=<integer>`.
   - The negative prompt is appended to the prompt as `Avoid: ….` and recorded exactly as sent.
3. Check the plan locally. This makes no network calls and needs no secrets:
   ```
   python3 tools/ps_generate.py --dry-run --strict projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md
   ```
   - `--strict` applies every real-run check. Without it, approval-timestamp problems and a non-conforming tail after `APPROVED <approver>` are only warnings.
   - Exit code 0 means a real run would start.
4. Start the run:
   - GitHub → Actions → **ps-generate** → *Run workflow* → branch `main` → `manifest` = the path above;
   - or: `gh workflow run ps-generate.yml --ref main -f manifest=projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md`.

   What the workflow does:
   - It checks out the tip of `main`, runs the strict preflight, and then generates.
   - The Generate step has its own 150-minute timeout, inside the 180-minute job timeout (FND-N2). After a timeout the runner writes a `CANCELLED` RUNLOG, and the artifact and commit steps still run. The job then fails.
   - Only one run executes at a time. **Do not dispatch again while a run is queued**: GitHub keeps only one pending run per concurrency group, and a new dispatch cancels the queued one.

The sample `tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md` works with `--dry-run` only. The strict preflight and real runs refuse it.

## 3. Reading the results

Each run writes `<manifest>__run-<n>-<ts>-runlog__r1.md` and `<manifest>__run-<n>-<ts>-provenance__r1.csv` to `projects/PS-MAIN/runs/`.

- **Where they go.** The workflow attaches both files to the run as an artifact. It then commits them, together with the asset counter, to `main`.
- **When nothing is pushed.** The workflow refuses to push if `main`'s counter changed during the run, or if the rebase conflicts. In those cases it pushes nothing and fails with `NOTHING PUSHED`. File the artifact (and the counter) by hand before any new run.
- **RUNLOG layout.** The file is framed `=== RUNLOG <manifest> run <n> === … === END RUNLOG ===` (DR-0062). It contains:
  - the outcome and exit code, plus `planned:`, `generated:` and `stored:` lines;
  - the Drive folder IDs;
  - a `## Run (P-OPS§5)` section (FND-N4):
    - `started` / `ended`;
    - `environment`: GitHub Actions runner OS/arch and workflow URL, or `local`;
    - `operator model`: `tools/ps_generate.py@<git sha>`;
    - `per action`: names the provenance CSV, which is the per-action table;
    - `canary verdict`: the first-3 min-MP check, one of `PASS`, `FAIL`, `INCOMPLETE` or `NOT REACHED`;
    - `totals`: ok / failed / skipped over the planned slots. ok = stored; failed = safety-blocked + generated-but-not-stored; skipped = not reached or interrupted;
    - `deviations`;
    - `halted`: `no`, or `yes — <outcome>: <reason> · state left in: Drive run folder ID …, last asset ID …`;
    - `rollback performed`: always `no`, because rollback is manual per the manifest;
  - a counts table and a token summary;
  - per-row planned / generated / blocked / stored, the failures (including upload failures), and any images below the minimum MP.
- **generated vs stored (FND-N5).** `generated` counts images Gemini returned, which are paid for. `stored` counts images uploaded to Drive. `unfilled` = planned − stored. The per-row table and the totals use the same definitions. The one-run-per-manifest check reads `generated:`.
- **Outcomes**:
  - `COMPLETE`;
  - `COMPLETE-WITH-GAPS`: some slots were safety-blocked and left empty;
  - `STOPPED`: a guard tripped;
  - `HALTED`: a Drive or unexpected failure;
  - `CANCELLED`.
- **Guards** (each stops the run with exit code 3):
  - the next call, plus the 10% margin, would exceed the cost cap;
  - 3 consecutive API errors (at most 2 retries, L5§4.4);
  - from the 5th call on, safety blocks exceed 20% of calls (DR-0062);
  - any of the first 3 images is below `min MP`;
  - any HTTP 429 / `RESOURCE_EXHAUSTED` from Gemini or Drive. This stops at once, without retry (DR-0062, P-OPS§4.1).
- **Drive tokens.** The access token is renewed 5 minutes before it expires. After a 401 it is refreshed once and the request is retried. An invalidated resumable upload session is restarted once.
- **Cost estimate.** It is the F-0044 per-image price times every billed call, meaning HTTP 200 responses and client timeouts. Token counts from `usageMetadata` (prompt / candidates / thoughts) are recorded per image and in total. Thinking tokens are priced separately, so reconcile with the Google billing console.
- **Provenance CSV.** One row per stored file, written as soon as it is stored. Columns:
  - asset ID, file name, shot, variant, image #, pilot;
  - the full prompt sent, the `Avoid:` sentence, parameters;
  - tool, model, model version as returned;
  - aspect ratio, imageSize requested, the `generationConfig` sent;
  - width, height, MP, MIME type, detected format, bytes, SHA-256;
  - seed, UTC time, run ID, manifest ID, cost estimate, the three token counts, Drive file ID, post-processing `none`, notes.

  The `drive_file_id` column can also hold:
  - `UPLOAD-FAILED`: the image was generated but not stored;
  - `UNKNOWN`: the run was interrupted during the upload, so check Drive.

  Notes record skipped "thought" images and extra image parts.

Exit codes: 0 complete · 1 gaps · 2 refused · 3 guard stop · 4 halted or cancelled.

## 4. Files

| Path | Purpose |
|---|---|
| `tools/ps_generate.py` | runner (needs `requests`, `Pillow`; `--dry-run` needs neither) |
| `tools/config/ps-generate.json` | endpoint, models, ratios, prices (F-0044), guards, Drive scope and folder, paths. Edit this, not the code. |
| `tools/state/ps-main-asset-counter.txt` | last allocated `PS-MAIN-A-nnnn`. Images start at A-1001 (DR-0058(b)). The runner never reuses a number. The next number is above the counter and above every `PS-MAIN-A-nnnn` in the files matched by `paths.id_scan_globs`. Those are `projects/PS-MAIN/runs/*provenance*.csv` and `tools/state/*` only, so example IDs in documents no longer create gaps (FND-N1). |
| `tools/gdrive_oauth_setup.py` | alternative OAuth route (Desktop client) and app-owned folder setup |
| `tools/samples/` | sample manifest (`PS-MAIN-M-0000`) and 3-row prompt batch for dry runs |
| `tools/tests/` | `pytest tools/tests`. All HTTP is mocked and sockets are blocked. Install with `pip install -r tools/requirements-generate-dev.txt`. |
