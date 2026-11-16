# PS-MAIN-T-0014 — Notes and Output Report — r2

| field | value |
|---|---|
| task | PS-MAIN-T-0014 (RS-PS-03@1.0.0, risk R1), revision r2 (L4§7.1 cycle 1; P-EXEC§5.1). Brief: projects/PS-MAIN/briefs/PS-MAIN-T-0014__gemini-prompt-batches-for-the-pilot-shot-lists__r1.md |
| artifacts | PS-MAIN-A-0012 r2 (canary prompt batch), PS-MAIN-A-0013 r2 (full prompt batch). Status: SUBMITTED, not accepted. Acceptance belongs to ORCH-PS-MAIN (L4§8.1). r1 files are left unchanged. |
| produced by | EXEC (Claude Opus). This is a new Execution chat that continues T-0014 from the filed files, because the r1 chat could not be resumed (DR-0025 precedent). |
| date | 2026-11-16 |
| input | r1 deliverables (A-0012 r1, A-0013 r1, notes r1); A1 audit r1 (PASS-WITH-MINORS); A2 audit r1 (FAIL, FND-1 Major); DR-0072; PS-MAIN-A-0011 r3 (accepted shot lists, DR-0069) |

## Change log r1 → r2

All r2 rows were built from the r1 rows by a script that applies only the listed replacements. Each replacement checks that its target text exists. The script then re-checks every row against A-0011 r3 (§2).

| finding / decision | answer | what changed |
|---|---|---|
| A2 FND-1 (Major): BG prompts lack lens and explicit light | **FIXED** (DR-0072 (1)) | All 245 prompts were checked. Every one now names a lens or camera treatment ("NNmm lens look", "NNmm macro lens look" or "orthographic camera") and explicit lighting. The 32 rows of 16 BG shots without a lens, or with only weak light wording, were rewritten: S01–S07, S10, S12–S17, S19, S20, both variants each. BG-S13 already had a lens; only its light wording changed. Examples: S01/S04/S20 → "Even, shadowless diffused front light … Studio render, orthographic camera, smooth tonal transitions." S10 → "Even, soft diffused overhead light … Top-down 100mm macro lens look." S12 → "Soft studio softbox key light from the upper left … High-detail studio render, 85mm lens look." S13 → "Soft glow from the defocused point lights as the only light source". The shot concepts are unchanged. The BG rows that already had both (S08, S09, S11, S18) changed only in their copy-space wording. The 205 non-BG rows already had both elements; the scripted check confirms this. |
| DR-0072 (2): copy-space sentence without "for text" | **DONE** | "Leave X of the frame empty and plain as copy space for text." → "Leave X of the frame clean and empty as copy space." The four special sentences: the full-bleed one → "…so any area can stay clean."; BG-S05 V1/V2 → "…stays clean and empty."; BG-S20 V1 → "any single wide band can stay clean…". Every prompt still has copy-space wording. The word "text" now appears exactly once per prompt, in the single sentence "No people, no text, letters, numbers or logos anywhere in the image." (scripted check). |
| A1 FND-1 (Minor): avoid terms for named QC risks | **FIXED** | One avoid term was added per named physics, repetition, geometry or reflection risk. None of the added terms names a required object. The rows the finding lists: SUR-S13 "liquid flowing upward"; SUR-S14 "missing contact shadows"; SUR-S19 "mismatched sizes, crooked line"; BG-S17 "jagged edges, illogical overlaps"; GRAD-S17 "particle clutter, physically impossible curls". The "partial on many" rows: MOM-S06, S13, S16, S20; GRAD-S06, S13, S14, S19, S20; SUR-S03, S04, S06, S08, S10, S17, S18, S20; FARM-S02, S04, S08, S15, S16, S17, S18, S20; HOME-S04, S05, S07, S10, S11, S12, S17, S18, S19, S20; BG-S14, S18. The exact terms are in D8. |
| A1 FND-2 (Minor): MOM-S19 "window frame" | **FIXED** | Removed from both MOM-S19 negatives. |
| A1 FND-3 (Minor): HOME-S15 dropped "Mediterranean" | **FIXED** | Both variants now read "solar panels mounted on a terracotta-tile roof in Mediterranean light." |
| A1 FND-4 (Minor): Output Report stamp | **FIXED** | The §4 stamp is now the stamp line of the load-set this chat actually loaded, copied exactly, plus the ratified pending amendments that load-set carries. That load-set does list L5 and RS-PS-04. r1's load-set file is not available to this chat, so I cannot say which list r1 loaded. |
| A1 FND-5 (Note): text priming | addressed by DR-0072 (2) | See above. Props that tend to attract text are unchanged; they are shots, which are out of scope. |
| A1 FND-6 (Note): people-prone rows | **DONE** | FARM-S02 already had "workers"; FARM-S10 gets "gardeners, workers". HOME-S03 (V1, V2) and HOME-S18 V2 get "silhouettes in the windows". GRAD-S02: "arms, heads" → "arms or hands at the frame edge, heads". GRAD-S05 gets "dress form, torso" ("body inside the gown, mannequin" were already present). SUR-S09 gets "cartoon face, eyes, little arms". GRAD-S04: the base term "faces" → "human faces", so that the piggy bank's own face is not suppressed. |
| A1 FND-7 (Note): avoid terms naming absent or required objects, or jargon | **DONE** | MOM-S04: "distorted cutlery" removed. FARM-S12: "pot label" removed. HOME-S13: "filament text" → "markings". MOM-S03: "window frame" removed. BG-S14: "centred triangle, centred prism, beam on black" removed from the negative; V1 prompt now says "the prism not centred … light background throughout", and V2 (no prism in frame) says "light background throughout". "dark background" stays. HOME-S09: "light patches on the copy wall" → V1 "light patches on the right half of the wall", V2 "light patches on the upper right wall". HOME-S17: "plug-in" removed from the prompt ("a compact solar panel with no printing mounted on an apartment balcony railing"). |
| A1 FND-8 (Note): small additions and drops; SUR-S10 V2 count | **DONE** | SUR-S10 V2 → "Three or four small balloons, seen as discs, ring it loosely…". GRAD-S02 V2 now uses the plural throughout: "graduation mortarboards tossed into a clear blue sky, their tassels flying and attached"; the negative reads "detached tassels". Additions and drops are listed in D7. |
| A1 FND-9 (Note): hashes and dry run not reproduced | for ORCH | The r2 hashes and the dry-run evidence are in §1–§2. The orchestrator may re-run them. |
| A1 FND-10 (Note): copy areas filled by the scene | not changed | This finding is not in the r2 fix list (DR-0072). Changing it would change shots, which is out of scope. |
| self-check extra | FIXED | HOME-S16 V1/V2 negatives listed "logos" twice (base term plus a row term). The duplicate row term was removed. |

