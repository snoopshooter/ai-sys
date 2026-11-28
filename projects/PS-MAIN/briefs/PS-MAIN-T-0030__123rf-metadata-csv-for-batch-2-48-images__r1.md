=== BRIEF PS-MAIN-T-0030 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R2   rule set: RS-PS-07@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0
model: Claude Sonnet (vision-capable executor; DR-0166)   audit plan: self-check + A1 (R2; A2 by sampling, L4§2.1)
tools allowed: Read, Write (projects/PS-MAIN/outputs/ only), Bash read-only; Claude in Chrome only for the Drive thumbnail URLs (https://drive.google.com/thumbnail?id=<drive_file_id>&sz=w1600) when a description needs a second look; no commits   deadline / budget: this session
GOAL (why): The Principal will submit batch 2 to 123RF himself and asked for a 123RF upload CSV in the format of the sample he supplied.
DELIVERABLE (what, one sentence): A 123RF upload CSV for the 48 OK batch-2 images in the Principal's sample format, with a short report.
INPUTS:
 - Format: projects/PS-MAIN/inputs/123rf-csv-sample__principal-20261128.csv — header `"oldfilename","123rf_filename","description","keywords","country"`, every field double-quoted, keywords comma-separated with no spaces after commas.
 - Accepted metadata: projects/PS-MAIN/outputs/PS-MAIN-A-0026__metadata-batch-2__r2.md (review table with visible-content notes, titles) and PS-MAIN-A-0026__metadata-batch-2-adobestock__r2.csv (48 OK rows: Filename, Title, Keywords). Audit minors to apply here: A1 r2 FND-R2-1 (A-1057 lacks 'lemon' — add it first) and FND-R2-2 (weak terms in lead keyword slots of A-1069, A-1061, A-1053, A-1043 — move them back).
 - Batch-1 description style: projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r4.md table (one or two sentences of visible detail, ending 'AI-generated image.').
CONSTRAINTS:
 - DR-0172 (Principal): oldfilename = the Adobe CSV Filename WITHOUT '.jpg'; 123rf_filename = empty string; country = empty string; rows = exactly the 48 OK images of A-0026 r2 in the same order (A-1049, A-1052 excluded).
 - Description (F-0122, F-0131, F-0123, AM-0018): English, required, one or two sentences that add visible detail (composition, colours, setting, where the empty space is) and do not restate the title word for word; end with 'AI-generated image.'; describe only what is visible (RS-PS-07§2.2, DL-PS-2§2.5).
 - Keywords: reuse the A-0026 r2 keywords (≥ 7 each, F-0122; no maximum published), apply FND-R2-1/2, comma-separated without spaces as in the sample.
 - 123RF content rules (F-0018 #7, F-0019): no company/product/brand names, dates or years, trademarks, real places or people, camera brands, copyrighted keywords.
 - The 123RF AI category 'AI Generated Images' (F-0018 #2) and License Type 'Commercial' (F-0132) have no CSV column: list them as portal steps in the report.
 - UTF-8 without BOM; quoting as in the sample.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-07): Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format.
 2. 48 rows; header and quoting identical to the sample; every oldfilename equals an A-0026 r2 Filename minus '.jpg'; 123rf_filename and country empty; every description ends 'AI-generated image.' and is not a copy of the title; script check reported.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0027__metadata-batch-2-123rf__r1.csv and projects/PS-MAIN/outputs/PS-MAIN-A-0027__metadata-batch-2-123rf__r1.md (portal steps, script check, OUTPUT block).
OUT OF SCOPE: uploading; editing images; the 2 REVIEW images; changing A-0026.
RELEVANT DECISIONS / FACTS: DR-0170, DR-0171, DR-0172; F-0018, F-0019, F-0122, F-0123, F-0131, F-0132 — grep these IDs only.
=== END BRIEF ===

<!-- Before sending: run the self-sufficiency test (RS-CORE-01§3.7), then build the load-set:
python3 tools/kit.py pack --type execution --ruleset RS-PS-07 --profile projects/PS-MAIN/profile.md --brief projects/PS-MAIN/briefs/PS-MAIN-T-0030__123rf-metadata-csv-for-batch-2-48-images__r1.md -o /tmp/pack_PS-MAIN-T-0030.md -->
