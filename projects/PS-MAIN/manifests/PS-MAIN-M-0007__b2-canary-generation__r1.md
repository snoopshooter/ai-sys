=== MANIFEST PS-MAIN-M-0007 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-2 canary — generate the 8 canary prompts (one image each) of the batch-2 prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); check size, cost, Drive saving and prompt adherence before M-0008 (DR-0159, DR-0161).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW per the M-0001 run-1 RUNLOG; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0024 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (8), payload projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: yes (git revert)
canary: this whole 8-image run is the canary of batch 2, covering MOM, GRAD and the new themes FATH and POD (RS-PS-03 clause 2.4; DR-0161); the runner also stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before M-0008
expected after / verification: 8 Drive files and 8 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 3.00 (basis: 8 × USD 0.151 per image, F-0044 4K standard ≈ USD 1.21)
rollback plan: delete the Drive run folder; revert the commit
extra stop conditions (beyond P-OPS§4): cost cap USD 3.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:0bb45854a14504ea5a7dbde6dc65e34d999a0ee17bfe5433f8cf74f9344e98ff
approvals: APPROVED ORCH-PS-MAIN 2026-11-27T23:16Z
=== END MANIFEST ===
