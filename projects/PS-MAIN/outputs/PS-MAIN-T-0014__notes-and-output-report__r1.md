# PS-MAIN-T-0014 — Notes and Output Report — r1

| field | value |
|---|---|
| task | PS-MAIN-T-0014 (RS-PS-03@1.0.0, risk R1). Brief: projects/PS-MAIN/briefs/PS-MAIN-T-0014__gemini-prompt-batches-for-the-pilot-shot-lists__r1.md |
| artifacts | PS-MAIN-A-0012 r1 (canary prompt batch), PS-MAIN-A-0013 r1 (full prompt batch). Status: SUBMITTED, not accepted. Acceptance belongs to ORCH-PS-MAIN (L4§8.1). |
| produced by | EXEC (Claude Opus), Execution chat for T-0014 |
| date | 2026-11-16 |
| input | PS-MAIN-A-0011 r3 (ACCEPTED, DR-0069; the file header still reads "SUBMITTED", see open point 5); PS-MAIN-T-0013 A1 audit r1 (FND-1, FND-2, Notes); runner format (tools/samples/PS-MAIN-sample-prompt-batch__r1.csv); F-0043, F-0044, F-0045 |

## 1. Files and counts

| file | rows | sha256 |
|---|---|---|
| projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r1.csv | 21 (MOM 4, GRAD 4, SUR 3, FARM 3, HOME 3, BG 4), all V1, all pilot flag `yes` | 9b753faff48f3ce83ae50a4fbcb05bab6c52975e51cff24e66e2fca45bde2cc7 |
| projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch-full__r1.csv | 245 (MOM 43, GRAD 41, SUR 40, FARM 40, HOME 40, BG 41). Pilot flag `yes` on the same 21 canary V1 rows and `no` on the other 224. | 36d3d40b482e381a9a7e56a2e85bdf5208698b4700688ad003f7a5c5343bab19 |