Unchanged from r1: the 245 (shot ID, variant) keys and their order, aspect ratios, pilot flags, image count 1, empty parameters, the prompt structure (D1) and the base negative list (D2). The only change to the base list is GRAD-S04's "human faces".

## 1. Files and counts

| file | rows | sha256 |
|---|---|---|
| projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r2.csv | 21 (MOM 4, GRAD 4, SUR 3, FARM 3, HOME 3, BG 4), all V1, all pilot flag `yes` | 51ddab9ed4bf2930225b80c4746301ad53d7b2c0038ccc0bc685027c5d2ebcf0 |
| projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch-full__r2.csv | 245 (MOM 43, GRAD 41, SUR 40, FARM 40, HOME 40, BG 41). Pilot flag `yes` on the 21 canary V1 rows, `no` on the other 224 | d33e894a653340739f10a6de47a2f816c626d9db090870c886b31549b6369bdb |

- Both files use the runner header, UTF-8 (all characters are ASCII) and LF line endings.
- Each of the 21 canary rows is byte-identical to its pilot row in the full batch, in the same order (scripted check).
- Prompt length is 56–109 words (mean 72.7), counted on whitespace.
- All 245 prompts changed from r1, because the copy-space sentence changed in every row. 112 negative prompts changed.

## 2. Validation (what was actually run)

