<!-- code-review audit of PS-MAIN-T-0017 r1 · tier A1 · auditor: Claude Opus (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-20 (condensed) -->
=== AUDIT PS-MAIN-T-0017 r1 A1 ===
results: pytest 151 passed; 8 probes; read-only guard confirmed (no Drive write call can be sent); Codex docs: secrets only during setup scripts, removed before the agent phase; container cached up to 12 h.
criteria: 1 MET · 2 MET · 3 MET.
findings: FND-1 [Minor] error text truncated before redaction (partial secret leak in a crafted case) · FND-2 [Minor] stale original survives a hash mismatch · FND-3 [Minor] hosts trusted from config · FND-4 [Minor] cached Codex container doesn't re-fetch after queue changes; agent can't see setup log · FND-5 [Minor] AGENTS.md sha256 claim / missing-file rule · FND-6 [Minor] pip hard-fails; setup must be `bash tools/codex-setup.sh` · FND-7 [Minor] rule 8 holds only if values are entered as Codex Secrets · FND-8–FND-9, FND-11 [Note] duplicate folders, EXIF/alpha/stems, missing retry tests · FND-10 [Minor] OUTPUT stale after orchestrator edits · FND-12 [Note] drive.file token can modify app-created files (accepted residual risk, same as the runner).
verdict: PASS-WITH-MINORS. Safe for Codex secrets if entered as Secrets, setup command exact, FND-1 (and FND-3) fixed.
=== END AUDIT ===
