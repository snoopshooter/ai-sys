SAMPLE ONLY — for `--dry-run` demonstrations and tests. ID PS-MAIN-M-0000 is reserved for samples; the runner
refuses to execute it for real (real runs accept only manifests filed in projects/PS-MAIN/manifests/).

=== MANIFEST PS-MAIN-M-0000 ===
project / target / environment: PS-MAIN / Google Gemini API generateContent + Google Drive media/01-generated / production   risk: R1   gate: ORCH
objective: Generate the images planned in the sample prompt batch and store the originals, unmodified, in Drive 01-generated/<run-id>/ with provenance (RS-PS-04§2.1).
source artifacts: tools/samples/PS-MAIN-sample-prompt-batch__r1.csv (revision r1)
backup / export: none needed — new files only, nothing is overwritten (read-only preflight lists the 01-generated folder)
expected before: Drive media folder 1ie4i7BRZqh6oDTW6cM6Yl7E-gWjb8hJt contains exactly one 01-generated folder; asset counter readable
actions:
 1. tools/ps_generate.py → Gemini generateContent, one call per planned image, payload tools/samples/PS-MAIN-sample-prompt-batch__r1.csv revision r1   reversible: yes (generated files can be deleted from Drive; spend is not reversible but capped)
 2. Drive files.create (folder 01-generated/<run-id>) and resumable upload of each image as returned   reversible: yes (delete the run folder)
 3. Commit provenance CSV, run summary and asset counter to projects/PS-MAIN/runs/ and tools/state/   reversible: yes (git revert)
canary: first 3 images checked for size (min MP) · verify: provenance row per file · then the rest of the batch
expected after / verification: one Drive file and one provenance row per generated image; counts in the run summary reconcile with the batch
rollback plan: delete the Drive run folder; revert the commit
extra stop conditions (beyond P-OPS§4): cost cap USD 2.00; min MP 4.0; model gemini-3.1-flash-image; imageSize 4K
checksum: sha256:b3faa24a443ed8b97233ca9bcaf6ce6804ece480ee401df856dfe59ae983e74e
approvals: APPROVED (SAMPLE — illustration only, not a real approval)
=== END MANIFEST ===
