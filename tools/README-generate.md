# PS-MAIN generation runner — how to use it

`tools/ps_generate.py` runs an approved generation manifest on GitHub Actions (`.github/workflows/ps-generate.yml`). It sends each prompt to the Gemini API (DR-0052), saves every image exactly as Gemini returned it to Google Drive `media/01-generated/<run-id>/` (DR-0055), and commits a provenance CSV and a run summary to `projects/PS-MAIN/runs/` (RS-PS-04§3.1). Images are never committed to Git.

## 1. One-time setup (Principal)

1. **Gemini API key.** Create it in Google AI Studio on the billing-linked project.
2. **OAuth client for Drive.** In Google Cloud Console → APIs & Services:
   - enable the *Google Drive API*;
   - configure the OAuth consent screen and add yourself as a user;
   - create an OAuth client ID of type **Desktop app**.

   Note (unverified, check in the console): while the consent screen is in *Testing* status, Google may expire refresh tokens after about 7 days. If the runner starts failing at the "token refresh" step, publish the app ("In production") and repeat step 4.
3. **Add three repository secrets.** GitHub → Settings → Secrets and variables → Actions → *New repository secret*:
   - `GEMINI_API_KEY`
   - `GDRIVE_CLIENT_ID`
   - `GDRIVE_CLIENT_SECRET`

   Or use `gh secret set NAME` and paste the value when prompted. Never put a value in a file, chat or command line (L5§6).
4. **Get the refresh token.** Run this on your own machine, with `gh` logged in and `pip install -r tools/requirements-generate.txt` done:
   ```
   python3 tools/gdrive_oauth_setup.py url --client-id <client ID>
   ```
   Open the printed URL and approve. The browser then goes to `http://localhost/?code=…`. That page does not load, which is expected: copy the whole address from the address bar. Then run:
   ```
   python3 tools/gdrive_oauth_setup.py exchange --client-id <client ID> --repo <owner>/<repo> --verify
   ```
   - Paste the address when asked; input is hidden.
   - Enter the client secret when asked, unless `GDRIVE_CLIENT_SECRET` is already set in your shell.

   The script stores the refresh token as the `GDRIVE_REFRESH_TOKEN` secret through `gh secret set` (via stdin) and never shows it. `--verify` prints the names of the folders in the media folder. Check that `01-generated` is among them.

The workflow uses exactly these four secrets and no others.

## 2. Running a generation (Operator, after approval)

1. The manifest is `projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md`, written in the RS-CORE-08§4 template. The runner reads these fields:
   - **`risk:`** must be `R1`.
   - **`approvals:`** must contain `APPROVED`. If it carries a date, write it as `YYYY-MM-DDTHH:MMZ` (UTC). An approval older than 72 hours is refused (L5§3.4). Without a date the runner only warns.
   - **`checksum: sha256:…`** must equal `python3 tools/kit.py checksum <manifest>`. Changing any line other than `checksum:`/`approvals:` invalidates it.
   - **`actions:`** must name exactly one prompt-batch CSV whose file name carries its revision, e.g. `projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch__r1.csv`. If the text also says `revision rN`, the two must match.
   - **`extra stop conditions:`**, for example `cost cap USD 10; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K`:
     - `cost cap USD` is required;
     - `min MP` defaults to 4.0 (Adobe minimum, F-0009);
     - `model` defaults to `gemini-3.1-flash-image` (alternative: `gemini-3-pro-image`);
     - `imageSize` defaults to `4K`.
2. The prompt-batch CSV uses the RS-PS-03§3.1 columns: `shot ID, variant, prompt, negative prompt, parameters, aspect ratio, image count, pilot flag`.
   - The `parameters` column accepts only `seed=<integer>`. Anything else is refused rather than silently ignored.
   - Gemini has no negative-prompt field. The negative prompt is appended to the prompt as `Avoid: ….` and recorded exactly as sent.
