=== AUDIT PS-MAIN-T-0035 r1 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: (A) full-population review of all 50 rows in PS-MAIN-A-0034 r1 and PS-MAIN-A-0035 r1 against all 50 source rows in PS-MAIN-A-0033 r2; (B) full review of PS-MAIN-M-0011 r1 and PS-MAIN-M-0012 r1. Recomputed both manifest checksums and ran the runner’s strict dry-run against both manifests. No external factual claims required web verification; price, model, expiry and Drive-folder facts were assessed only for consistency with the packet’s supplied governing facts.

criteria:
 (A)-1 MET (RS-PS-03 clauses 2.1, 3.1 and 4.1; CSV header and all 50 rows: exactly one V1 row per source shot, image count 1, empty valid parameters, and each aspect ratio equals the corresponding A-0033 r2 orientation. The union contains 50 unique shot IDs with no missing, extra or duplicated ID.)
 (A)-2 MET (brief criterion 2; A-0034 contains exactly 12 rows, all with pilot flag `yes`, and exactly the required IDs: TAX-B4-S01/S03/S04, JUL4-B4-S01/S02/S03, EARTH-B4-S01/S02/S10 and CLEAN-B4-S03/S04/S05. A-0035 contains the other 38 source IDs, all with pilot flag `no`; intersection is empty.)
 (A)-3 MET (brief criterion 1 and RS-PS-03 clause 2.2; row-by-row comparison with A-0033 r2 found the named subject, setting, composition, copy-space position and ratio preserved in every prompt. Examples include TAX-B4-S01’s boxes in the right two thirds with left-third blank-wall copy space; JUL4-B4-S02’s boat in the lower left with upper-right sky copy space; and HOME-B4-S10’s shower head in the upper left with lower-right wall copy space.)
 (A)-4 MET (brief constraints and criterion 3; every prompt begins `Photorealistic stock photograph:`, contains photographic subject/setting/viewpoint-light-composition-mood/lens wording, explicitly identifies copy space, and closes with or includes the required prohibition on people, text, letters, numbers and logos. Measured prompt range is 69–107 words, within the required 40–110.)
 (A)-5 MET (brief criterion 3 and RS-PS-03 clause 2.3; every negative prompt contains the complete base list: text, letters, numbers, logos, watermark, signature, people, hands, faces and body parts. Every row also contains its theme additions: TAX digits/forms/receipts/calculators/coins/banknotes/dates/printed labels; JUL4 flags/stars/stripes pattern/star-spangled designs/number 4/dates/landmarks/skyline; EARTH logos/recycling symbols/globes/maps/continents/slogans; CLEAN product labels/printed bottles/pseudo-text/brand marks; HOME readable displays/digits/manufacturer logos/energy-label stickers/dial markings.)
 (A)-6 MET (brief criterion 3; all source QC risks are represented by row-specific avoidance language. Evidence includes TAX-B4-S02’s misaligned grid, uneven cubbies, merged envelopes and address/stamp/printed-mark bans; JUL4-B4-S01’s fire/glow, streak-shape and fused-sparkler bans; CLEAN-B4-S01’s reflection, repeated-bead and blade/sill-contact bans; and HOME-B4-S03’s socket, cable-contact and rating-plate/switch-marking bans.)
 (A)-7 MET (brief constraints; no prompt contains a brand, artist, creator, character, celebrity or copyrighted-work name. Potentially mark-attracting objects are expressly blank, plain or unmarked, and the negative prompts address the relevant drift. JUL4 rows prohibit flags, stars, stripe patterns and the number 4; TAX rows prohibit numeric and paperwork cues; HOME appliances and controls prohibit displays, digits, labels, logos and dial markings. This satisfies L6 clauses 2.2–2.4 and DL-PS-1 clause 2.1.)
 (A)-8 MET (brief criterion 4; EARTH-B4-S05 applies r1 FND-5 explicitly: `The weathered window frame and brick base are the dominant subject and fill most of the frame`, lettuces are secondary, and the prompt says the view is not a seedling close-up. Its negative prompt additionally prohibits `seedling close-up crop` and a `cold frame reduced to a generic seedling tray`.)
 (A)-9 MET (runner validation; strict dry-run reports `prompt batch valid (RS-PS-03§3.1) — 12 rows` for A-0034 and `— 38 rows` for A-0035. All prompt-batch, source-path, model, image-size, price and cost checks pass. The only three failures per manifest are the deliberately absent DRAFT approvals: approval grammar, gate/approver match and approval timestamp.)
 (B)-1 MET (M-0011 `source artifacts` names A-0034 r1 and action 1 specifies 12 calls/images; M-0012 names A-0035 r1 and specifies 38. These agree with the CSV populations and their disjoint 12 + 38 = 50-shot union.)
 (B)-2 MET (M-0011 `expected after / verification` gives 12 × USD 0.151 ≈ USD 1.81 and a USD 3.00 cap; strict dry-run computes USD 1.812 and USD 1.993 with its 10% margin, below cap. M-0012 gives 38 × USD 0.151 ≈ USD 5.74 and a USD 9.00 cap; dry-run computes USD 5.738 and USD 6.312 with margin, below cap.)
 (B)-3 MET (M-0011 `canary` correctly identifies the whole 12-image run, lists three prompts from each new TAX/JUL4/EARTH/CLEAN theme, and requires Orchestrator review before M-0012. M-0012 correctly states that it has no separate canary and depends on M-0011.)
 (B)-4 MET (M-0012 `expected before` imposes the requested blocking condition: the Operator must cite a DR accepting the M-0011 RUNLOG and recording review of the 12 specifically enumerated pilot images by a named reviewer, Principal and/or ORCH-PS-MAIN; `if no such DR exists, STOP`.)
 (B)-5 MET (both manifests’ rollback plans say to delete only the Drive run folder while retaining the asset counter, provenance CSV and RUNLOG under DR-0163; the action descriptions consistently characterize those retained records as not reverted by design.)
 (B)-6 MET (both manifests set the required run-by condition to on or before 2026-12-14 or after an F-0044 refresh. Both consistently specify cost cap, minimum 4.0 MP, model `gemini-3.1-flash-image` and image size 4K as extra stop conditions.)
 (B)-7 MET (checksum recomputation returned exactly `sha256:180f0cd6586026667e195b16830689b8363ea73f4c35f66e1068cc01ad272551` for M-0011 and `sha256:6a3b4c8d6424414009235e944e4b1379843ce421fae24f79ffefe896253d9de7` for M-0012, matching their filed checksum lines.)
 (B)-8 MET (strict dry-run passes manifest structure, project and filing location, checksum, R1 risk, cost cap, allowed model, allowed image size, known F-0044 price, source existence/location, prompt-batch validity and estimate-plus-margin checks for both manifests. The three approval failures on each are expected because both are still DRAFT with `approvals: none`; they are pre-execution gates rather than defects in the submitted draft manifests.)

findings:
 none

questions:
 none

verdict:
 (A) PS-MAIN-A-0034 r1 / PS-MAIN-A-0035 r1: PASS
 (B) PS-MAIN-M-0011 r1 / PS-MAIN-M-0012 r1: PASS
 overall: PASS

rule-set feedback (optional): none
=== END AUDIT ===
