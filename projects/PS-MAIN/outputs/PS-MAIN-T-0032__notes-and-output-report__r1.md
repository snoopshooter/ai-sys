# PS-MAIN-T-0032 — Batch 3 prompt batches: notes and Output Report — r1

Task PS-MAIN-T-0032 (RS-PS-03@1.0.0, risk R1). Produced by EXEC (Claude Sonnet, executor subagent). Status: SUBMITTED, not accepted; acceptance belongs to ORCH-PS-MAIN (L4 clause 8.1).

## Files

| artifact | file | rows | pilot flag |
|---|---|---|---|
| PS-MAIN-A-0029 r1 | projects/PS-MAIN/outputs/PS-MAIN-A-0029__prompt-batch-b3-canary__r1.csv | 9 | yes |
| PS-MAIN-A-0030 r1 | projects/PS-MAIN/outputs/PS-MAIN-A-0030__prompt-batch-b3-remainder__r1.csv | 41 | no |

Source: PS-MAIN-A-0028 r3 (accepted, DR-0179). Header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`; variant V1; parameters empty; image count 1.

- Canary (9, in A-0028 order): SUMR-B3-S01, S07, S10; SKIN-B3-S02, S06, S09; BTS-B3-S01, S06, S10.
- Remainder (41): SUMR S02-S06, S08, S09 (7); SKIN S01, S03, S04, S05, S07, S08, S10 (7); BTS S02-S05, S07-S09 (7); SUR S01-S10 (10); HOME S01-S10 (10). Rows keep A-0028 order (SUMR, SKIN, BTS, SUR, HOME).
- Union 50, overlap 0.

## Construction

- Each prompt begins "Photorealistic stock photograph:", then subject, setting, view, light, mood and a lens look, built from the A-0028 row (description, ratio, copy-space position). Each ends with a copy-space sentence naming the A-0028 position and "No people, no text, letters, numbers or logos anywhere in the image." (RS-PS-03 clause 2.2; brief constraints.)
- Negative prompt = base list (text, letters, numbers, logos, watermark, signature, people, hands, faces, body parts) + theme additions + the row's QC risks from A-0028, phrased as defects to avoid. Theme additions: SKIN labels, printed packaging, pseudo-text, brand marks; BTS printed notebook covers, letters or numbers on supplies, brand marks; HOME readable displays, digits, manufacturer logos, house numbers; SUMR and SUR brand marks (my addition, harmless, not required by the brief).
- Prompts are 40-110 words each (checked by script; all within range). English, self-contained, no seeds (parameters empty).
- Subjects were taken from the A-0028 nameable-subject column so each render names the specific item (AM-0018) and stays distinct (DR-0156): e.g. peppermint, honeydew, rose quartz roller, brass hand school bell, wood heating pellets.
- Wording choices to stay clear of names (DL-PS-1 clause 2.1): "plain brown paper" instead of the A-0028 "kraft paper"; "modelling clay" with no product word; no maker, brand or artist names anywhere.

## Audit Minors and Notes applied (brief criterion 4)

The A2 audits r1-r3 (T-0031) left these items that touch prompts:
1. r1 FND-5 (Minor, QC cells understated) was fixed in A-0028 r2. Applied here: every named geometry, contact, repeated-detail, refraction and text-attraction risk of each row is carried into its negative prompt (all 50 rows). Examples: SKIN-B3-S06 (merged or identical shea nuts), BTS-B3-S06 (malformed binder clip, clip fused into the folder edge), BTS-B3-S10 (distorted brass reflections, malformed handle or clapper), SUMR-B3-S07 (straw passing through the coconut wall, striped or printed straw), SKIN-B3-S05 (spatula fused into the clay, repeated eucalyptus leaves).
2. r1 FND-6 (SKIN-B3-S05 spatula contact and leaf detail): carried into the SKIN-B3-S05 negative prompt (remainder CSV).
3. r1 FND-7 (Note, facts not re-verified): no prompt effect; carried as a limitation below.
4. r2 FND-2 and r3 FND-1 (Notes): revision-control only, no prompt effect.
5. DR-0179 carry-over: hold judgement on SUMR-B3-S04 and S09 (glass-led, high risk) until the SUMR canaries pass review. Nothing is changed in the CSVs; both rows are in the remainder CSV, so the Orchestrator can drop or hold them when it writes the remainder manifest.

No shot was re-specified; no audit finding required a change to a shot concept.

## Validation (read-only)

`tools/ps_generate.py --dry-run` rejects absolute manifest paths, so I called its `main()` with `--dry-run` and a scratch repository root under /private/tmp/claude-501/t0032/root, holding a copy of each CSV and a scratch manifest (id PS-MAIN-M-0097, a copy of the M-0007 layout, with its own computed checksum, cost caps USD 3.00 and 8.00). No real manifest was used or created, no network calls, no files written under registers/ or governance/.

| batch | plain dry-run | rows / images | estimated cost | CSV checks (strict preflight) |
|---|---|---|---|---|
| canary A-0029 | exit 0 | 9 / 9 | USD 1.359 | prompt batch valid (RS-PS-03 clause 3.1) 9 rows PASS; cost within cap PASS |
| remainder A-0030 | exit 0 | 41 / 41 | USD 6.191 | prompt batch valid 41 rows PASS; cost within cap PASS |

`--dry-run --strict` exits 2 for both only because of one FAIL, "manifest filed in projects/PS-MAIN/manifests", which is true by construction of the scratch manifest (it lives outside the repository). Every check on the CSVs, checksum and costs passes. The real manifests will be filed in the repository and need a re-run of strict preflight.

Independent CSV check (Python csv module): 9 and 41 rows; header exact; shot IDs unique; union 50; overlap 0; all aspect ratios equal to the A-0028 ratio and in the F-0043 list; all prompts start with the required prefix; every prompt contains "copy space" and "No people, no text"; every negative prompt contains the base list and the theme additions; pilot flag yes on exactly the 9 canaries.

## Output Report (RS-CORE-02 clause 4)

```
=== OUTPUT PS-MAIN-T-0032 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0
deliverable: PS-MAIN-A-0029 r1 (canary CSV, 9 rows), PS-MAIN-A-0030 r1 (remainder CSV, 41 rows), this notes file
criteria:
 1 ✓ RS-PS-03 criteria (clause 4.1): one row per variant (V1); zero forbidden names (manual scan plus the "kraft" avoidance; no brand, artist or character names); parameters empty (valid); aspect ratios equal the A-0028 ratios and are in the F-0043 list (dry-run: ratio check passed for all 50 rows)
 2 ✓ canary 9 rows, pilot yes; remainder 41 rows, pilot no; union 50 = A-0028 shots, overlap 0; both CSVs validated by ps_generate dry-run (exit 0 plain; strict fails only on the scratch manifest location, see Validation)
 3 ✓ every prompt has a copy-space sentence and the no-text sentence; every negative prompt has the base list, the theme additions and the row's QC risks
 4 ✓ prompt-relevant audit Minors and Notes listed in "Audit Minors and Notes applied"
