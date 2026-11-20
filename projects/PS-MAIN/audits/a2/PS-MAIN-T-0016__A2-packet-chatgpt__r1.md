# A2 audit request — PS-MAIN-T-0016 (curation of 21 AI stock images) — for ChatGPT

You are an independent second-provider auditor (OpenAI). Another AI curated 21 AI-generated stock images; a first auditor (Claude) agreed with every decision. Your job: look at the 21 attached images yourself and check the curation. Judge only against the rules below. Do not propose new images or a different strategy.

## Rules (summary of the project's rule set)
- Each image gets KEEP, FIX or DISCARD. Reason codes: ANAT (anatomy), PHYS (physics/impossible geometry), ART (artefacts, specks, over-sharpening, halos), TEXT (any text, letters, numbers or pseudo-text, even blurry), IP (logos, brands, trademarks, recognisable designs or artworks), DUP (near-duplicate), WEAK (low commercial value), SENS (sensitive).
- **Mandatory DISCARD** if anywhere in the frame there is: text or pseudo-text, logos or brand marks, a visible watermark or signature, any person or body part (hands, faces, silhouettes), IP, or sensitive content.
- **FIX** only for defects repairable without regenerating: crop, clone/heal a small artefact, straighten, colour/levels. Anything else is DISCARD.
- Check the planned copy space (empty area for a designer's text) is actually clean.
- Similarity: at most 3 similar images per concept.
- Keepers are ranked 1..n by usefulness to stock buyers.
- Agency size floor: 4 MP. All originals are ~17 MP JPEG.

## The curation to check
| File | Shot | Decision | Codes | Notes / fix | Rank |
|---|---|---|---|---|---|
| PS-MAIN-A-1006 | MOM-S01 Mother's Day bouquet | FIX | ART | heal 2 dust specks lower-left (~703,2214 and ~853,3070) | 5 |
| PS-MAIN-A-1007 | MOM-S05 floral frame | FIX | ART | heal dust specks in centre copy area | 7 |
| PS-MAIN-A-1008 | MOM-S08 | KEEP | — | linen texture with light slub dots in copy area | 14 |
| PS-MAIN-A-1009 | MOM-S15 pitcher with flowers | KEEP | — | | 10 |
| PS-MAIN-A-1010 | GRAD-S01 cap and diploma | FIX | ART | heal dust specks | 8 |
| PS-MAIN-A-1011 | GRAD-S04 cap on piggy bank | KEEP | — | | 3 |
| PS-MAIN-A-1012 | GRAD-S08 cap | KEEP | — | cap floats without contact shadow (judgment) | 18 |
| PS-MAIN-A-1013 | GRAD-S11 tassel/cord | KEEP | — | | 16 |
| PS-MAIN-A-1014 | SUR-S02 orange with kiwi inside | KEEP | — | | 1 |
| PS-MAIN-A-1015 | SUR-S05 | DISCARD | PHYS | wooden tabletop ends in mid-air at right (~x3100–3440, y2400–3072) | — |
| PS-MAIN-A-1016 | SUR-S09 pear in knitted scarf | KEEP | — | | 4 |
| PS-MAIN-A-1017 | FARM-S05 seedlings | KEEP | — | over-sharpened look at 100% | 17 |
| PS-MAIN-A-1018 | FARM-S12 roots on white | FIX | WEAK | lift off-white background (238–254) to pure white; faint wall/floor step ~y2280 | 12 |
| PS-MAIN-A-1019 | FARM-S14 leaf | KEEP | — | over-processed look | 6 |
| PS-MAIN-A-1020 | HOME-S06 house model with solar panels | KEEP | — | book spines in background fully defocused | 2 |
| PS-MAIN-A-1021 | HOME-S09 sunlit room | FIX | PHYS | crop window edge off the left (remove left 420 px; trim to 16:9) | 9 |
| PS-MAIN-A-1022 | HOME-S13 pendant bulb | KEEP | — | | 11 |
| PS-MAIN-A-1023 | BG-S08 crumpled foil | DISCARD | TEXT, ART | letter-like embossed marks on one facet (~1635–1680, 3560–3660); over-sharpened | — |
| PS-MAIN-A-1024 | BG-S09 | FIX | ART | heal 2 specks (~3322,2925 and ~3465,2888) | 15 |
| PS-MAIN-A-1025 | BG-S11 bubble film | KEEP | — | window-shaped reflection on the film (judgment) | 19 |
| PS-MAIN-A-1026 | BG-S13 | KEEP | — | | 13 |

## What to do
1. Open every attached image (zoom in on edges, plain areas and dense textures).
2. For each image say AGREE or DISAGREE with the decision, with the location of anything you see.
3. Look especially for anything the curation missed: faint text or symbols, people/hands, logos, impossible physics, dirty copy space.
4. Reply in exactly this format:

```
=== AUDIT PS-MAIN-T-0016 r1 A2 ===
auditor model: <your model name>   independent: yes
scope: <how many images you viewed>
per-image: <ID — AGREE/DISAGREE — reason/location>, one line each
findings: FND-n [Critical|Major|Minor|Note] <file> · <rule> · <evidence> · <fix>
verdict: PASS | PASS-WITH-MINORS | FAIL   (FAIL if any Critical or Major; Critical = a kept image breaks a mandatory-discard rule)
=== END AUDIT ===
```
