# PS-MAIN-T-0028 — Batch-2 prompt batches: notes and Output Report — r1

| field | value |
|---|---|
| task | PS-MAIN-T-0028 (RS-PS-03@1.0.0, risk R1). Status: SUBMITTED, not accepted. ORCH-PS-MAIN accepts (L4 clause 8.1). |
| artifacts | PS-MAIN-A-0024 r1, canary/pilot batch, 8 rows: projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv · PS-MAIN-A-0025 r1, remainder batch, 42 rows: projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv |
| produced by | EXEC (Claude Opus, executor subagent) |
| date | 2026-11-27 |
| stamp | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 (+ ratified pending AM-0015..AM-0018 as loaded) |
| refs | BRIEF PS-MAIN-T-0028; QBATCH Q-?1 answered by DR-0161 (criterion 2 amended: 8 + 42 rows); A-0023 r2 (accepted, DR-0160); AUDIT T-0027 A1 r1, r2; DR-0052, DR-0054, DR-0057, DR-0156, DR-0159; AM-0018; F-0043, F-0045 |

## 1. Contents

- **A-0024 (canary/pilot, all pilot yes), in this order:** MOM-B2-S07, GRAD-B2-S02, FATH-B2-S01, FATH-B2-S05, FATH-B2-S07, POD-B2-S01, POD-B2-S02, POD-B2-S03. This follows DR-0161, which applies RS-PS-03 clause 2.4 and DR-0057(3): 3 pilot prompts each for FATH and POD, the two new themes.
- **A-0025 (remainder, all pilot no):** the other 42 shots in theme order MOM (9), GRAD (9), SUR (9), FATH (5), POD (3), FARM (7), with shot order inside each theme as in A-0023. No canary row is repeated, so no shot is paid for twice (DR-0161).
- **Together:** A-0024 and A-0025 hold the 50 A-0023 shots, each exactly once.
- **Row format:** variant V1; parameters empty, so no seed and the runner records "n/a"; image count 1; aspect ratio copied from A-0023.

## 2. Prompt construction

- **Template**, as in the pilot rows of A-0012/A-0013 r2: "Photorealistic stock photograph: <subject and setting>. <view and placement>. <light, mood>. <lens look>. Leave the <A-0023 copy-space position> of the frame clean and empty as copy space. No people, no text, letters, numbers or logos anywhere in the image." This covers the photographic terms in RS-PS-03 clause 2.2 and the copy-space and no-text rules in brief criterion 3.
- **No-markings wording:** each row's wording from A-0023 is kept in the prompt word for word or nearly so, e.g. "no printed logo, number or line", "no measurement scale, numerals or printing", "no display, digits, lights or text". This follows the A-0023 Output Report suggestion and AM-0018: the named subject is stated plainly so it renders recognisably.
- **Negative prompt:** starts with the brief's base list "text, letters, numbers, logos, watermark, signature, people, hands, faces, body parts", then "brand marks", then the row's QC risks and the A-0023 exclusions (RS-PS-03 clause 2.3). The runner adds "Avoid: …" because Gemini has no negative-prompt field (tools/ps_generate.py build_prompt).
- **Audit items that affect prompts** (DR-0160; T-0027 A1 r2):
  - FND-13, GRAD-B2-S01: the prompt asks for tubing that "forms one continuous, unbroken line". The negative names "broken or disconnected tubing, extra earpieces, duplicated chest piece".
  - FND-13, GRAD-B2-S05: the prompt says "unwrapped wax crayons with no paper sleeves". The negative names "crayon paper sleeves, crayon wrappers, writing on the crayons, printing on the tray".
  - FND-15, GRAD-B2-S10: the cap is "hanging on a wall-mounted wooden coat hook, the cap partly cropped by the top edge of the frame". The negative names "cap resting on a surface".
  - FND-12, same-family rule: shots were not changed (out of scope). Each prompt keeps the subject, setting and composition specific to its A-0023 row, and the negatives exclude the nearest pilot motif where A-0023 names one. Examples: "teacup" for SUR-B2-S01/S02; "cloud, paper boat" for SUR-B2-S07; "balloons" for SUR-B2-S08; "peonies" for MOM-B2-S01/S04 and POD-B2-S04; "stainless table, LED grow lights" for FARM-B2-S02. This applies DR-0156 (Adobe similar-content rejection).
- **Forbidden names (DL-PS-1 clause 2.1):** none. A-0023 GRAD-B2-S06 says "Erlenmeyer flask", which comes from a person's name. To keep zero personal names the prompt says "conical laboratory flask" instead. "Chinese money plant", "French macarons" and the bean variety names (borlotti, black turtle, cannellini) are common or variety names, not brands or persons, so they are kept.
- **Lenses:** 50mm by default, 85mm for isolated studio objects, 100mm macro for macro rows, 35mm for wide scenes. This follows the pilot practice.

## 3. Validation (brief criterion 2)

- **Runner dry-run:** `python3 tools/ps_generate.py --dry-run` against a scratch manifest under /tmp was **refused before any checks**: "REFUSED: path must be repository-relative". The runner only accepts manifests inside the repository, and writing one there is out of scope for this task. So no dry-run of the runner was completed.
- **Equivalent check with the runner's own parser:** I imported tools/ps_generate.py and called `load_batch(<csv>, load_config(), "gemini-3.1-flash-image")`, which applies the runner's column, ratio, image-count, pilot-flag and seed checks. It made no network calls.
  - A-0024: 8 rows, 8 images, 8 pilot, errors: none.
  - A-0025: 42 rows, 42 images, 0 pilot, errors: none.
  - Longest prompt as sent, including "Avoid: …": 739 characters in A-0024 and 836 in A-0025.
