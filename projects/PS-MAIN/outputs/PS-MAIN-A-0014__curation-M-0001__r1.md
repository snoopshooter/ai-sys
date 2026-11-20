# PS-MAIN-A-0014 — Curation & visual QC, canary run M-0001 — r1

```
=== OUTPUT PS-MAIN-T-0016 r1 (artifact header) ===
from: EXEC (Claude Opus, vision)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R2   rule set: RS-PS-05@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-05@1.0.0
refs: PS-MAIN-T-0016 (brief), PS-MAIN-M-0001 (run 1, 20261116T130618Z), A-0011 r3 (shot lists), A-0012 r2 / A-0013 r2 (prompts), DR-0054, DR-0057, DR-0075, DR-0077, F-0008, F-0009, F-0018, F-0045
```

## 1. Scope and method

- **Files:** all 21 JPEGs of M-0001 run 1 (PS-MAIN-A-1006 … A-1026), one canary image (V1) per shot. They were matched by file name to the provenance CSV `projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv`. I did not re-check sha256 myself; the brief states the originals were verified.
- **What I inspected for each image:** `__view` (whole frame, 1600 px) and all four quadrants `__q1..q4` (close to 100 %) in `/tmp/curation/M-0001/`. Where a question needed it, I also made Pillow crops or measurements of the originals, saved under `/tmp/curation/extra/`, and these are named in the row. In the table, "V+Q" means view plus all four quadrants.
- **Coordinates** are pixels in the original file, `(x, y)` from the top-left corner.
- **Checks applied:**
  - DL-PS-1§3.1–3.2: text and pseudo-text, logos, watermarks, signatures, people, IP and trade dress.
  - DL-PS-1§4.1–4.6: anatomy, physics and logic, artifacts, text and symbols, commercial use, sensitivity.
  - The shot-list copy space was checked against A-0011 r3.
  - DL-PS-1§5 similarity.
  - The FIX/DISCARD boundary in the brief: a FIX must be something RS-PS-06 can repair without regenerating. Anything else is a DISCARD.
- **People-free check (DR-0054):** no image contains people, faces, hands or body parts.
- **Logo and IP check:** no image contains a logo, brand mark, crest, watermark or signature.

## 2. Curation table

Rank = commercial usefulness among the 19 images that go forward (KEEP + FIX). 1 = most useful. "—" = discarded.

