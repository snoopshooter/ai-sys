=== MANIFEST PS-MAIN-M-0012 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-4 remainder — generate the 38 remaining prompts (one image each) of batch 4 and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); the 50-shot batch-4 set is A-0034 (canary, M-0011) plus A-0035 (this run), so no shot is paid for twice (DR-0161, DR-0191).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0035__prompt-batch-b4-remainder__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: the Operator cites in its P-OPS§2.1 RECEIPT the ID of a DR that records acceptance of the M-0011 RUNLOG and the review of its 12 pilot images (TAX-B4-S01/S03/S04, JUL4-B4-S01/S02/S03, EARTH-B4-S01/S02/S10, CLEAN-B4-S03/S04/S05) by a named reviewer (the Principal and/or ORCH-PS-MAIN) under RS-PS-03 clause 2.4 / DR-0161; if no such DR exists, STOP; run on or before 2026-12-14 (F-0044 expiry) or after an F-0044 refresh; the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0035 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (38), payload projects/PS-MAIN/outputs/PS-MAIN-A-0035__prompt-batch-b4-remainder__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: not reverted by design: records kept per DR-0163 (filing only, no external effect)
canary: none of its own — M-0011 (12-image batch-4 canary) is the canary for this run; the runner still stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before curation
expected after / verification: 38 Drive files and 38 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 9.00 (basis: 38 × USD 0.151 per image, F-0044 4K standard ≈ USD 5.74)
rollback plan: delete the Drive run folder only; the asset counter, provenance CSV and RUNLOG are kept (DR-0163)
extra stop conditions (beyond P-OPS§4): cost cap USD 9.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:6a3b4c8d6424414009235e944e4b1379843ce421fae24f79ffefe896253d9de7
approvals: APPROVED ORCH-PS-MAIN 2026-12-10T09:43Z
=== END MANIFEST ===