- **Brief check script** (/tmp/t0028/check.py; scratch, not filed), against A-0023 r2. No errors in either file.
  - Rows: A-0024 = 8, A-0025 = 42; A-0024 order as DR-0161; theme order MOM, GRAD, SUR, FATH, POD, FARM in both files.
  - Coverage: no overlap between the files; their union equals the 50 A-0023 shot IDs.
  - Row fields: every row is V1, has empty parameters and image count 1; pilot flags are yes in A-0024 and no in A-0025.
  - Aspect ratios: every row matches its A-0023 row.
  - Prompt length: 64–104 words, within 40–110.
  - Required wording: every prompt has "copy space" and "no text, letters, numbers or logos"; every negative has all 10 base terms plus at least one row-specific term.
  - Forbidden names: a scan for common brand, artist and person names found none. The scan list is illustrative, not complete; the prompts were also checked by reading them.
- **Ratios used:** 1:1, 2:3, 3:2, 3:4, 4:3, 9:16, 16:9 and 21:9. All are in the runner's configured list for gemini-3.1-flash-image, and F-0043 (VERIFIED) gives 14 ratios from 1:8 to 8:1. The config's exact list is marked "derived", not VERIFIED.

=== OUTPUT PS-MAIN-T-0028 r1 ===
from: EXEC (Claude Opus, executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 (+ AM-0015..AM-0018 ratified pending)
refs: BRIEF PS-MAIN-T-0028; DR-0161; A-0023 r2; DR-0160
deliverable: PS-MAIN-A-0024 r1 (projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv, 8 rows) · PS-MAIN-A-0025 r1 (projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv, 42 rows, the remainder) · this notes file
criteria:
 1 ✓ RS-PS-03 clause 4.1: one row per shot variant (V1 only; 50 rows over the two files); zero forbidden names (section 2; "Erlenmeyer" replaced); parameters valid (all empty; the runner parser reports no errors); aspect ratios match A-0023 for all 50 rows (check script).
 2 ✓ (as amended by DR-0161) A-0024 = 8 rows, all pilot yes, in the DR-0161 order; A-0025 = 42 rows, all pilot no, theme order kept, no canary repeated; together all 50 shots exactly once. Validation: the runner's own load_batch reports no errors for either file. The literal `--dry-run` with a /tmp manifest was refused because the path is not repository-relative (section 3).
 3 ✓ Every prompt has a copy-space sentence with the A-0023 position and the no-text sentence. Every negative has the 10 base terms plus row QC risks (check script).
 4 ✓ DR-0160 items FND-13 (GRAD-B2-S01, S05) and FND-15 (GRAD-B2-S10) are in the prompts and negatives. FND-12 is handled through specific prompts and nearest-motif negatives (section 2).
decisions taken (with citations):
 - Canary/remainder split and pilot flags as DR-0161 (RS-PS-03 clause 2.4; DR-0057). A-0024 keeps the coordinator's FATH-before-POD order, consistent with the brief's theme order. DR-0161 lists the same set with POD first.
 - File names kept as in the brief, as the Orchestrator instructed. A-0025's slug therefore still says "full", although the file now holds only the 42-row remainder (described as "remainder" here). Renaming it is the Orchestrator's choice.
 - "Conical laboratory flask" replaces "Erlenmeyer flask" (DL-PS-1 clause 2.1, conservative reading: no personal names).
 - No seeds (brief: parameters empty or seed=<int>; pilot practice in A-0012/A-0013 r2).
 - Placement wording not given in A-0023 was derived from its copy-space cell. Examples: FARM-B2-S04 "roots in the left two-thirds" (copy space is the right third); GRAD-B2-S10 "partly cropped by the top edge" (DR-0160 "partial view"). Mood words were taken from A-0023. Where A-0023 gives only a concept (SUR-B2-S07, FARM-B2-S01/S06/S07), the concept is stated and no mood is added.
facts used: F-0043 (VERIFIED; ratio range), F-0045 (VERIFIED; SynthID, nothing in the prompts affects it), F-0044 (cited in DR-0161 for the double-cost reason; not otherwise used). new facts found: none.
self-check: rule set ✓ (RS-PS-03 clauses 2.1–2.4, 3.1, 4.1) · L6 ✓ (no trademarks, artist or work names, real persons or prohibited content; people-free per DR-0054; negatives exclude people and figures) · scope ✓ (only the three named files written; no manifests, generation, metadata or shot changes; governance/ and registers/ untouched)
known limitations:
 - The literal runner `--dry-run` was not completed (scratch manifest refused outside the repository). The equivalent parser check does not exercise manifest parsing, cost estimation or asset-ID planning.
 - The forbidden-name scan uses a finite list. Zero names also rests on my reading of the 50 prompts.
 - Whether the prompts render the subjects as intended (tubing continuity, unwrapped crayons, a partly cropped hanging cap, no markings on devices) is only known after generation and curation (RS-PS-04, RS-PS-05).
suggestions (out of scope): (1) Allow a `--batch-only <csv>` mode in ps_generate.py, or a /tmp manifest path for `--dry-run`, so prompt tasks can run the literal validation. (2) RS-PS-03 could state the per-new-theme pilot count (DR-0057/DR-0161) in its own text.
amendment proposals: none
=== END OUTPUT ===
