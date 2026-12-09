# PS-MAIN-T-0035 — Batch 4 prompt batches: notes and Output Report — r1

Artifacts: PS-MAIN-A-0034 r1 (canary, 12 rows) and PS-MAIN-A-0035 r1 (remainder, 38 rows). Status: SUBMITTED, not accepted; acceptance belongs to ORCH-PS-MAIN (L4 clause 8.1).

=== RECEIPT PS-MAIN-T-0035 ===
type: execution   rule set: RS-PS-03@1.0.0   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0
deliverable: two runner-format prompt CSVs for the 50 accepted A-0033 r2 shots (12 canary, 38 remainder, V1 only) plus this notes and Output Report file.
inputs received: brief, load-set, A-0033 r2, A-0034 (T-0034) A2 audits r1 and r2, DR-0186, DR-0188, DR-0191 to DR-0193, runner samples and batch-3 style, ps_generate.py. inputs missing: none.
questions: none — starting
=== END RECEIPT ===

## 1. Files

| file | rows | pilot flag | shots |
|---|---|---|---|
| projects/PS-MAIN/outputs/PS-MAIN-A-0034__prompt-batch-b4-canary__r1.csv | 12 | yes | TAX-B4-S01, S03, S04; JUL4-B4-S01, S02, S03; EARTH-B4-S01, S02, S10; CLEAN-B4-S03, S04, S05 |
| projects/PS-MAIN/outputs/PS-MAIN-A-0035__prompt-batch-b4-remainder__r1.csv | 38 | no | the other 38 A-0033 r2 shots |

