=== MANIFEST PS-MAIN-M-0008 ===
revision: r3 supersedes r1–r2 (A1 r1 FND-1–3; A1 r2 FND-7–9; DR-0164)
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Batch-2 remainder — generate the 42 remaining prompts (one image each) of batch 2 and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); the 50-shot batch-2 set is A-0024 (canary, M-0007) plus A-0025 (this run), so no shot is paid for twice (DR-0161).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: the Operator cites in its P-OPS§2.1 RECEIPT the ID of a DR that records acceptance of the M-0007 RUNLOG and the review of its 8 pilot images (MOM-B2-S07, GRAD-B2-S02, FATH-B2-S01/S05/S07, POD-B2-S01/S02/S03) by a named reviewer (the Principal and/or ORCH-PS-MAIN) under RS-PS-03 clause 2.4 / DR-0161; if no such DR exists, STOP; run on or before 2026-12-14 (F-0044 expiry) or after an F-0044 refresh; the app-created 01-generated folder exists (ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW; drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; A-0025 r1 accepted
actions:
 1. tools/ps_generate.py (GitHub Actions workflow ps-generate.yml) → Gemini generateContent, one call per planned image (42), payload projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id> inside the existing 01-generated folder, ID 1mC0Tjx51eo4Y8y9fJQ29E9CYiaP1CbDW) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: not reverted by design: records kept per DR-0163 (filing only, no external effect)
canary: none of its own — M-0007 (8-image batch-2 canary) is the canary for this run; the runner still stops if any of the first 3 images is below 4.0 MP · verify: the Orchestrator reviews the RUNLOG, provenance and images before curation
expected after / verification: 42 Drive files and 42 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 9.00 (basis: 42 × USD 0.151 per image, F-0044 4K standard ≈ USD 6.34)
rollback plan: delete the Drive run folder only; the asset counter, provenance CSV and RUNLOG are kept (DR-0163)
extra stop conditions (beyond P-OPS§4): cost cap USD 9.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:8a90bf53a0eee300023fef27ac52cfa45404e9a74d5c11ba7eba9cef9842a7fa
approvals: APPROVED ORCH-PS-MAIN 2026-11-28T07:59Z
=== END MANIFEST ===
