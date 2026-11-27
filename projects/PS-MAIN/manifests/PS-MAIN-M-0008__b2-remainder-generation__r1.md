=== MANIFEST PS-MAIN-M-0008 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-2 remainder — generate the 42 remaining prompts (one image each) of batch 2 and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); the 50-shot batch-2 set is A-0024 (canary, M-0007) plus A-0025 (this run), so no shot is paid for twice (DR-0161).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: the M-0007 RUNLOG has been reviewed and accepted by the Orchestrator in a DR; the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0025 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (42), payload projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: yes (git revert)
canary: none of its own — M-0007 (8-image batch-2 canary) is the canary for this run; the runner still stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before curation
expected after / verification: 42 Drive files and 42 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 9.00 (basis: 42 × USD 0.151 per image, F-0044 4K standard ≈ USD 6.34)
rollback plan: delete the Drive run folder; revert the commit
extra stop conditions (beyond P-OPS§4): cost cap USD 9.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:47da2710185fe87e6e4d795012a9285772c15183a0dc47c56f99d5ae5e3051a3
approvals: DRAFT — awaiting ORCH-PS-MAIN
=== END MANIFEST ===