1. **Runner dry run (committed runner).**
   - Runner: `tools/ps_generate.py` as committed at HEAD b2c6cfd (last commit touching the file: bb2fdbf). The working tree was clean, and the runner was not edited. It was imported read-only with `sys.dont_write_bytecode` and called as `main([manifest, "--dry-run"], repo_root=/tmp/t14/root)`.
   - Scratch repo root /tmp/t14/root held byte-identical copies of the two r2 CSVs (same sha256), plus copies of registers/ and tools/state/.
   - Scratch manifests: /tmp/t14/root/scratch/, copies of tools/samples/PS-MAIN-M-0000. Only three things were changed: the batch path (revision r2), the cost cap (USD 5 canary, USD 45 full), and the checksum, recomputed with the runner's `manifest_checksum`. No manifest was written in the repository.
   - **Canary:** every check PASS, including "prompt batch valid (RS-PS-03§3.1) — 21 rows" and "checksum matches"; "result: all checks PASS"; exit 0. Estimate USD 3.171.
   - **Full:** every check PASS, including "prompt batch valid (RS-PS-03§3.1) — 245 rows"; exit 0. Estimate USD 36.995.
   - Only warning: "approval timestamp missing". This is expected for the sample manifest and does not concern the batch.
   - The dry run was non-strict, so strict-only checks were not exercised. No network call was made, and nothing was written to the repository (`git status` stayed clean apart from the three new output files).
   - My first attempt made an error in the scratch manifest: the checksum line lost its `checksum:` key. The runner refused it, with exit 2 and only the manifest checks failing. I fixed the scratch manifest and re-ran; the results above are from the re-run.
2. **Independent check against A-0011 r3** (my own script in /tmp). It read the shot-list tables: 120 shots, 245 enumerated variants, 21 canaries. Result: 0 errors on every check below.
   - The (shot, variant) set equals the shot list, and IDs and order equal r1, with themes in the order MOM, GRAD, SUR, FARM, HOME, BG.
   - Ratio equals each shot's orientation. Aspect ratio, parameters, image count and pilot flag are unchanged from r1.
   - Pilot flag is `yes` if and only if the row is a canary shot's V1.
   - Every prompt has 40–110 words; a lens or camera treatment; a light term; "copy space"; exactly one no-text sentence; no "for text"; no reference to another variant.
   - Every negative contains text, letters, numbers, logos, brand marks, watermark, signature, people, hands, faces (GRAD-S04: "human faces") and body parts, with no duplicate terms.
   - MOM-S03 and MOM-S19 have no "window frame".
3. **Forbidden-name screen (DL-PS-1§2.1).** A scan for capitalised words in mid-sentence found only "LED", "L-shaped" and "Mediterranean" (a generic regional light descriptor, restored per FND-3). The new r2 terms were reviewed by hand. No artist, brand, product, character, celebrity or work name appears. This is a manual screen; no trademark database was consulted.

Cost at 4K standard is unchanged (derived from F-0044, which expires 2026-12-14): canary 21 × USD 0.151 = USD 3.17; full 245 × USD 0.151 = USD 37.00.

## 3. Decisions taken (with citations)

- **D1 — Prompt structure (RS-PS-03§2.1–2.2; DR-0072 (1), (2)).** Every prompt follows this order:
  1. the lead;
  2. subject and setting;
  3. the variant's viewpoint, scale and placement;
  4. explicit light and mood;
  5. the lens or camera/render treatment;
  6. the copy-space sentence: "Leave … clean and empty as copy space.", or one of the four special forms;
  7. the single sentence "No people, no text, letters, numbers or logos anywhere in the image."

  For BG rows that are rendered rather than photographed, the treatment is "studio render, orthographic camera" or "high-detail studio render, 85mm lens look", as DR-0072 (1) allows. Where a light source is part of the subject (BG-S02, S06, S13, S15), the prompt states that it is the only light source.
