=== MANIFEST PS-MAIN-M-0009 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-3 canary — generate the 9 canary prompts (one image each) of the batch-3 prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); check size, cost, Drive saving and prompt adherence for the new themes SUMR, SKIN and BTS before M-0010 (RS-PS-03 clause 2.4; DR-0161; DR-0176; DR-0179).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0029__prompt-batch-b3-canary__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: run on or before 2026-12-14 (F-0044 expiry) or after an F-0044 refresh; the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0029 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (9), payload projects/PS-MAIN/outputs/PS-MAIN-A-0029__prompt-batch-b3-canary__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: not reverted by design: records kept per DR-0163 (filing only, no external effect)
canary: this whole 9-image run is the canary of batch 3, covering the new themes SUMR, SKIN and BTS, 3 each (RS-PS-03 clause 2.4; DR-0161; DR-0179); the runner also stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before M-0010
expected after / verification: 9 Drive files and 9 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 3.00 (basis: 9 × USD 0.151 per image, F-0044 4K standard ≈ USD 1.36)
rollback plan: delete the Drive run folder only; the asset counter, provenance CSV and RUNLOG are kept (DR-0163)
extra stop conditions (beyond P-OPS§4): cost cap USD 3.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:c0712f3a634c3dec59290971d4bbf4ca6fc11d41b416981a56a726adabe8a4a5
approvals: APPROVED ORCH-PS-MAIN 2026-11-29T14:36Z
=== END MANIFEST ===