| # | file | asset ID | shot | decision | reason codes | inspected · location / notes | fix instruction (RS-PS-06) | rank |
|---|---|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1006_mom-s01-vv1-i1.jpg | PS-MAIN-A-1006 | MOM-S01 V1 | FIX | ART | V+Q, plus a Pillow luminance check.<br>Peony and ranunculus bouquet in kraft paper. The paper has no tag, label or print, and the twine is plain.<br>The copy space (left half, blush paper) is clean except for 2 dust specks:<br>- (704, 2212): local minimum 201 vs median 215<br>- (851, 3069): 183 vs 210<br>No §3 issue. | Spot-heal or clone 2 specks, radius about 25 px, at (704, 2212) and (851, 3069), using the surrounding paper. No other change. | 5 |
| 2 | PS-MAIN-A-1007_mom-s05-vv1-i1.jpg | PS-MAIN-A-1007 | MOM-S05 V1 | FIX | ART | V+Q, plus a Pillow luminance check.<br>Petals, small blooms and eucalyptus are scattered around the frame edges, leaving an open centre exactly as the shot list asks.<br>One dark speck in the centre copy space at (3079, 1916): 161 vs median 217.<br>No text and no §3 issue. | Spot-heal 1 speck, radius about 30 px, at (3079, 1916). | 7 |
| 3 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | PS-MAIN-A-1008 | MOM-S08 V1 | KEEP | — | V+Q.<br>A single pink ranunculus near the left edge, top-down, on sage linen. Petal structure is plausible.<br>The linen has natural slubs and weave. The right two-thirds is free of objects, so it works as a textured copy area. | — | 14 |
| 4 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | PS-MAIN-A-1009 | MOM-S15 V1 | KEEP | — | V+Q.<br>Peonies in a plain pink ceramic pitcher, on a pink table against a pink wall. The pitcher has no pattern or mark.<br>The top third is clean wall. No §3 issue. | — | 10 |
| 5 | PS-MAIN-A-1010_grad-s01-vv1-i1.jpg | PS-MAIN-A-1010 | GRAD-S01 V1 | FIX | ART | V+Q, plus a Pillow luminance check.<br>Mortarboard with gold tassel on a rolled diploma with a red ribbon. The diploma shows no writing, crest or year (F-0018).<br>2 dust specks in the white copy space (left half):<br>- (482, 989): 181 vs 243<br>- (478, 2561): 187 vs 246 | Spot-heal 2 specks, radius about 25 px, at (482, 989) and (478, 2561). | 8 |
| 6 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | PS-MAIN-A-1011 | GRAD-S04 V1 | KEEP | — | V+Q.<br>Navy mortarboard on a plain matte ceramic piggy bank, seen from the rear three-quarter side. There is no coin slot, no coins, no currency symbol and no text.<br>The tassel strands are plausible. The left-half copy space (pale wall and blue surface) is clean. | — | 3 |
| 7 | PS-MAIN-A-1012_grad-s08-vv1-i1.jpg | PS-MAIN-A-1012 | GRAD-S08 V1 | KEEP | — | V+Q, plus a column-luminance profile of the backdrop (x 3000–5000, smooth falloff from 107 to 79 with no seam).<br>Black mortarboard. Two departures from the shot list:<br>- it hangs in the air with no support and no contact shadow, which is a stylised "levitating" look;<br>- it is seen from the front, not in side profile.<br>The lower edge of the skull is slightly uneven (q3), which is acceptable.<br>The right-half grey copy space is clean. No §3 issue. Ranked low because it is generic and stylised. | — | 18 |
| 8 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | PS-MAIN-A-1013 | GRAD-S11 V1 | KEEP | — | V+Q.<br>Gold silk tassel hanging from the top edge, slightly right of centre. There is no charm (F-0018). The knot and cord twist are plausible.<br>The left half and bottom are clean, mottled dark brown. Generic: it also reads as a curtain or decor tassel. | — | 16 |
| 9 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | PS-MAIN-A-1014 | SUR-S02 V1 | KEEP | — | V+Q.<br>An orange half with a kiwi interior, on a teal backdrop. The hard-light shadow is consistent with the key light. The juice drip and the rind/pith transition are plausible.<br>The right-half copy space is clean. Strong concept image. | — | 1 |
| 10 | PS-MAIN-A-1015_sur-s05-vv1-i1.jpg | PS-MAIN-A-1015 | SUR-S05 V1 | DISCARD | PHYS | V+Q, plus crops `/tmp/curation/extra/1015_table_edge.jpg` and `1015_square_crop.jpg`.<br>The cup and the cloud are good. However, the wooden table top has no right-hand end: it dissolves into the blue backdrop at about x 3100–3440, y 2400–3072 (view x 900–1000; left side of q4). This is impossible geometry (DL-PS-1§4.2).<br>A crop cannot fix it: the defect lies at the boundary of the required right-half copy space, and cropping it out would cut the saucer or remove the copy space. Cloning would mean inventing a table edge, which is more than "clone small artifact". | — | — |
| 11 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | PS-MAIN-A-1016 | SUR-S09 V1 | KEEP | — | V+Q.<br>Pear wearing a knitted scarf, on a concrete plinth against a sage backdrop. The pear has no face, eyes or arms. Knit stitches and fringe are plausible, and the plinth pores look natural.<br>The shadow falls consistently to the lower left. The right-half copy space is clean. | — | 4 |
| 12 | PS-MAIN-A-1017_farm-s05-vv1-i1.jpg | PS-MAIN-A-1017 | FARM-S05 V1 | KEEP | — | V+Q, plus 100 % crops `/tmp/curation/extra/1017_100pct_soil.jpg` and `1017_100pct_leaves.jpg`.<br>Microgreens in a plain, unmarked dark tray on a wooden shelf. There is no label or text.<br>The copy space at top and left (cream wall) is clean. A blurred shelf upright sits at the extreme left and right edges, which is acceptable.<br>At 100 % the leaves and soil look slightly over-sharpened and painterly, and the water beads on the tray rim look a little artificial (q4). This is a minor ART point, not a criterion failure.<br>The view is eye-level medium rather than the "leaf-level macro" requested. | — | 17 |
| 13 | PS-MAIN-A-1018_farm-s12-vv1-i1.jpg | PS-MAIN-A-1018 | FARM-S12 V1 | FIX | WEAK | V+Q, plus Pillow RGB samples of the background.<br>Basil plant with an exposed root ball and soil crumbs. Leaves and roots are plausible, with no pot or label.<br>The background is not pure white, as the "isolated cut-out look" requires. Patch means range from 238 (top right, around (3000–3500, 100–600)) to 254 (left edge). There is also a faint tonal step between wall and floor at about y 2280 (q3).<br>The top and sides are otherwise clean. | Select the plant, roots and soil crumbs (mask). Lift the background to RGB 255/255/255 with levels or curves on the inverse mask, removing the tonal step at about y 2280. Keep the soil crumbs and a soft contact shadow under the root ball. Do not resize. | 12 |
| 14 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | PS-MAIN-A-1019 | FARM-S14 V1 | KEEP | — | V+Q.<br>Lettuce leaf edge with water droplets in the lower right, under pink LED bokeh. The top-left copy space (dark blue and pink blur) is clean. No text.<br>At 100 % the vein texture looks slightly over-processed (q4). This is minor. | — | 6 |
| 15 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | PS-MAIN-A-1020 | HOME-S06 V1 | KEEP | — | V+Q.<br>White house model with a regular solar-panel grid on one roof pitch, a chimney, open windows and a door, on a wooden desk.<br>The background bookshelf spines are heavily blurred, with no legible marks or pseudo-text. The window and plants are at the right.<br>The left-half copy space (blurred wall and desk) is clean. | — | 2 |
| 16 | PS-MAIN-A-1021_home-s09-vv1-i1.jpg | PS-MAIN-A-1021 | HOME-S09 V1 | FIX | PHYS | V+Q, plus a Pillow column-luminance profile.<br>Empty room with an oak floor. Long light stripes cross the floor, and two soft patches fall on the left third of the wall. The right half of the wall is evenly lit and clean, as the shot list asks.<br>The prompt and shot list said "no window in view", but there is a bright window reveal/jamb strip at the far left edge: x 0–about 190 is bright (luminance 205–238), and the wall return runs to about x 380 (view x 0–105). | Crop to remove the left 420 px. To keep 16:9, also trim 236 px from the top. Result: x 420–5504, y 236–3072, so 5084 × 2836 px, about 14.4 MP, which stays within F-0009 (4–100 MP). No other change. | 9 |
| 17 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | PS-MAIN-A-1022 | HOME-S13 V1 | KEEP | — | V+Q.<br>Frosted globe bulb on a plain black cord, with its base inside a plain matte black holder. There are no markings or wattage, and the glow is plausible.<br>The upper half on both sides of the cord is clean dark background. | — | 11 |
| 18 | PS-MAIN-A-1023_bg-s08-vv1-i1.jpg | PS-MAIN-A-1023 | BG-S08 V1 | DISCARD | TEXT, ART | V+Q, plus crops `/tmp/curation/extra/1023_q3_region_x2.jpg` (orig 1400–2200 × 3350–3950, at 2×) and `1023_q3_mark_x4.jpg`.<br>Crumpled holographic foil. An orange facet at about (1635–1680, 3560–3660) carries a vertical run of embossed, letter-like glyphs. That is pseudo-text, which DL-PS-1§3.1 says is a discard.<br>The whole frame also looks over-sharpened and painterly, with halos on crease edges (§4.3).<br>The texture is chaotic across a 16.8 MP frame, so I cannot confirm that no other glyphs exist. Cloning one spot would not make the image safe. | — | — |
| 19 | PS-MAIN-A-1024_bg-s09-vv1-i1.jpg | PS-MAIN-A-1024 | BG-S09 V1 | FIX | ART | V+Q, plus a Pillow luminance check.<br>Pearlescent surface with one soft sheen band. Full-bleed and clean apart from 2 dark specks in q4:<br>- (3324, 2927): 133 vs median 220<br>- (3469, 2892): 157 vs 214 | Spot-heal 2 specks, radius about 30 px, at (3324, 2927) and (3469, 2892). | 15 |
| 20 | PS-MAIN-A-1025_bg-s11-vv1-i1.jpg | PS-MAIN-A-1025 | BG-S11 V1 | KEEP | — | V+Q.<br>Bubble with swirling thin-film colours. The dark copy-space corners are clean.<br>A rectangular reflection of a window or softbox crosses the middle of the film. That is physically correct, but "reflected windows" was on the avoid list. It contains no figure, text or IP, so it is not a §3 violation. Ranked last for this reason. | — | 19 |
| 21 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | PS-MAIN-A-1026 | BG-S13 V1 | KEEP | — | V+Q.<br>Sparse, large, defocused bokeh circles in the upper right on a dark plum background. The bottom-left copy space is clean, with no banding seen. | — | 13 |