Both files use the runner header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`, UTF-8 and LF line endings. Rows run in the order MOM, GRAD, SUR, FARM, HOME, BG, then S01–S20, then V1–V3. Each canary row is byte-identical to its row in the full batch.

Prompt length is 56–108 words (mean 73.4), counted by splitting on whitespace. The negative prompt is not counted.

## 2. Validation (what was actually run)

1. **Runner dry run (the brief's preferred check).** `tools/ps_generate.py` (the uncommitted working-tree revision) was used read-only. I imported it with `PYTHONDONTWRITEBYTECODE=1` and called `main([manifest, "--dry-run"], repo_root=/tmp/ps14root)`. The scratch repo root /tmp/ps14root held byte-identical copies of the two CSVs under projects/PS-MAIN/outputs/.
   - The manifests were scratch copies of tools/samples/PS-MAIN-M-0000. Only the batch path and the cost cap were changed: USD 5 for the canary batch, USD 45 for the full batch. The checksum was recomputed with the runner's own `manifest_checksum`.
   - **Canary batch:** every check PASS, including `prompt batch valid (RS-PS-03§3.1) — 21 rows`; exit 0.
   - **Full batch:** every check PASS, including `prompt batch valid (RS-PS-03§3.1) — 245 rows`; exit 0.
   - Only warning: "approval timestamp missing". This is expected, because the sample manifest is unapproved. It does not concern the batch.
   - The dry run was non-strict. Strict-only checks (the manifest filed in projects/PS-MAIN/manifests, approval age) were not exercised and do not concern the CSV.
   - Nothing was written to the repository by the dry run, and no network call was made.
2. **Independent cross-check against A-0011 r3** (my own script in /tmp, reading the shot-list table). It confirmed the following, with 0 errors:
   - 120 shots, 245 enumerated variants and 21 canaries were parsed from the shot list.
   - The CSV (shot ID, variant) set equals the shot-list set exactly, with no duplicates and the required theme order.
   - Every row's aspect ratio equals the shot's orientation.
   - Pilot flag is `yes` if and only if the row is a canary shot's V1.
   - `parameters` is empty on every row, and image count is 1.
   - Every prompt has 40–110 words and contains "copy space" and "no text".
   - Every negative prompt contains text, letters, numbers, logos, watermark, signature, people, hands, faces and body parts.
   - No prompt refers to another variant (no "same as V1").
3. **Forbidden-name screen (DL-PS-1§2.1).** I ran two checks:
   - a scan of all capitalised words that do not start a sentence: only "LED" and "L-shaped" were found;
   - a manual review of the full vocabulary of all prompts and negatives (1,365 distinct words).
   One trademark-derived term was found and replaced: "rockwool", see decision D5. No artist, brand, product, character, celebrity or work names remain. This is a manual screen; no trademark database was consulted.

Cost at 4K standard (derived from F-0044, which expires 2026-12-14):
- canary batch: 21 × USD 0.151 = USD 3.17;
- full batch: 245 × USD 0.151 = USD 37.00.

## 3. Decisions taken (with citations)

- **D1 — Prompt structure (RS-PS-03§2.1–2.2).** Every prompt is self-contained and follows the same order:
  1. a lead ("Photorealistic stock photograph:" or, for BG, "Abstract stock background image:");
  2. subject and setting from the shot description;
  3. the variant's viewpoint, scale and placement;
  4. light and mood;
  5. a lens look;
  6. a copy-space sentence naming the area in plain words;
  7. the fixed sentence "No people, no text, letters, numbers or logos anywhere in the image."

  For full-bleed rows (MOM-S11 V1, BG-S08 V1–V3, BG-S09 V1–V2, BG-S10 V2, BG-S11 V2), the copy-space sentence reads "Copy space: an even full-bleed texture with no single focal point…". This matches the shot list's "full-bleed; any overlay area". BG-S05 and BG-S20 V1 name their own copy areas (the frosted pane or strip; any single band).
- **D2 — Negative prompts (RS-PS-03§2.3; DR-0054).** The base list on every row is: text, letters, numbers, logos, brand marks, watermark, signature, people, hands, faces, body parts. Row-specific terms come from each shot's QC-risk column, for example pseudo-text surfaces, people intrusion, distorted glass, repetition or tiling, trade dress and landmarks.
  - "Watermark" asks for no visible watermark. It does not touch SynthID (F-0045), which is invisible and is kept (AM-0004).
- **D3 — Parameters left empty.** The brief allows empty or `seed=<int>`. Seed behaviour for gemini-3.1-flash-image is not in any VERIFIED fact (F-0043 is silent), so I set no seed rather than rely on unverified API behaviour (K§2.2). The runner then records seed `n/a` in provenance. See open point 1.
- **D4 — Aspect ratio, count, pilot flag (RS-PS-03§2.4, §4.1; DR-0057 (3)).**
  - The ratio is copied from each shot's orientation. All 8 ratios used are in F-0043 and in the runner's configured list.
  - Image count is 1 per variant, which gives 245 images and matches A-0011's 245.
  - The pilot flag is `yes` only on the 21 canary V1 rows.
- **D5 — FARM-S06: "rockwool" became "stone-wool growing cubes" (DL-PS-1§2.1, L6§2.2).** ROCKWOOL is a trademark, so the generic material name is used. The shot itself is unchanged.
  - "Kraft paper" (MOM-S01, S07, S17) is kept: it is a generic paper grade, not a brand reference.
- **D6 — A1 r3 Minors and Notes applied (brief INPUTS; DR-0069).**
  - **SUR-S10 V2 (FND-1).** Light from the upper left throws the berry's round shadow offset to the lower right "with a clear gap", which is the visible hover cue. The balloons "ring it loosely without covering it". The count claim is dropped ("small balloons"). The negative adds "balloons covering the strawberry, strawberry resting on the surface, shadow touching the strawberry". The V1 negative also carries "balloons covering the strawberry".
  - **HOME-S09 (FND-2 and the Note).**
    - V1: the light patches "touch only the far-left part of the wall; the right half of the wall stays evenly lit, free of light patches".
    - V2: "the upper right wall stays evenly lit and free of light patches".
    - Both negatives carry "window, window frame, curtains, furniture, light patches on the copy wall", and the prompt says "no window in view".
  - **SUR-S15 V2 (Note).** "Camera slightly raised above eye level, looking a little down".
  - **MOM-S03 (Note).** V1 is an "eye-level wide view", with the bottle small, a tall wall above and wide margins. V2 is a "tighter medium view from slightly below the sill", with only the tulip head and bottle neck, "much larger in frame", the base cut off, and an 85mm lens look with shallow depth of field.
  - **HOME-S12 (Note).** V1 is a "front eye-level close view of one wall", with the unit about a third of the frame width. V2 is a "wide three-quarter view of the whole room from a corner", with the unit small and a 24mm lens look.
  - **GRAD-S17 V2 vs GRAD-S06 (Note).**
    - S17 V2: a matte charcoal-black surface, one warm spotlight pool, the cap alone with curled streamers, no bokeh; negative "diploma, envelope, bokeh, navy surface".
    - S06: a dark navy surface, even light, a cap with a diploma and a blank envelope.
- **D7 — Small wording choices that stay inside the shot.** None of these changes a shot (out of scope).
  - MOM-S10: the petals are named "soft pink rose petals"; the shot list gives no colour.
  - HOME-S16: the turbine is "three-bladed", for the blade-count QC risk. This stays within the ≤ 3 count rule.
  - BG-S14 V1: the spectrum crosses "the upper half", so that the lower-half copy space stays clear.
  - GRAD-S17: "dark surface" is made "dark charcoal" (D6).
  - SUR-S20: the avoid terms are "white paper, printed paper", not "paper", because the prompt asks for a paper-airplane *shape* made from a leaf.
  - "Cafe" is written without an accent.

## 4. Output Report

```
=== OUTPUT PS-MAIN-T-0014 r1 ===
from: EXEC (Claude Opus), T-0014 execution chat   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L5@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 RS-PS-04@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
refs: brief PS-MAIN-T-0014; PS-MAIN-A-0011 r3; PS-MAIN-T-0013 A1 r1; DR-0052, DR-0054, DR-0057, DR-0060, DR-0069; F-0043, F-0044, F-0045
deliverable: PS-MAIN-A-0012 r1 (projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r1.csv, 21 rows);
             PS-MAIN-A-0013 r1 (projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch-full__r1.csv, 245 rows);
             this notes file.
