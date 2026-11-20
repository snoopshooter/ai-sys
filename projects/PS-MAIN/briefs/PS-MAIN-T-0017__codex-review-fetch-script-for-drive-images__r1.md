=== BRIEF PS-MAIN-T-0017 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-04@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-04@1.1.0
model: Claude Opus (executor)   audit plan: self-check + A1 code review
tools allowed: Read, Write, Edit, Bash (local; pytest); no network, no secrets, no commits   deadline / budget: this session
GOAL (why): Image audits need a second provider (L4§2.1) and the Principal rejects manual uploads (DR-0080). Codex's cloud environment will download the images itself from Drive during its setup script.
DELIVERABLE (what, one sentence): A tested script tools/fetch_drive_review.py plus a Codex setup script and AGENTS.md section that download queued Drive run folders into a git-ignored _review/ folder with review crops.
INPUTS: tools/ps_generate.py (reuse its Drive OAuth refresh + Redactor patterns; import or copy minimal helpers), tools/config/ps-generate.json (generated_folder_id 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW), AGENTS.md, .gitignore, DR-0060, DR-0080.
CONSTRAINTS:
 - Env secrets GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN; never print/log them (reuse redaction); token refresh via https://oauth2.googleapis.com/token.
 - Queue file tools/state/codex-review-queue.txt: one run-folder name per line (e.g. PS-MAIN-M-0001-run1-20261116T130618Z), '#' comments allowed. For each, find that subfolder under generated_folder_id, download every image (jpg/png) to _review/<run-folder>/ with original names, verify sha256 against projects/PS-MAIN/runs/*provenance*.csv when a row exists, and write review copies: <stem>__view.jpg (long side 1600) and <stem>__q1..q4.jpg (quadrants, long side ≤ 1600) into _review/<run-folder>/crops/.
 - Read-only Drive access: files.list and files.get?alt=media only; no writes.
 - Exit non-zero with a clear message on missing secrets, missing folder, hash mismatch; print a summary (folders, files, bytes, mismatches).
 - .gitignore gains `_review/`.
 - tools/codex-setup.sh: `pip install -r tools/requirements-generate.txt && python3 tools/fetch_drive_review.py` (idempotent; skips already-downloaded files with matching hash).
 - AGENTS.md: add a short section "Image audits (A2)": images for the audit are in _review/<run-folder>/ (originals) and crops/; view them directly; never commit them; if _review/ is empty, say so in the audit instead of guessing.
 - Tests with mocked HTTP (no network): happy path, missing folder, hash mismatch, secret redaction, idempotent skip, queue parsing.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-04): Every file has a provenance row; naming consistent; counts reconcile with the batch.
 2. pytest passes (existing 121 + new tests).
 3. Script refuses to write anything to Drive (no POST/PATCH/DELETE to googleapis drive endpoints).
OUTPUT FORMAT: files in place; OUTPUT report at projects/PS-MAIN/outputs/PS-MAIN-T-0017__output-report__r1.md.
OUT OF SCOPE: running against real Drive; Codex settings (the Principal sets them); committing.
RELEVANT DECISIONS / FACTS: DR-0060, DR-0064, DR-0080.
=== END BRIEF ===