## 3. Similarity (DL-PS-1§5, DR-0057, F-0008)

- **Variants per shot:** one per shot (V1 only), so each concept has at most 1 of the 3 allowed.
- **Same-theme pairs checked for near-duplicates:**
  - MOM-S01 vs MOM-S15: lying bouquet seen top-down vs pitcher at eye level. Different viewpoint and arrangement.
  - The four GRAD images are four different concepts.
  - The three BG textures are different materials.
  - No near-duplicates found.
- **Watch item GRAD-S08** (A-0011 r3 change log): it cannot converge with its siblings yet, because only V1 exists. Check again when V2/V3 are generated.
- **Portfolio check (§5.2):** not possible. The generated-set reference is empty, and the Principal's old Adobe Stock portfolio is not available (see Limitations).
- **Result:** similarity limits met within this set.

## 4. Summary counts

| decision | count | files |
|---|---|---|
| KEEP | 13 | A-1008, 1009, 1011, 1012, 1013, 1014, 1016, 1017, 1019, 1020, 1022, 1025, 1026 |
| FIX | 6 | A-1006, 1007, 1010, 1018, 1021, 1024 |
| DISCARD | 2 | A-1015 (PHYS), A-1023 (TEXT, ART) |
| total | 21 | 100 % decided |

- **Go forward (KEEP + FIX):** 19 of 21 (90 %).
- **Discards by theme:** SUR 1 of 3, BG 1 of 4. MOM, GRAD, FARM and HOME had none.
- **Top 5 by commercial usefulness:**
  1. A-1014 orange/kiwi
  2. A-1020 solar house model
  3. A-1011 graduation savings piggy bank
  4. A-1016 pear in scarf
  5. A-1006 Mother's Day bouquet

