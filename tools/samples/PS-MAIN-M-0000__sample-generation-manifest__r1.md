SAMPLE ONLY — for `--dry-run` demonstrations and tests. ID PS-MAIN-M-0000 is reserved for samples; the runner
refuses to execute it for real (real runs accept only manifests filed in projects/PS-MAIN/manifests/).

=== MANIFEST PS-MAIN-M-0000 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive media/01-generated / production   risk: R1   gate: ORCH
objective: Generate the images planned in the sample prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1).
source artifacts: tools/samples/PS-MAIN-sample-prompt-batch__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight resolves the 01-generated folder)
expected before: at most one app-created 01-generated folder visible to the runner (drive.file scope, DR-0060); asset counter readable; no earlier run of this manifest generated images
actions:
 1. tools/ps_generate.py → Gemini generateContent, one call per planned image, payload tools/samples/PS-MAIN-sample-prompt-batch__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id>; 01-generated itself in My Drive root if none exists yet) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, RUNLOG and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: yes (git revert)
canary: first 3 images checked for size (min MP) · verify: provenance row per file · then the rest of the batch
expected after / verification: one Drive file and one provenance row per generated image; counts in the run summary reconcile with the batch
rollback plan: delete the Drive run folder; revert the commit
extra stop conditions (beyond P-OPS§4): cost cap USD 2.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:35e2f6235748dda5242e8fde613aea2a83a032e7da65e3702a4801daeb631d8a
approvals: APPROVED ORCH-PS-MAIN (SAMPLE — illustration only, not a real approval; no timestamp, so a real run would refuse it)
=== END MANIFEST ===
