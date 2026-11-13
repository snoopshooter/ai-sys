#!/usr/bin/env bash
# One-time GitHub setup for the repository: labels, description, branch protection.
# Usage:  tools/setup_github.sh <owner>/<repo>      (requires an authenticated `gh`)
set -euo pipefail
REPO="${1:?usage: tools/setup_github.sh <owner>/<repo>}"

echo "== Labels"
label() { gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force >/dev/null && echo "  $1"; }
label "decision-needed" "d93f0b" "Escalated question for the Principal (L2§3.2)"
label "amendment"       "5319e7" "Governance change proposal (L1§2)"
label "ratified"        "0e8a16" "Ratified by the Principal"
label "arbitration"     "b60205" "Conflict for an Arbitration chat (P-ARB)"
label "incident"        "000000" "Incident (L5§9, RS-CORE-09)"
label "facts"           "1d76db" "Facts Register research / refresh (L6§5)"
label "level:S"  "c5def5" "Impact: subject of a task"
label "level:I"  "9fc5e8" "Impact: instruction (rule set / protocol)"
label "level:Lw" "6fa8dc" "Impact: law"
label "level:C"  "3d85c6" "Impact: constitution"
label "risk:R0"  "e6f4ea" "Risk class R0 (K§6)"
label "risk:R1"  "fef2c0" "Risk class R1 (K§6)"
label "risk:R2"  "f9d0c4" "Risk class R2 (K§6)"
label "risk:R3"  "e99695" "Risk class R3 (K§6)"
label "domain:CORE" "ededed" "Shared core"
label "domain:PS"   "fbca04" "Photostock"
label "domain:WP"   "21759b" "WordPress"
label "domain:SH"   "96bf48" "Shopify"

echo "== Repository settings"
gh repo edit "$REPO" --description "Governed multi-agent AI system: constitution, laws, rule sets, registers and project work" \
  --enable-wiki=false >/dev/null && echo "  description set, wiki off"

echo "== Branch protection on main (status check 'check' must pass before merging a PR)"
if gh api -X PUT "repos/$REPO/branches/main/protection" --input - >/dev/null 2>/tmp/bp_err <<'JSON'
{
  "required_status_checks": { "strict": false, "contexts": ["check"] },
  "enforce_admins": false,
  "required_pull_request_reviews": null,
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
JSON
then
  echo "  enabled"
else
  echo "  not available: $(head -c 200 /tmp/bp_err)"
  echo "  (Branch protection on private repos needs GitHub Pro. CI still runs and shows red/green on every PR.)"
fi
echo "Done."