## 5. Prompt feedback for the full batch (A-0013 r2)

General (all themes):

- **G1 Dust specks.** 4 of 21 images have dust specks in clean paper, studio or pearl copy areas (A-1006, 1007, 1010, 1024).
  - Add "spotless, dust-free surface" to the copy-space sentence for plain-backdrop shots.
  - Specks are cheap to fix, but they will scale to about 50 specks across 245 images.
  - Budget a spot-heal pass in RS-PS-06 regardless.
- **G2 Over-sharpening.** Several images look over-sharpened or painterly at 100 % (A-1017, 1019, 1023).
  - Add "natural fine detail, no over-sharpening, no HDR look".
  - Drop "crisp detail" where it appears.
- **G3 Avoid lists half-work.** The avoid lists work for text, people and logos: 0 of 21 images have a person, a logo or readable text.
  - They work less well for compositional negatives: a window in A-1021, window reflections in A-1025, a floating object in A-1012.
  - State compositional constraints positively. For example: "the left edge of the frame is plain wall" rather than "no window in view"; "the cap rests on the grey floor sweep, with a soft contact shadow".

Per theme:

- **MOM (4 of 4 go forward):** prompts work. Keep the kraft-paper "no tag" and "plain pitcher" wording. For flat lays add "dust-free blush paper" (G1).
- **GRAD (4 of 4):**
  - The diploma "no writing, crest, year" wording worked. Keep it.
  - GRAD-S08: add "resting on the floor of the seamless sweep, side profile, contact shadow". The model floated the cap and ignored "side profile".
  - GRAD-S11 reads as a generic tassel. Consider "graduation cap tassel with its cord looped as on a cap button" to anchor the concept, without a charm or year.
- **SUR (2 of 3):**
  - Concept prompts are strong (A-1014 and A-1016 rank 1 and 4).
  - SUR-S05: the table surface ended in mid-air. Either specify "on a plain pastel-blue tabletop continuous with the seamless backdrop (no wooden table)" or "a wooden table edge running across the full width of the frame".
  - Use the same full-width wording for any shot with a tabletop.
- **FARM (3 of 3):**
  - FARM-S12: "isolated on pure white" gave an off-white background with a wall/floor step. Add "pure white seamless background (RGB 255), no horizon line". Still expect a levels fix in RS-PS-06.
  - FARM-S05: "leaf-level side macro" came out as an eye-level medium shot. Use "camera at tray-rim height, shallow depth of field, the front row of shoots fills the lower third".
