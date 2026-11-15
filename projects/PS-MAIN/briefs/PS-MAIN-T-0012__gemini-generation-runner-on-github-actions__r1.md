=== BRIEF PS-MAIN-T-0012 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-04@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L5@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-04@1.0.0
model: Claude Opus (executor)   audit plan: self-check + A1 (code review incl. running the tests and the dry run)
tools allowed: Read, Write, Edit, Bash (local only: python, pip, pytest; no network calls to Google or GitHub, no secrets)   deadline / budget: this session
GOAL (why): Generation is automated (DR-0008): the Operator runs Gemini (DR-0052) on GitHub Actions (DR-0021) under APPROVED manifests (L5§3), with files landing in the Principal's Drive via an OAuth refresh token (DR-0055). Without this runner no pilot image can be produced.
DELIVERABLE (what, one sentence): A tested Python runner, a manually triggered GitHub Actions workflow and a one-time OAuth setup helper that turn an APPROVED R1 generation manifest plus an RS-PS-03 prompt-batch CSV into Gemini images in Drive `01-generated`, with a provenance table and run summary committed to the repository.
INPUTS:
 - RS-PS-03§3.1 prompt-batch columns: shot ID · variant · prompt · negative prompt · parameters · aspect ratio · image count · pilot flag (CSV, UTF-8, header row).
 - RS-CORE-08§4 manifest template (in the pack); manifests live in projects/PS-MAIN/manifests/ as `PS-MAIN-M-nnnn.md` in the RS-CORE-08§4 template: approval is read from the `approvals:` line (must contain `APPROVED`), risk from `risk:`, the checksum from `checksum: sha256:…` (computed per tools/kit.py checksum). Generation parameters go in the `actions:` payload ref (prompt-batch file + revision) and `extra stop conditions:` (`cost cap USD <n>`, `min MP <n>`, `model <id>`, `imageSize <1K|2K|4K>`).
 - Gemini REST (as of 2026; keep every value configurable): `POST https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`, header `x-goog-api-key: $GEMINI_API_KEY`, body `{"contents":[{"parts":[{"text": PROMPT}]}], "generationConfig":{"responseModalities":["IMAGE"], "imageConfig":{"aspectRatio": "16:9", "imageSize": "4K"}}}`; the image returns base64 in `candidates[0].content.parts[i].inlineData` (`mimeType`, `data`). Default model `gemini-3.1-flash-image`, fallback option `gemini-3-pro-image` (F-0043). Public reports say some 3.1 Flash endpoints silently ignore `imageSize` and return ~1K — the runner must measure actual pixels.
 - Prices (F-0044, VERIFIED, per image, standard): 3.1 Flash 0.5K 0.045 · 1K 0.067 · 2K 0.101 · 4K 0.151; 3 Pro 1K–2K 0.134 · 4K 0.24. Keep as a config table.
 - Minimum agency size (F-0009): Adobe photos/illustrations 4–100 MP, JPEG, sRGB, max 45 MB — the strictest of the four agencies for size.
 - Drive: media folder ID `1ie4i7BRZqh6oDTW6cM6Yl7E-gWjb8hJt` (profile) with subfolder `01-generated`; create `01-generated/<run-id>/` per run. Auth: OAuth refresh token for the Principal's account; env `GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET`, `GDRIVE_REFRESH_TOKEN`; scope `https://www.googleapis.com/auth/drive` (needed to write into folders the Principal created).