3. Check the plan locally first. This makes no network calls and needs no secrets:
   ```
   python3 tools/ps_generate.py --dry-run projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md
   ```
   It prints rows, images, estimated cost against the cap, file names and the Drive path, then a PASS/FAIL line for each check. Exit code 0 means a real run would start.
4. Start the run:
   - GitHub → Actions → **ps-generate** → *Run workflow* → branch `main` → `manifest` = the path above;
   - or: `gh workflow run ps-generate.yml --ref main -f manifest=projects/PS-MAIN/manifests/PS-MAIN-M-nnnn.md`.

   The workflow re-runs the preflight. If the manifest is not APPROVED, not R1, has a bad checksum, or its estimate exceeds the cap, the job stops before any API call. Only one run can execute at a time.

To try the format without a real manifest, use the sample: `python3 tools/ps_generate.py --dry-run tools/samples/PS-MAIN-M-0000__sample-generation-manifest__r1.md`. The sample can never run for real.

## 3. Reading the results

Each run writes two files to `projects/PS-MAIN/runs/`, where `<ts>` is the start time:
- `<manifest>__run-<ts>-provenance__r1.csv`
- `<manifest>__run-<ts>-summary__r1.md`

The workflow commits both, together with the asset counter, to `main` with a message naming the manifest. They are also attached to the workflow run as an artifact, and the summary appears on the run page.

- **Outcome**:
  - `COMPLETE`: every planned image was generated.
  - `COMPLETE-WITH-GAPS`: some slots were safety-blocked and left empty, because prompts are never edited during a run (RS-PS-04§2.2).
  - `STOPPED`: a guard tripped, with the reason given.
  - `HALTED`: a Drive or other unexpected failure.
  - `CANCELLED`: the run was cancelled.
- **Counts**: planned / generated / unfilled / API calls / safety blocks / API errors / no-image responses / cost estimate / cap. Planned = generated + unfilled.
- **Guards** (each stops the run with exit code 3):
  - the next call would exceed the cost cap;
  - 3 consecutive API errors (each failed call is retried at most twice, L5§4.4);
  - the safety-block rate exceeds 20% of calls;
  - any of the first 3 images is below `min MP`. This catches the reported case of endpoints that ignore `imageSize` and return about 1K.
- **Cost** is an estimate: the F-0044 per-image price times every HTTP 200 response. It does not include billed thinking tokens (F-0043), so compare it with the Google billing console.
- **Provenance CSV**: one row per stored file, written as soon as that file is stored. Columns:
  - asset ID, file name, shot ID, variant, image #, pilot;
  - the full prompt sent, the `Avoid:` sentence as sent, parameters;
  - tool, model, model version as returned by the API (AM-0005);
  - aspect ratio, imageSize requested, the exact `generationConfig` sent;
  - actual width × height, MP, MIME type, detected format, byte size, SHA-256 of the bytes;
  - seed (or `n/a`), UTC time, run ID, manifest ID, cost estimate, Drive file ID, post-processing `none`, notes.

  `UPLOAD-FAILED` in the Drive file ID column means the image was generated but not stored, and the run halted.

Exit codes: 0 complete · 1 gaps · 2 refused · 3 guard stop · 4 halted or cancelled.

## 4. Files

| Path | Purpose |
|---|---|
| `tools/ps_generate.py` | runner (needs `requests`, `Pillow`; `--dry-run` needs neither) |
| `tools/config/ps-generate.json` | endpoint, models, aspect ratios, prices (F-0044), guards, Drive IDs, paths. Edit this, not the code. |
| `tools/state/ps-main-asset-counter.txt` | last allocated `PS-MAIN-A-nnnn`. The runner always allocates above both this counter and any number already mentioned in `registers/` or `projects/PS-MAIN/`, and saves the counter before using a number. |
| `tools/gdrive_oauth_setup.py` | one-time OAuth consent; stores the refresh token as a GitHub secret |
| `tools/samples/` | sample manifest (`PS-MAIN-M-0000`) and 3-row prompt batch for dry runs |
| `tools/tests/` | `pytest tools/tests` (all HTTP mocked; `pip install -r tools/requirements-generate-dev.txt`) |