- **HOME (3 of 3):**
  - HOME-S09: the window reveal still appeared at the left edge. Replace "out-of-frame window at the left" with "the light enters from beyond the left frame edge; the left edge of the frame shows plain wall only". Alternatively accept a crop, which costs about 15 % of the pixels.
  - HOME-S06 and S13: prompts work as written.
- **BG (3 of 4):**
  - BG-S08 (crumpled holographic foil) produced embossed pseudo-glyphs and halos. For the full batch either:
    - (a) switch the BG-S08 variants to the "smooth soft waves" form (V3) first, and plan extra generations for V1; or
    - (b) add "smooth unprinted foil, no embossing, no patterns, no symbols".
  - Expect a higher discard rate on dense, high-frequency textures. Curators must zoom on every facet.
  - BG-S11: "reflected windows" in the avoid list did not stop a window reflection. Use "reflections show only a soft round ring light".
  - BG-S09 and S13 work as written.

Go/no-go view (for the orchestrator's decision; the decision is not mine): 2 discards out of 21, both tied to specific prompt phrasing. This supports running the full batch after the edits above, especially for SUR-S05-type tabletops and BG-S08. Ten per cent is below the profile's 30 % rejection alert threshold, though that threshold applies to agency rejections, not curation.

## 6. Limitations

- **No portfolio check.** The near-duplicate check against the existing portfolio (DL-PS-1§5.2) was not possible: the Principal's old Adobe Stock portfolio is not available, and the generated reference is empty.
- **Inspection resolution.** The quadrant copies are close to, not exactly, 100 % (about 1600 px per half-width). Full 100 % crops were taken only where noted.
- **Speck coverage.** Positions were confirmed numerically only at the locations I saw by eye. Other sub-pixel-scale dust may exist, and RS-PS-06 should do its own 100 % dust pass.
- **A-1023 is a judgment call.** It rests on my reading of the glyph-like marks as pseudo-text. An auditor should view `/tmp/curation/extra/1023_q3_region_x2.jpg`. The `/tmp` crops are not durable artifacts: they can be regenerated from the coordinates given.
- **Checksums not re-checked.** I did not re-verify sha256 checksums (per the brief, already verified) or SynthID (F-0045). Nothing was edited, so provenance is unaffected.
- **Commercial ranking is derived, not verified.** It is my judgment against the shot-list use cases (ADV, BLOG, PRES, PACK, SOC). No sales data was used.

## 7. RS-CORE-02 OUTPUT block

```
=== OUTPUT PS-MAIN-T-0016 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-05@1.0.0
deliverable: projects/PS-MAIN/outputs/PS-MAIN-A-0014__curation-M-0001__r1.md (curation table, counts, prompt feedback)
criteria:
 1 ✓ RS-PS-05§4.1 — 21/21 decided (13 KEEP, 6 FIX, 2 DISCARD); both discards coded (PHYS; TEXT+ART); no KEEP has a DL-PS-1§3 issue (no text, pseudo-text, logo, watermark, signature, person or IP seen in any KEEP or FIX); similarity: 1 variant per shot, no near-duplicates (§3)
 2 ✓ every row lists what was inspected (V+Q plus named extra crops/measurements) and pixel coordinates of each defect
 3 ✓ §5 gives per-theme worked/failed and concrete prompt changes for A-0013 r2
decisions taken (with citations): A-1023 DISCARD under DL-PS-1§3.1 (pseudo-text) rather than a clone FIX, because §3.1 mandates discard and the whole frame cannot be cleared; A-1015 DISCARD under DL-PS-1§4.2 and the brief's FIX limit (needs an invented table edge); A-1021 FIX crop (brief: crop allowed); A-1018 FIX levels (brief: colour/levels allowed); A-1012 and A-1025 KEEP, because their departures from the prompt are not DL-PS-1§3 violations, ranked last (RS-PS-05§2.4)
facts used: F-0008 (≤3 similar, VERIFIED per profile), F-0009 (4–100 MP, for the crop size), F-0018 (no dates/brands), F-0045 (SynthID, not touched) — statuses taken from the brief/profile, not re-verified   new facts found: none
self-check: rule set ✓ · L6 ✓ (no IP, people or prohibited content in KEEP/FIX) · scope ✓ (no image moved, renamed or edited; only this file written; scratch crops in /tmp)
known limitations: §6
suggestions (out of scope): RS-PS-06 standard dust pass; consider a curation zoom rule for high-frequency textures (BG) in RS-PS-05; shot-list wording edits in §5
amendment proposals: none
=== END OUTPUT ===
```