Both files use the header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`; variant V1; parameters empty (no seeds); image count 1. Rows follow A-0033 order (TAX, JUL4, EARTH, CLEAN, HOME) within each file.

## 2. How each prompt is built (RS-PS-03 clauses 2.1 to 2.3)

- Begins "Photorealistic stock photograph:", then subject and setting, viewpoint and subject position, light and mood, a lens look, a copy-space sentence naming the same region as the shot list, and the closing sentence "No people, no text, letters, numbers or logos anywhere in the image." Prompt length 69 to 107 words (limit 40 to 110).
- Content is described in photographic terms only; no artist, brand, work or character names (DL-PS-1 clause 2.1). Descriptive material or technique words (kraft, galvanised, kintsugi, metro tile) are not names of brands or works.
- Negative prompt = base list (text, letters, numbers, logos, watermark, signature, people, hands, faces, body parts) + the row's QC risks from A-0033 r2 written as failure descriptions + the brief's theme additions (TAX, JUL4, EARTH, CLEAN, HOME). The runner appends them as "Avoid: ...".
- Aspect ratios copied from the A-0033 r2 orientation column (all within F-0043 ratios); a script compared all 50.
- Lesson DR-0186 (markings on tools and devices): wherever a tool, device, container or equipment appears, the prompt states it is plain, blank and unmarked (for example the hole punch, power strip, dryer dial, shower head, squeegee, grout brush, mower, pail) and the negative prompt names markings, stamps, plates or labels.
- Lesson DR-0188 and AM-0018: each prompt keeps the shot-list subject, setting and composition as written, with the nameable subject stated plainly; nothing was generalised to a studio still life.

## 3. Audit Minors and Notes reflected (criterion 4)

| item | prompt effect |
|---|---|
| A-0034 A2 r1 FND-5 (EARTH-B4-S05) | The prompt states that the weathered window frame and brick base are the dominant subject filling most of the frame, lettuces secondary, "not a seedling close-up"; the negative prompt adds "seedling close-up crop" and "cold frame reduced to a generic seedling tray". |
| A2 r1 FND-6 / DR-0192 | Already resolved in A-0033 r2 (HOME-B4-S01, S03, S08, S10 replaced); prompts use the r2 subjects. HOME-B4-S01 dryer and S08 fridge-freezer state the unmarked dial, panel and handles. |
| A2 r1 FND-4 (JUL4-B4-S01 vs FATH-B2-S08) | Note, no correction required. The prompt keeps sparklers in a sand bucket as hero, with no camp objects or fire pit. |
| A2 r1 FND-3 (TAX-B4-S01, S02 near BTS-B3-S06) | Logged without change (DR-0192(2), AM-0020). The prompts keep the shot-list distinctions (archive boxes on steel shelving; pigeonhole cabinet with envelopes) and add no folders or clips. |
| A2 r1 FND-7 (supply claims are judgment) | Not prompt-relevant; no supply claims appear in prompts. |
| A2 r2 FND-1, FND-2 | Shot-list wording only; not prompt-relevant. |

## 4. Validation (criterion 2)

- Python CSV check (run from the repo, read-only): 12 and 38 data rows; 50 unique shot IDs equal to the 50 A-0033 r2 shot IDs, no overlap; pilot flag yes in A-0034 only, no in A-0035 only; aspect ratio equals A-0033 r2 for all 50; every prompt starts with the required prefix and contains "copy space" and "no text"; every negative prompt contains the ten base terms; word counts 69 to 107.
- Theme additions are applied by a script from the brief's lists, one theme per shot-ID prefix (checked by the script construction, plus the dry-run output of prompts being sent).
- Runner dry-run: `tools/ps_generate.py --dry-run` (plain, no network), run with a scratch repository root under /private/tmp/claude-501/b4 holding copies of the two CSVs and a scratch manifest derived from the sample manifest with the CSV path replaced. Result: A-0034 "prompt batch valid (RS-PS-03 clause 3.1) — 12 rows", 12 images planned; A-0035 "prompt batch valid — 38 rows", 38 images planned. Every other prompt-batch check passed (model, imageSize, price, file name and revision). The only FAIL lines were artifacts of the scratch sample manifest, not of the CSVs: its declared checksum (the sample's own) and its USD 2.00 cost cap (38 images at USD 0.151 = USD 5.738 exceeds it). The real manifests M-0011 and M-0012 set their own caps; I did not read or run them (out of scope).
- Not run: strict dry-run against M-0011 and M-0012, and any real generation.

## 5. Output Report

=== OUTPUT PS-MAIN-T-0035 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 (+ ratified pending AM-0015 to AM-0020 as listed in the load-set)
deliverable: PS-MAIN-A-0034 r1 (canary CSV, 12 rows), PS-MAIN-A-0035 r1 (remainder CSV, 38 rows), this file.
criteria: 1 met, evidence section 2 and 4 (one row per variant; no forbidden names; parameters empty and accepted by the runner; ratios equal to A-0033 r2) · 2 met, evidence section 4 (12 + 38 = 50, no overlap, flags yes/no, dry-run valid for both) · 3 met, evidence section 2 and 4 (copy-space wording, no-text sentence, base avoid list, row QC risks, theme additions in every row) · 4 met, evidence section 3.
decisions taken (with citations): V1 only and image count 1 (brief); prompt style from batch-3 CSVs (DR-0184); QC risks turned into negative-prompt failure phrases (RS-PS-03 clause 2.3); "unmarked, blank" wording for tools and devices (DR-0186); EARTH-B4-S05 framing (A2 r1 FND-5); no seeds, so the runner chooses them (parameters field optional, RS-PS-03 clause 2.1).
facts used: F-0043 (ratios), F-0045 (SynthID, no prompt effect) — status as recorded in the brief (VERIFIED); no new facts found.
self-check: rule set ✓ · L6 ✓ (no trademarks, artist names or likenesses; people-free) · scope ✓ (only the three output files written; scratch files under /private/tmp/claude-501/b4)
known limitations: (a) Prompt quality is not tested against the generator; the pilot canary exists for that (RS-PS-03 clause 2.4, DR-0161). (b) Some theme palettes (JUL4 red, white and blue objects; TAX envelopes and paper) can still attract pseudo-text or star shapes; they are named in the negative prompts and are curation checks (DL-PS-1 clause 3.1). (c) The runner has no negative-prompt field; the "Avoid:" suffix lengthens the prompt sent. (d) The dry-run used a scratch sample-derived manifest, so the real M-0011 and M-0012 were not validated here. (e) Theme-addition and base-list presence is by script construction and a base-list check, not an independent audit.
suggestions (out of scope): run the strict dry-run against M-0011 and M-0012 before approval; confirm the M-0012 cost cap covers 38 images (USD 5.738 at F-0044 price, before margin); after the canary review, consider seeds only if reproducibility is wanted.
amendment proposals: none
=== END OUTPUT ===