criteria:
 1 ✓ RS-PS-03§4.1. One row per variant: the scripted comparison found the (shot, variant) set identical to A-0011 r3's
     245 enumerated variants. Zero forbidden names: capitalised-word scan plus a manual vocabulary review; "rockwool" replaced (D5).
     Parameters valid: all empty, and the runner's parse_parameters accepted them. Aspect ratios match each shot's
     orientation (scripted check, 0 mismatches).
 2 ✓ Canary CSV 21 rows; full CSV 245 rows. Runner dry run (tools/ps_generate.py working tree, scratch root /tmp/ps14root,
     scratch M-0000 manifests): "prompt batch valid (RS-PS-03§3.1) — 21 rows" and "— 245 rows", every check PASS, exit 0 both (§2).
 3 ✓ All 245 prompts contain a copy-space sentence and "no text"; all 245 negatives contain text, logos, watermark, people,
     hands (and letters, numbers, signature, faces, body parts). Scripted check, 0 misses.
 4 ✓ SUR-S10 V2, HOME-S09 V1/V2, SUR-S15 V2, MOM-S03 V1/V2, HOME-S12 V1/V2 and GRAD-S17 V2 (vs GRAD-S06) carry the
     A1 r3 items (D6).
decisions taken (with citations): D1–D7 in §3 (RS-PS-03§2.1–2.4, §4.1; DL-PS-1§2.1; L6§2.2; DR-0054; DR-0057 (3); K§2.2; AM-0004).
facts used: F-0043 VERIFIED (ratios, model); F-0044 VERIFIED, expires 2026-12-14 (cost estimate only; derived);
            F-0045 VERIFIED (SynthID kept; no prompt asks for its removal).   new facts found: none.
self-check: rule set ✓ · L6 ✓ (no IP names, no people, no artist styles, no excluded motifs from A-0011 §0, nothing prohibited) · scope ✓
            (only the three named files written; no shot changed; no manifest; generator not run; tools/ps_generate.py not edited).
known limitations:
 - None of the prompts has been generated or tested. Whether Gemini honours the copy-space placement, the no-text instruction,
   the SUR-S10 hover cue and the HOME-S09 light-patch placement can only be judged at the canary and at curation (RS-PS-05).
 - Validation was run against the uncommitted working-tree runner under audit; a later runner revision should be re-checked.
 - Forbidden-name screen is manual; no trademark database consulted.
 - Word counts are whitespace token counts.
 - No seeds are set, so a regenerated image will not be pixel-reproducible (D3).
suggestions (out of scope):
 - The full batch repeats the 21 canary V1 prompts, as the brief requires. If the canary and the full batch both run, those
   21 prompts are generated twice: 266 images, about USD 40.17 at 4K standard. The full-batch manifest may want to say whether
   that is intended (extra choice at curation) or whether to run only the 224 non-pilot rows (not done here: it would mean a new batch file).
 - RS-PS-03 could state how seeds are handled when the generator's seed support is unverified.
amendment proposals: none
=== END OUTPUT ===
```

## 5. Open points for ORCH-PS-MAIN

1. **Seeds (D3).** If reproducibility seeds are wanted, a short research check of Gemini's `generationConfig.seed` for image models is needed first. A seed column could then be added in r2 without changing any prompt.
2. **Canary prompts run twice.** See the suggestion in §4 (cost and duplicate images).
3. **Unverified ratio list.** The runner config's ratio list is marked "derived … not a VERIFIED fact". All 8 ratios used here are among those named in the brief from F-0043.
4. **F-0044 expiry.** F-0044 (price) expires on 2026-12-14. Re-verify it before a run after that date (L6§5.3).
5. **A-0011 r3 file header.** The header still says "status: SUBMITTED, not accepted", although REGISTRY and DR-0069 record it as ACCEPTED. This is a filing tidy-up for the orchestrator; executors do not edit it (L3§8.2).
