=== OUTPUT PS-MAIN-T-0011 r2 ===
from: EXEC (Claude Opus), the same Execution chat as r1 (L4§7.1)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0
refs: BRIEF T-0011 · A1 audit T-0011 r1 (FAIL, cycle 1) · A-0011 r1 · A-0009 r4 · DR-0049, DR-0052–DR-0057 · F-0008, F-0018, F-0043, F-0075

deliverable: PS-MAIN-A-0011 r2 at projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r2.md. It is one consolidated document, with a change log at the top.

counts (checked by script, /tmp/chk_a0011_r2.py, which is outside the repository):
- 120 unique IDs; every ratio is in the allowed set; every row has copy space.
- Variants are enumerated V1–V3 (1–3 per shot). Every canary is rated low.

| theme | shots | use cases | planned images | QC low/med/high | canaries (suggested variant V1) |
|---|---|---|---|---|---|
| MOM | 20 | 6 | 43 | 9/11/0 | S01, S05, S08, S15 |
| GRAD | 20 | 6 | 41 | 6/11/3 | S01, S04, S08, S11 |
| SUR | 20 | 6 | 40 | 3/17/0 | S02, S05, S09 |
| FARM | 20 | 6 | 40 | 4/11/5 | S05, S12, S14 |
| HOME | 20 | 6 | 40 | 3/12/5 | S06, S09, S13 |
| BG | 20 | 6 | 41 | 5/15/0 | S08, S09, S11, S13 |
| total | 120 | — | 245 (≤ 300) | 30/77/13 | 21 |

criteria:
1 ✓ 20 shots and 6 use cases per theme; no IP elements requested, and trade-dress and landmark flags are on the relevant rows; 1–3 variants per shot; the portfolio is empty.
2 ✓ 120 unique `<code>-S<nn>` IDs.
3 ✓ No people or body parts, and people intrusion is named where a scene invites it; text-prone props are blank or hidden; only the 8 ratios; copy space per shot and per variant where it moves.
4 ✓ Every variant differs from the others in its shot by viewpoint class, scale class, arrangement or count class, form or structure, or focal design. None differs only by rotation, mirroring, shift, intensity or colour (DR-0057 (1)).
5 ✓ Every shot has a QC level with a named reason, and repetition rows add a mitigation; each theme has 3–4 canaries, all low.
6 ✓ MOM and GRAD come first. Both are live by about early February 2027 (DR-0049, DR-0056).

findings answered (L4§7.1, P-EXEC§5.1):
- FND-1 FIXED: BG-S01, S02, S05, S09, S17 and S19 were rebuilt with structural or scale variants. Every other BG shot was re-checked, and S03, S04, S12, S13, S14, S15 and S20 were also rebuilt.
- FND-2 FIXED: all listed rows were rebuilt. BG-S20 is now vertical vs concentric bands.
- FND-3 FIXED: the GRAD timing follows DR-0056.
- FND-4 FIXED: every shot lists V1/V2/V3, one line per variant.
- FND-5 FIXED: copy space is given per variant. MOM-S18, BG-S12 and SUR-S08 were corrected, and FARM-S02 and FARM-S18 were recomposed so the copy area is clean.
- FND-6 FIXED: HOME-S13 is a pendant bulb with consistent geometry and stays a canary.
- FND-7 FIXED: SUR-S19 is replaced by an exploded line of lemon slices, rated medium, not a canary.
- FND-8 FIXED: the BG-S14 QC note was added, and V2 has no prism.
- FND-9 FIXED: all twelve rows were re-rated or reworked. HOME-S09 (plug) is replaced by a passive-solar room. The canaries were swapped: GRAD-S16 → S04, FARM-S01/S13 → S14, SUR-S03/S19 → S09.
- FND-10 FIXED: no count above three remains.
- FND-11 FIXED: each repetition-heavy row has a mitigation. FARM-S11 and HOME-S10 are replaced.
- FND-12 FIXED: the duplicating GRAD-S01 variant is dropped.
- FND-13 FIXED: §0 and §8 claims now match the rows. FARM-S19 has a landmark flag. The GRAD-S10 citation of row 9 is removed.
- FND-14 FIXED: four descriptions were tightened.
- FND-15 FIXED: the decision is no grain anywhere.
- FND-16 and FND-17: handled by DR-0057 (2) and (3). Each canary row suggests V1.

decisions taken (with citations):
- I reduced most shots to 2 variants. A shot got a third variant only where that variant has its own viewpoint, scale or structure (DL-PS-1§5.1, DR-0057 (1)). Total images went from 300 to 245.
- SUR, FARM and HOME have 3 canaries each, because only three shots in each are genuinely low risk after the FND-9 re-rating (brief: 3–5).
- "A few" means roughly two to four and "many" means a dense group, so QC needs no exact counts (FND-10).
- Plain backdrops replace café settings (SUR-S03, S16) to avoid signage. A roofs-only crop and a lawn-only framing keep cars and people out (HOME-S04, S18).

facts used:
- F-0008, F-0018, F-0043, F-0075 (VERIFIED).
- DR-0049, DR-0054, DR-0056, DR-0057.
- A-0009 r4 rows: UNVERIFIED, used for scope and guardrails only.
- 9 May 2027 derived from the calendar; the GRAD season start is an estimate.
- new facts found: none.

self-check: rule set ✓ · L6 ✓ · scope ✓. Only two files were written: the r2 artifact and this report. Nothing else in the repository was edited.

known limitations:
- No images were generated, so feasibility and the QC ratings are judgment.
- 13 shots remain rated high (GRAD-S02, S10, S20; FARM-S02, S03, S15, S18, S19; HOME-S01, S03, S04, S19, S20). Each has a mitigation, but curation should watch them closely.
- RS-PS-03 is not in my load-set, so the canary rows only suggest a variant; DR-0057 (3) leaves the final pick to the RS-PS-03 brief.

suggestions (out of scope): The RS-PS-03 brief could run one test prompt for each high-rated shot before the full batch. The rule-set feedback in the A1 r1 audit (define "trivial change"; require enumerated variants; add counting, repetition and people intrusion to RS-PS-02§2.4) matches what this revision had to do by hand.
amendment proposals: none (left to Root under RS-CORE-05)
=== END OUTPUT ===
