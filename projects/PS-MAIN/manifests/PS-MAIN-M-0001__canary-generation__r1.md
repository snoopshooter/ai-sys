=== MANIFEST PS-MAIN-M-0001 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive 01-generated / production   risk: R1   gate: ORCH
objective: Pilot canary — generate the 21 canary prompts (one image each) of the pilot prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1); check size, cost, Drive saving and prompt adherence before any further manifest (DR-0071).
source artifacts: projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r2.csv (revision r2)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: no app-created 01-generated folder yet, or exactly one (drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images; T-0014 r2 accepted
actions:
 1. tools/ps_generate.py → Gemini generateContent, one call per planned image (21), payload projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r2.csv revision r2   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id>; 01-generated itself in My Drive root if none exists yet) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: yes (git revert)
canary: this whole 21-image run is the canary of the 245-image pilot (DR-0071 option b); the runner also stops if any of the first 3 images is below 4.0 MP · verify: orchestrator reviews the RUNLOG, provenance and images before any further manifest
expected after / verification: 21 Drive files and 21 provenance rows (or fewer with documented blocks/stops); RUNLOG counts reconcile; spend ≤ USD 5.00
rollback plan: delete the Drive run folder; revert the commit
extra stop conditions (beyond P-OPS§4): cost cap USD 5.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:afa5f7bfa03c6e7294a3993c8b5d602be616c3e1151ade0dd041cba63ae97d39
approvals: DRAFT — not approved (awaiting T-0014 r2 acceptance)
=== END MANIFEST ===
