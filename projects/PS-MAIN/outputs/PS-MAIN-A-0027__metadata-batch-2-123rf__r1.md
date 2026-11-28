# PS-MAIN-A-0027 — 123RF upload CSV, batch 2 (48 images) — r1

| field | value |
|---|---|
| artifact | PS-MAIN-A-0027 r1. Status: SUBMITTED, not accepted (acceptance belongs to ORCH-PS-MAIN, L4§8.1). |
| task | PS-MAIN-T-0030, rule set RS-PS-07@1.0.0, risk R2; decision DR-0172 |
| date | 2026-11-28; produced by EXEC (Claude Sonnet 5.5) |
| stamp | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0 |
| file | `PS-MAIN-A-0027__metadata-batch-2-123rf__r1.csv` (48 rows). Format source: the Principal's sample (DR-0172); the 123RF CSV layout is not in FACTS. |
| inputs | A-0026 r2 (md + Adobe CSV, accepted DR-0171); sample CSV; batch-1 description style (A-0016 r4). Descriptions are written from my own viewing of the images for T-0029 (1600 px previews) and the A-0026 r2 review notes; no image was re-opened. |

## 1. Format

- Header and quoting as the sample: `"oldfilename","123rf_filename","description","keywords","country"`, every field double-quoted, keywords comma-separated with no space after the comma, CRLF line endings as in the sample, UTF-8 without BOM.
- oldfilename = the A-0026 r2 Filename without '.jpg'; 123rf_filename and country are empty strings (DR-0172). Rows are the 48 OK images in A-0026 r2 order; A-1049 and A-1052 are excluded.
- description = one or two sentences of visible detail (composition, colours, setting, where the empty space is) that do not repeat the title, then 'AI-generated image.' (F-0122/F-0131/F-0123, AM-0018). Keywords are the A-0026 r2 keywords (15 to 28 per image; minimum 7, no maximum published), with the audit minors applied: A-1057 'lemon' added first (FND-R2-1); weak lead terms removed from A-1069 ('hydration'), A-1061 ('heat'), A-1053 ('sky', 'light', 'airy') and A-1043 ('accessories') (FND-R2-2).
- Note: oldfilename is 36 to 37 characters. 123RF's limit on this field is not in FACTS; if the import rejects names, enter the rows by hand from this CSV.

## 2. Portal steps (no CSV column)

1. Set the category 'AI Generated Images' for every image (F-0018 #2).
2. Set License Type 'Commercial' (F-0132).
3. Leave out A-1049 and A-1052 (REVIEW in A-0026 r2).
4. No people or property release applies; no person or property is shown.
5. Record the import outcome (accepted, rejected, or fields ignored).

## 3. 123RF content rules (F-0018 #7, F-0019)

No company, product or brand names, no dates or years, no trademarks, no real places or people, no camera brands in any description or keyword. Generic words are used throughout ('ice pop', 'brown paper', 'oil lantern', 'conical flask'). 'country' is left empty because no location is shown or claimed (DL-PS-2§2.5).

## 4. Spot check of 10 images (keyword relevance)

A-1028, A-1035, A-1043, A-1053, A-1057, A-1061, A-1064, A-1069, A-1072, A-1075: each keyword list and description read against my notes of the image; the keywords name visible content first and the descriptions state only visible detail. Pass.

## 5. Script check (python3 -I)

| Check | Result | Verdict |
|---|---|---|
| encoding | UTF-8, no BOM | PASS |
| line endings (sample uses CRLF) | CRLF | PASS |
| header identical to sample | "oldfilename","123rf_filename","description","keywords","country" | PASS |
| row count (48) | 48 | PASS |
| every field double-quoted, 5 fields | True | PASS |
| oldfilename == A-0026 r2 Filename minus .jpg, same order | 48/48 | PASS |
| 123rf_filename and country empty | True | PASS |
| 1049 and 1052 absent | True | PASS |
| descriptions end 'AI-generated image.' | True | PASS |
| description != title (and no title substring copy) | True | PASS |
| description length / sentences (1-2 + AI line) | chars 171-258; sentences 2-3 | PASS |
| keywords >= 7, no max published | min 15 max 28 | PASS |
| keywords no spaces after commas, none empty/dup | ok | PASS |
| keywords free of AI/tool terms | True | PASS |
| no brand/camera terms | True | PASS |
| no years/dates | True | PASS |
| no all-caps words in keywords/description (except 'AI-generated' ends) | [] | PASS |
| FND-R2-1 A-1057 'lemon' first | lemon | PASS |
| FND-R2-2 weak terms out of rows A-1069/1061/1053/1043 | {1069: False, 1061: False, 1053: False, 1043: False} | PASS |
| keywords subset of A-0026 r2 (plus lemon) | True | PASS |
| sample row not copied | ok | PASS |

## 6. Output report

```
=== OUTPUT PS-MAIN-T-0030 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0
deliverable: projects/PS-MAIN/outputs/PS-MAIN-A-0027__metadata-batch-2-123rf__r1.csv (48 rows) and this .md
criteria: 1 ✓ complete metadata, counts within limits, no trademarks or names, 10-image spot check (section 4), AI flag as portal step (section 2), CSV matches the sample format (section 5). 2 ✓ 48 rows, header and quoting identical to the sample, oldfilename = A-0026 r2 Filename minus .jpg, 123rf_filename and country empty, every description ends 'AI-generated image.' and is not a copy of the title, script check in section 5.
decisions taken (with citations): DR-0172 format choices; CRLF line endings copied from the sample; FND-R2-1 and FND-R2-2 applied (DR-0171); descriptions describe visible detail only (RS-PS-07§2.2, DL-PS-2§2.5).
facts used: F-0018, F-0019, F-0123, F-0131, F-0132 (VERIFIED as cited in the brief); F-0122 SUPERSEDED by F-0131 (same 7-keyword minimum); registers not re-read except the F-0122/F-0123/F-0131/F-0132 and DR-0171/0172 lines.
self-check: rule set ✓ · L6 ✓ · scope ✓ (only the two A-0027 files written; no commit; no images opened)
known limitations: 123RF's CSV layout and any filename-length limit are not in FACTS; the import is untested. Descriptions come from earlier viewing, not a fresh look.
suggestions (out of scope): record the import outcome; confirm A-1049 and A-1052 before any upload.
amendment proposals: none
=== END OUTPUT ===
```
