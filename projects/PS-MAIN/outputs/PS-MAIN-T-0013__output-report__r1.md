=== OUTPUT PS-MAIN-T-0013 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
deliverable: projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md (r2 copied; 17 shot rows edited; header and r2 → r3 change log added; one scope sentence in §8 updated)

criteria:
1 ✓ RS-PS-02§4.1: 6 themes × 20 shots, 6 use cases each (≥ 4 use cases, ≥ 20 shots); no IP elements added (the edits add only plain, unmarked, no-text constraints); variants ≤ 3 per shot (recounted, max 3, on MOM-S01/S04/S06, GRAD-S08, BG-S08); portfolio empty, so no duplicates.
2 ✓ SUR-S10: V1 is an eye-level side view with two balloons; V2 is top-down with a few balloons seen from above ringed around the strawberry, strings converging on the stem. Viewpoint class and count class change (§0 primary classes). It is not a reposition or shift (DR-0057 (1)).
3 ✓ Every listed finding is resolved in its named row (see changed rows below). 17 rows differ from r2 (checked with a diff on shot-ID rows); no other shot row changed. HOME-S18 untouched.
4 ✓ Canaries per theme: MOM 4, GRAD 4, SUR 3, FARM 3, HOME 3, BG 4. Every canary row is rated low (script check on the r3 file).

changed rows (17), r2 → r3:
- SUR-S10 (A2 FND-1 Major): V2 replaced with a top-down, few-balloon arrangement.
- HOME-S12 V1, HOME-S04 V2 (FND-2): geometry made consistent with copy space.
- MOM-S04 V2, GRAD-S03 V2, GRAD-S17 V2, SUR-S15 V2, FARM-S08 V2, FARM-S14 V2, HOME-S15 V2 (FND-3): subject placement and copy area stated; "bokeh behind" is V1-only in GRAD-S17.
- MOM-S04, GRAD-S14, SUR-S07, FARM-S09, HOME-S17 (FND-4): missing QC risks named.
- HOME-S09, BG-S15 (FND-5): HOME-S09 kept low by removing its named risk (window out of frame, plain light patches), still a canary; BG-S15 re-rated low → medium (banding).
- MOM-S03 V2 (A1 FND-6): "close crop" → "tighter medium view".

counts per theme (shots / images; QC low-medium-high; canaries):
- MOM 20 / 43; 9-10-1; 4 (S01, S05, S08, S15)
- GRAD 20 / 41; 6-11-3; 4 (S01, S04, S08, S11)
- SUR 20 / 40; 3-17-0; 3 (S02, S05, S09)
- FARM 20 / 40; 4-11-5; 3 (S05, S12, S14)
- HOME 20 / 40; 3-11-6; 3 (S06, S09, S13)
- BG 20 / 41; 4-16-0; 4 (S08, S09, S11, S13)
- Total 120 shots / 245 images; image counts identical to r2 (within ±2 per theme, total ≤ 245). Counts were made with a read-only check script run with python3 under /tmp-free stdin (no file written); they match the r2 counts.

decisions taken (with citations):
- HOME-S09: honest-rating route chosen. The row stays low because the window is out of frame and the picture is a plain floor and wall with soft-edged patches (§0 scale: low = no complex geometry, refraction or repetition). The brief allowed either this or a canary swap. No other HOME shot is genuinely low, so a swap was not available without re-rating another row (RS-PS-02§2.4; A2 FND-5).
- MOM-S04 and HOME-S17 raised to high because people intrusion is under "high" in the §0 scale and several risks now sit together (RS-PS-02§2.4). Neither is a canary. The other FND-4 rows stay medium (one named category: text/marking).
- BG-S15 rated medium to match the other banding rows (DL-PS-1§4.3).
- SUR-S10: replaced V2 rather than cutting to one variant, to keep the 245-image total unchanged (DR-0057 (1); A2 FND-1 fix direction).
- The §8 self-check table was not edited; its statements remain true for r3. Only its scope sentence was updated to name r3 files.

facts used: F-0008, F-0018, F-0043, F-0075 (as cited in the base; not re-verified in this task, no new claims made)   new facts found: none
self-check: rule set ✓ · L6 ✓ (no people, text, brands, artist styles or famous compositions introduced) · scope ✓ (one new file r3 plus this report; no other file written; no commits)

known limitations:
- The change log row for A1 FND-7/FND-8 and A2 FND-7 records them as not actioned (Notes, out of the brief's list).
- The script check was a read-only run from stdin using python3 -I; it wrote no file. The brief allowed a script "under /tmp"; none was needed on disk.
- Whether HOME-S09 is now "genuinely low" is a judgement for A1/A2; if they disagree the fallback is a rating change to medium plus a different HOME canary, which needs another HOME row re-rated.
- Header fields and the §8 scope sentence are not shot rows; they were changed to describe r3.

suggestions (out of scope):
- Rule-set feedback already raised by both audits (define trivial variants beyond rotation/mirror/shift; per-variant copy space; extend RS-PS-02§2.4 with a risk scale) stands.
- HOME has only three low rows; if the RS-PS-03 brief wants more than one HOME canary variant choice, a HOME shot may need simplifying.

amendment proposals: none
=== END OUTPUT ===
