=== MANIFEST PS-MAIN-M-0011 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-4 canary — generate the 12 canary prompts (one image each) of the batch-4 prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); check size, cost, Drive saving and prompt adherence for the new themes TAX, JUL4, EARTH and CLEAN before M-0012 (RS-PS-03 clause 2.4; DR-0161; DR-0191; DR-0193).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0034__prompt-batch-b4-canary__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: run on or before 2026-12-14 (F-0044 expiry) or after an F-0044 refresh; the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0034 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (12), payload projects/PS-MAIN/outputs/PS-MAIN-A-0034__prompt-batch-b4-canary__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: not reverted by design: records kept per DR-0163 (filing only, no external effect)
canary: this whole 12-image run is the canary of batch 4, covering the new themes TAX, JUL4, EARTH and CLEAN, 3 each (RS-PS-03 clause 2.4; DR-0161; DR-0193); the runner also stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before M-0012
expected after / verification: 12 Drive files and 12 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 3.00 (basis: 12 × USD 0.151 per image, F-0044 4K standard ≈ USD 1.81)
rollback plan: delete the Drive run folder only; the asset counter, provenance CSV and RUNLOG are kept (DR-0163)
extra stop conditions (beyond P-OPS§4): cost cap USD 3.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:180f0cd6586026667e195b16830689b8363ea73f4c35f66e1068cc01ad272551
approvals: APPROVED ORCH-PS-MAIN 2026-12-09T18:52Z
=== END MANIFEST ===
