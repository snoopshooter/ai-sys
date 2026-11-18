=== BRIEF PS-MAIN-T-0015 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-04@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-04@1.1.0
model: Claude Opus (executor)   audit plan: self-check + A1 code review (tests run)
tools allowed: Read, Write, Edit, Bash (local; pytest); no network, no secrets, no commits   deadline / budget: this session
GOAL (why): The runner passed A1 r2 with three Minors to fix before the full 245-image run (DR-0071) and one config improvement (DR-0075). The canary run (M-0001) worked end to end; these changes harden it.
DELIVERABLE (what, one sentence): Runner r3 with a strict approvals/gate grammar, P-OPS§5 RUNLOG fields, separate generated/stored counts and a tested pinned folder ID, all tests passing.
INPUTS: tools/ps_generate.py, tools/config/ps-generate.json, tools/tests/, tools/README-generate.md; audit projects/PS-MAIN/audits/PS-MAIN-T-0012__A1-audit__r2.md (FND-N3, N4, N5, N1, N2, N6); RUNLOG of the canary projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-runlog__r1.md; DR-0058, DR-0071, DR-0075.
CONSTRAINTS:
 - FND-N3: approvals must match `^approvals:\s*APPROVED\s+(ORCH-PS-MAIN|Principal)\s+\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z\s*$`; `gate:` must be exactly one token (ORCH or PRINCIPAL); tests for "pending — to be APPROVED …" and "ORCH | PRINCIPAL" refusals.
 - FND-N4: RUNLOG body adds P-OPS§5 fields: environment, operator model (script@git sha), canary verdict (first-3 MP result), totals ok/failed/skipped, deviations, halted (yes/no + reason + state left in: Drive run folder ID, last asset ID), rollback performed; provenance CSV referenced as the per-action table.
 - FND-N5: count `generated` (paid) and `stored` (uploaded) separately; per-row table and totals agree; prior-run check keeps using `generated`.
 - FND-N1: counter scan limited to projects/PS-MAIN/runs/*provenance*.csv and tools/state/ (documents no longer create gaps).
 - FND-N2: step-level timeout on the Generate step (150 of 180 min) so the commit step always runs.
 - DR-0075: config `generated_folder_id` = 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW with tests updated (tests must not depend on the shipped config value — use a fixture config).
 - Keep every r2 behaviour and test passing; update README.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-04): Every file has a provenance row; naming consistent; counts reconcile with the batch.
 2. `python3 -m pytest tools/tests -q` passes with new tests for N3, N4, N5, N1 and the pinned folder.
 3. Dry run on the sample manifest and a strict dry run of the filed manifest projects/PS-MAIN/manifests/PS-MAIN-M-0001__canary-generation__r1.md show the expected checks (M-0001 is now refused as already run — expected).
OUTPUT FORMAT: code changes in place; OUTPUT report at projects/PS-MAIN/outputs/PS-MAIN-T-0015__output-report__r1.md.
OUT OF SCOPE: batch API; real runs; committing.
RELEVANT DECISIONS / FACTS: DR-0058, DR-0060, DR-0062, DR-0071, DR-0075.
=== END BRIEF ===
