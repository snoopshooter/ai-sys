=== BRIEF PS-MAIN-T-0029 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R2   rule set: RS-PS-07@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0
model: Claude Sonnet (vision-capable executor; DR-0166)   audit plan: self-check + A1 (R2; second RS-PS-07@1.0.0 task after T-0019; A2 by sampling per L4§2.1 — the orchestrator decides at acceptance)
tools allowed: Read, Write (projects/PS-MAIN/outputs/ only), Bash read-only; Claude in Chrome ONLY to open the 50 Drive thumbnail URLs below and screenshot/zoom them (no other sites, no clicks, no downloads); no commits   deadline / budget: this session
GOAL (why): Batch 2 (50 images, M-0007 + M-0008, DR-0169) is generated; the Principal asked for the Adobe Stock upload CSV so he can submit the batch himself (as for the canary, DR-0148).
DELIVERABLE (what, one sentence): A metadata table with per-image review notes for the 50 batch-2 images plus one Adobe Stock upload CSV in the verified format.
INPUTS:
 - Images: the 50 originals are in Google Drive (run folders PS-MAIN-M-0007-run1-20261128T072337Z and PS-MAIN-M-0008-run1-20261128T080130Z). View EACH one yourself (RS-PS-07§1.1) in Claude in Chrome at https://drive.google.com/thumbnail?id=<drive_file_id>&sz=w1600 (1600 px long edge; the user's Chrome is signed in). Use `zoom` on any area that may hold text, logos, malformed parts or artefacts. Close the tabs you open when done.
 - Per-image data: projects/PS-MAIN/runs/PS-MAIN-M-0007__run-1-20261128T072337Z-provenance__r1.csv and PS-MAIN-M-0008__run-1-20261128T080130Z-provenance__r1.csv (columns asset_id, file_name, shot_id, aspect_ratio, drive_file_id, prompt_sent). The prompt is what was asked for, NOT what is visible — describe only the image.
 - Shot lists (subject, concept, use case): projects/PS-MAIN/outputs/PS-MAIN-A-0023__batch-2-shot-lists__r2.md.
 - Format model: projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001-adobestock__r4.csv (batch-1 CSV that Adobe accepted 9/10, DR-0150) and §2 'Limits and rules applied' of PS-MAIN-A-0016__metadata-M-0001__r4.md.
 - Pilot review of the 8 canary images: projects/PS-MAIN/runs/PS-MAIN-M-0007__pilot-review-20261128__r1.md.
CONSTRAINTS:
 - RS-PS-07§2.1–2.3, DL-PS-2§2 and §4: describe only what is visible; no places, events, identities, brands, trademarks, artist names; English.
 - Adobe CSV (F-0107, F-0010): header exactly `Filename,Title,Keywords,Category,Releases`; UTF-8 without BOM; Filename = the provenance file_name exactly; Title ≤ 70 characters, no "AI"/"generative AI"/tool/prompt terms (F-0008 #8); Keywords ≤ 49 (meets the 49/50 conflict C1), comma-separated, first 10 most important, specific visible content first (AM-0018); Category = one category NAME from the 21 in F-0125, closest match to the core subject (F-0127, F-0128; codes not relied on, DR-0094); Releases empty (no people or property).
 - The AI checkbox "Created using generative AI tools" has no CSV column (F-0008 #2, F-0010 #4): list it as an upload-time step in the OUTPUT, do not put it in the CSV.
 - AM-0018 pre-submission check per image: no all-caps or misspellings; concept keywords only when the image clearly conveys them; no release flag.
 - Seasonal themes: no year or date in titles/keywords; "Mother's Day", "Father's Day", "graduation" allowed where the image conveys it.
 - Review flag: if an image shows text/pseudo-text, a logo, a malformed object, people or body parts, or a visible AI artefact, mark it REVIEW in the table with the reason and leave it OUT of the CSV (do not edit images). Also flag near-duplicates within batch 2 or of batch-1 items (DR-0156 'similar images' rejection).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-07): Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format.
 2. 50 table rows (one per asset A-1027…A-1076) each with verdict OK or REVIEW and a one-line visible-content note; the CSV holds exactly the OK rows; a script check (count, title length, keyword count, header, encoding, filenames match provenance) is reported in the OUTPUT.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0026__metadata-batch-2__r1.md (review table + limits + upload-time steps + OUTPUT block) and projects/PS-MAIN/outputs/PS-MAIN-A-0026__metadata-batch-2-adobestock__r1.csv.
OUT OF SCOPE: uploading; downloading or editing images; Dreamstime/123RF CSVs (not requested); commits.
RELEVANT DECISIONS / FACTS: DR-0094, DR-0148, DR-0150, DR-0155 (AM-0018), DR-0156, DR-0161, DR-0167, DR-0169; F-0008, F-0010, F-0107, F-0110, F-0125, F-0127, F-0128 — grep these IDs in registers/DECISIONS.md and registers/FACTS.md; do not read whole registers.
=== END BRIEF ===

<!-- Before sending: run the self-sufficiency test (RS-CORE-01§3.7), then build the load-set:
python3 tools/kit.py pack --type execution --ruleset RS-PS-07 --profile projects/PS-MAIN/profile.md --brief projects/PS-MAIN/briefs/PS-MAIN-T-0029__adobe-stock-metadata-csv-for-batch-2-50-images__r1.md -o /tmp/pack_PS-MAIN-T-0029.md -->