- **D2 — Negative prompts (RS-PS-03§2.3; DR-0054).** The base list is unchanged: text, letters, numbers, logos, brand marks, watermark, signature, people, hands, faces, body parts. GRAD-S04 uses "human faces" (A1 FND-6). Row terms follow each shot's QC-risk column (D8). Under FND-7, no avoid term names an object the shot requires or one that is absent from the scene. The one exception is HOME-S09's "window", which the A1 r3 audit asked for. "Watermark" asks for no visible watermark; it does not touch SynthID (F-0045, AM-0004).
- **D3 — Parameters empty** (unchanged from r1). Seed support is not a VERIFIED fact (F-0043 says nothing on seeds). K§2.2.
- **D4 — Aspect ratio, count, pilot flag** (unchanged; RS-PS-03§2.4, §4.1; DR-0057 (3)).
- **D5 — FARM-S06 "stone-wool growing cubes"** (unchanged; DL-PS-1§2.1, L6§2.2).
- **D6 — A1 r3 items** (unchanged in substance; the brief's AC4). The HOME-S09 negative now describes the copy area in plain words (FND-7). SUR-S10 V2 now bounds the balloon count (FND-8).
- **D7 — Wording added or dropped relative to the shot list (FND-8).** I list the items I identified. This is not a word-by-word diff of every row.
  - Added in r2:
    - BG render, camera and light wording (A2 FND-1);
    - SUR-S10 V2 "three or four" balloons. The shot list says "a few", which §0 defines as roughly two to four, so this stays inside the shot;
    - BG-S14 "the prism not centred" and "light background throughout". These restate the shot's QC note in the prompt;
    - HOME-S15 "Mediterranean light" restored.
  - Dropped in r2:
    - HOME-S17 "plug-in" (the shot describes a "compact plug-in solar panel"; FND-7). The QC note already requires every plug and cable to stay out of frame, and the panel is still described.
  - Carried over from r1 (noted, not changed):
    - MOM-S10 "soft pink" petals;
    - HOME-S16 "three-bladed";
    - BG-S14 V1 spectrum across "the upper half";
    - GRAD-S17 "dark charcoal";
    - BG-S04 V2 accents in the "lower right corner" (the shot list says "right corner");
    - SUR-S20 avoid terms "white paper, printed paper";
    - "cafe" written without an accent.
- **D8 — Row-specific avoid terms added in r2 (FND-1, FND-6).** All are appended after the existing terms; V1 and V2 unless a variant is named.

  | theme | terms added |
  |---|---|
  | MOM | S06 warped reflections · S13 impossible knot · S16 identical copies, tiling pattern · S20 impossible knot |
  | GRAD | S05 dress form, torso · S06 particle clutter · S13 identical copies, tiling pattern · S14 reflected figures · S17 particle clutter, physically impossible curls · S19 tiling pattern · S20 warped perspective, tiling pattern |
  | SUR | S03 warped refraction · S04 warped refraction · S06 mismatched tips · S08 merged spheres · S09 cartoon face, eyes, little arms · S10 detached strings · S13 liquid flowing upward · S14 missing contact shadows · S17 warped geometry, particle clutter · S18 identical copies, detached string · S19 mismatched sizes, crooked line · S20 impossible folds |
  | FARM | S02 tiling pattern · S04 merged species · S08 warped shelves, tiling pattern · S10 gardeners, workers · S15 tiling pattern · S16 identical copies, warped geometry · S17 unnatural water shapes · S18 tiling pattern · S20 identical copies |
  | HOME | S03 silhouettes in the windows · S04 misaligned panels, tiling pattern · S05 warped cell grid · S07 tiling pattern · S10 tiling pattern · S11 doubled reflections · S12 branded design · S17 implausible mounting, tiling pattern · S18 misaligned panels (V2 also silhouettes in the windows) · S19 tiling pattern · S20 branded design |
  | BG | S14 muddled spectrum order · S17 jagged edges, illogical overlaps · S18 warped refraction |

## 4. Output Report

```
=== OUTPUT PS-MAIN-T-0014 r2 ===
from: EXEC (Claude Opus), T-0014 execution chat (continuation from files, DR-0025 precedent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L5@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 RS-PS-04@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
refs: brief PS-MAIN-T-0014; A1 r1, A2 r1 (T-0014); DR-0072; PS-MAIN-A-0011 r3; DR-0052, DR-0054, DR-0057, DR-0069; F-0043, F-0044, F-0045
deliverable: PS-MAIN-A-0012 r2 (projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r2.csv, 21 rows,
               sha256 51ddab9ed4bf2930225b80c4746301ad53d7b2c0038ccc0bc685027c5d2ebcf0);
             PS-MAIN-A-0013 r2 (projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch-full__r2.csv, 245 rows,
               sha256 d33e894a653340739f10a6de47a2f816c626d9db090870c886b31549b6369bdb);
             this notes file (change log r1 → r2 at the top).
criteria:
 1 ✓ RS-PS-03§4.1. One row per variant: the scripted check found the set identical to A-0011 r3's 245 variants and the IDs
     and order identical to r1. Zero forbidden names (§2.3). Parameters all empty, accepted by the runner. Ratios match the
     orientation, 0 mismatches. RS-PS-03§2.2: every prompt names a lens or camera/render treatment and explicit light
     (A2 FND-1, DR-0072 (1); scripted check, 0 misses).
 2 ✓ Canary 21 rows, full 245 rows. Committed runner dry run (HEAD b2c6cfd, scratch root and manifests under /tmp only):
     "prompt batch valid (RS-PS-03§3.1) — 21 rows" / "— 245 rows", all checks PASS, exit 0 for both (§2.1).
 3 ✓ Every prompt has copy-space wording (no "for text", DR-0072 (2)) and the single no-text sentence. Every negative
     has text, logos, watermark, people, hands (plus letters, numbers, brand marks, signature, faces/"human faces" on
     GRAD-S04, body parts). Scripted check, 0 misses.
 4 ✓ A1 r3 items still present: SUR-S10 V2 (hover cue, now three or four balloons), HOME-S09 V1/V2 (plain-word copy-area
     avoid term, "window"), SUR-S15 V2, MOM-S03, HOME-S12, GRAD-S17 V2 vs GRAD-S06 (D6).
 Revision: A2 FND-1 FIXED; A1 FND-1, FND-2, FND-3, FND-4 FIXED; FND-6, FND-7, FND-8 done; FND-5 addressed via DR-0072 (2);
     FND-9 for ORCH; FND-10 not in scope (change log).
decisions taken (with citations): D1–D8 in §3 (RS-PS-03§2.1–2.4, §4.1; DR-0072 (1), (2); DL-PS-1§2.1, §4.2–4.3;
     L6§2.2; DR-0054; DR-0057 (3); K§2.2; AM-0004).
facts used: F-0043 VERIFIED (model, ratios); F-0044 VERIFIED, expires 2026-12-14 (cost estimate only; derived);
            F-0045 VERIFIED (SynthID kept).   new facts found: none.
self-check: rule set ✓ · L6 ✓ (no IP or artist names, no people, no excluded motifs, nothing prohibited) · scope ✓ (only
            the three named r2 files written; r1 files, shots, governance, registers, runner and manifests untouched;
            no manifest written in the repo; generator not run; no commit)
known limitations:
 - No prompt has been generated. Whether Gemini honours placement, render treatments, the no-text sentence and the
   avoid terms can only be judged at the canary and at curation (RS-PS-05).
 - The lens/light check is a vocabulary check plus my reading of every BG row. It shows the elements are named, not that
   they are effective.
 - The forbidden-name screen is manual. Word counts are whitespace token counts. No seeds are set (D3).
 - D7 lists the additions and drops I identified; it is not an exhaustive word-level diff against the shot list.
 - This chat did not see the r1 load-set file, so it cannot confirm which stamp r1 actually loaded (FND-4 context).
suggestions (out of scope):
 - Unchanged from r1: the 21 canary prompts also appear in the full batch, so running both batches generates them twice
   (266 images, about USD 40.17). The full-batch manifest may say whether this is intended.
 - RS-PS-03§2.2 could state the DR-0072 (1) render-treatment rule for non-photographic backgrounds (A2 rule-set feedback).
amendment proposals: none
=== END OUTPUT ===
```

## 5. Open points for ORCH-PS-MAIN

1. Seeds (r1 D3) and the canary prompts running twice: unchanged from r1, see the suggestions above.
2. F-0044 (price) expires on 2026-12-14. Re-verify it before any run after that date (L6§5.3).
3. A-0011 r3 file header still reads "SUBMITTED". This is a filing tidy-up for the orchestrator (r1 open point 5); executors do not edit it (L3§8.2).
