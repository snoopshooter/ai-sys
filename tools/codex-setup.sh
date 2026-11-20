#!/usr/bin/env bash
# Codex cloud environment setup script (PS-MAIN-T-0017, DR-0080).
# Installs the runtime dependencies and downloads the run folders listed in
# tools/state/codex-review-queue.txt from Drive into _review/ (git-ignored), with review crops.
# Idempotent: files already present with a matching hash are skipped.
# Needs GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN as environment secrets
# (set by the Principal in the Codex environment settings); they are never printed.
# The Codex environment's setup command must be exactly:  bash tools/codex-setup.sh
# Both steps soft-fail so a failure never blocks the environment; the fetch writes
# _review/FETCH_STATUS.txt on every run, which the auditor reads.
set -euo pipefail
cd "$(dirname "$0")/.."
# Diagnostic log the audit agent can read (no secrets are ever printed by this script).
mkdir -p _review
exec > >(tee -a _review/SETUP_LOG.txt) 2>&1
echo "=== codex-setup start $(date -u +%FT%TZ) pwd=$(pwd) python=$(command -v python3) ==="
for v in GDRIVE_CLIENT_ID GDRIVE_CLIENT_SECRET GDRIVE_REFRESH_TOKEN; do if [ -n "${!v:-}" ]; then echo "$v: present"; else echo "$v: MISSING"; fi; done
python3 -m pip install -r tools/requirements-generate.txt || echo "WARNING: pip install failed"
# Soft-fail: a failed fetch must not block the environment; the audit then reports an empty _review/.
python3 tools/fetch_drive_review.py || echo "WARNING: Drive review fetch failed (exit $?) - _review/ may be empty; report this in the audit."
echo "=== codex-setup end $(date -u +%FT%TZ) ==="