CONSTRAINTS:
 - L5§3 / RS-PS-04§1.1: refuse to run unless the manifest's status is APPROVED, risk is R1, its checksum matches (reuse tools/kit.py checksum logic), and it names the prompt-batch file and its revision; log the manifest ID in every provenance row.
 - RS-PS-04§2.1–2.3: generate the planned count per prompt row; write provenance immediately per image (L6§3.2: tool, model and version, prompt, negative prompt, seed and settings, date, producing run ID, post-processing = none); never alter prompts during a run; track cost and failures.
 - Naming DL-PS-1§6.3: `PS-MAIN-A-<nnnn>_<slug>.<ext>`, asset numbers allocated from a counter file tools/state/ps-main-asset-counter.txt (committed), slug from shot ID + variant + image index; never reuse a number.
 - Budget guard (DR-0007): manifest field `cost cap (USD)`; estimate before calling and stop before the cap would be exceeded; also stop on: 3 consecutive API errors, any safety block rate above 20% of attempts, or output below the manifest's minimum MP (default 4.0) on the first 3 images (to catch the silent-1K case) — report and exit non-zero.
 - Negative prompt: Gemini has no negative-prompt field; append the CSV's negative prompt to the text as an "Avoid: …" sentence and record exactly what was sent.
 - Secrets: read only from environment; never print, log or write them (L5§6, CLAUDE.md); redact the API key from any logged URL or error.
 - Images never go into Git (CLAUDE.md); only the provenance CSV and run summary (text) are committed to projects/PS-MAIN/runs/.
 - Keep provenance marks: save the image bytes exactly as returned (no re-encode) so SynthID/metadata survive (DR-0017 condition 2); record mime type and pixel size.
 - Dependencies minimal: Python 3.11+, `requests`, `Pillow`; no Google SDKs required. Pin versions in tools/requirements-generate.txt.
 - Workflow: `.github/workflows/ps-generate.yml`, `workflow_dispatch` only, input `manifest` (repo path); secrets `GEMINI_API_KEY`, `GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET`, `GDRIVE_REFRESH_TOKEN`; uploads provenance + summary as a run artifact and commits them back to main with a message naming the manifest; `permissions: contents: write` only; concurrency group to prevent parallel runs.
 - OAuth helper `tools/gdrive_oauth_setup.py`: (1) prints the consent URL for the given client ID (installed-app flow, redirect `http://localhost`, `access_type=offline`, `prompt=consent`); (2) given the pasted redirect URL or code, exchanges it for tokens and pipes the refresh token straight into `gh secret set GDRIVE_REFRESH_TOKEN` via stdin — never printing it; option to verify by listing the media folder's children names.
 - Dry-run mode (`--dry-run`): validates manifest, CSV, naming, cost estimate and Drive folder plan without any network call.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-04): Every file has a provenance row; naming consistent; counts reconcile with the batch.
 2. `pytest` passes with mocked Gemini and Drive HTTP (no network): happy path (2 rows × 2 images), refused manifest (not APPROVED / bad checksum / R2), cost-cap stop, 3-error stop, under-size stop, negative-prompt merge, secret redaction in logs, counter never reuses numbers.
 3. A dry run on a sample manifest + 3-row sample CSV (put both under tools/samples/) prints the plan: rows, images, estimated cost, file names, Drive path.
 4. Provenance CSV columns include: asset ID, file name, shot ID, variant, prompt sent (full), negative prompt (as sent), model, model version (from response if given), aspect ratio, imageSize requested, actual width × height, MP, mime, seed (or "n/a"), date-time UTC, run ID, manifest ID, cost estimate, Drive file ID, post-processing "none".
 5. Workflow YAML is valid (parse it), uses only the four named secrets, `workflow_dispatch` only, and cannot run without an APPROVED manifest.
 6. A short README section (tools/README-generate.md): how the Principal adds secrets, how the Operator triggers a run, how to read the summary.
OUTPUT FORMAT: Code files at the paths above; OUTPUT packet (RS-CORE-02) listing files, test results (paste the pytest summary line and the dry-run output), deviations and open points.
OUT OF SCOPE: Gemini Batch API (later, for the 50% price); post-processing/upscaling (RS-PS-06); calling any real API; adding secrets; committing (the orchestrator commits); editing governance/ or registers/.
RELEVANT DECISIONS / FACTS: DR-0007 (USD 100/month), DR-0008, DR-0017, DR-0021, DR-0052, DR-0055; F-0009 (Adobe 4–100 MP), F-0043 (Gemini models/ratios), F-0044 (prices), F-0045 (SynthID on all Gemini images).
=== END BRIEF ===