decisions taken (with citations): V1 only and the shot IDs and order of A-0028 (brief); canary split per A-0028 r3 and DR-0179 (RS-PS-03 clause 2.4, DR-0161); QC risks of each row turned into avoid terms (A2 r1 FND-5, FND-6); "brown paper" instead of "kraft paper" and no product words (DL-PS-1 clause 2.1, L6 clause 2.2); "brand marks" added to SUMR and SUR negatives beyond the brief (low-risk addition); no seeds set (the brief allows empty); lens looks added to every prompt as photographic terms (RS-PS-03 clause 2.2); scratch manifest with a computed checksum used only for validation
facts used: F-0043 (ratios), F-0045 (SynthID; nothing in the prompts touches it), F-0044 (price used by the dry-run estimate) — statuses as stated in the brief; not re-checked in the register   new facts found: none
self-check: rule set ✓ · L6 ✓ (no IP, no claims; SKIN prompts carry no efficacy wording) · scope ✓ (no manifest, no real run, no metadata, no shot changed)
known limitations:
 - No image was generated or viewed; prompt adherence (subject legibility, copy space, absence of pseudo-text) is untested until the canary run (RS-PS-03 clause 2.4).
 - The dry-run validates format, ratios and cost only, not prompt quality or forbidden-name content; the name check was by reading.
 - Strict preflight was not passed in this task because the manifest must be a repository file; re-run it on the real manifest.
 - A-0028 limitation carried: F-0008, F-0018, F-0043 and the timing estimates were not re-verified (A2 r1 FND-7).
 - The estimated cost uses USD 0.151 per image (F-0044 standard 4K); the real manifests set their own caps.
suggestions (out of scope): (1) hold SUMR-B3-S04 and S09 out of the remainder run until the SUMR canaries pass (DR-0179); (2) if the SKIN or BTS canaries show printed marks on blank items, add a stronger "plain, unprinted surface" wording to the other rows of that theme before the remainder run; (3) the remainder cost estimate is USD 6.191 for 41 images, so a cap of about USD 7.00 is enough.
amendment proposals: none
=== END OUTPUT ===
```
