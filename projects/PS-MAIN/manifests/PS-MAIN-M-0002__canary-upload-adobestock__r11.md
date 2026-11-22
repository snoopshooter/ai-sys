=== MANIFEST PS-MAIN-M-0002 r11 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016, AM-0017
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → fix directions DR-0089; A1 audit PS-MAIN-T-0020 r2 (PASS-WITH-MINORS) → DR-0091; A2 audit PS-MAIN-T-0020 r3 (PASS-WITH-MINORS, FND-1 Category required) → DR-0093; DR-0097 (F-0125, F-0127 registered VERIFIED); A1 audit PS-MAIN-T-0020 r4 (PASS-WITH-MINORS); DR-0098 (Principal category decisions: A-1019 → Plants and flowers, A-1013 → Lifestyle; A-0016 r4); DR-0094 (Route W: Category picked by name); DR-0101; A1 audit PS-MAIN-T-0020 r5 (PASS-WITH-MINORS); A2 audit PS-MAIN-T-0020 r5 (PASS); DR-0105 (approval of r5, lapsed on this change, L5§3.4); RUNLOG PS-MAIN-M-0002 run 1 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-1-20261121T154913Z-runlog__r1.md; halted at check-in, no external action); DR-0106 (Principal uploads the 10 files himself; precondition E9); DR-0107 (QBATCH answers Q-?1 B, Q-?2 B, Q-?3 A, Q-?4 A); A1 audit PS-MAIN-T-0020 r6 (PASS-WITH-MINORS) → DR-0109; A2 audit PS-MAIN-T-0020 r6 (PASS, issue #32) → DR-0110; DR-0108 (E9 record: the Principal's upload); DR-0111; DR-0112 (AM-0017 ratified; approval of r6, lapsed on this change, L5§3.4); RUNLOG PS-MAIN-M-0002 run 2 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-2-20261121T203133Z-runlog__r1.md; halted at action 3 (E9): 13 files in Uploaded Files, portal in Ukrainian, AI banner, 22 portfolio items; no external change); DR-0113 (fixes for r7: 3 named untouched files in E9, English locale '/en/', uploads banner, risk basis); AM-0017; A1 audit PS-MAIN-T-0020 r7 (PASS-WITH-MINORS; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__r7.md; Notes FND-3 to FND-7 folded in here); A2 audit PS-MAIN-T-0020 r7 (PASS, issue #34); DR-0115 (Adobe account language English); DR-0117 (approval of r7 under AM-0017, lapsed on this change, L5§3.4); RUNLOG PS-MAIN-M-0002 run 3 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-3-20261121T210905Z-runlog__r1.md; halted at action 4: the portal shows the Category names in Title Case; no external change); DR-0119 (label rule, replacing the exact-case rule of A1 r4 FND-3 / DR-0100(3)); A1 audit PS-MAIN-T-0020 r8 (M-0002 r8 FAIL, FND-1 and FND-2 Major; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__r8-all.md); DR-0121 (fixes for r9: Category stop limited to the 7 names used; submit control 'Submit N files'); metadata PS-MAIN-A-0016 r4 (§3, §3A); A1 audit PS-MAIN-T-0020 r9 (projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__r9.md); A2 audit PS-MAIN-T-0020 r8/r9 (PASS, issue #36); DR-0123 (M-0002 r9 accepted and approved; that approval lapses with this change, L5§3.4); RUNLOG PS-MAIN-M-0002 run 4 (20261122T081442Z; stopped after action 3, payout page-data flag) → DR-0126; DR-0127 (Principal: the account can submit; flag recorded; Submit-response stop); RUNLOG PS-MAIN-M-0002 run 5 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-5-20261122T082131Z-runlog__r1.md; stopped in action 4: AI note after ticking 'Created using generative AI tools'; 'Recognizable people or property?' unanswered; unsaved AI tick on file #1; no external change saved); DR-0129 (fixes for r10: AI note recorded, not a stop; 'Recognizable people or property?' → 'No'; leftover run-5 state); DR-0054; DR-0132 (Principal connected Payoneer as the Adobe payout provider; flag recorded at action 2); A1 audit PS-MAIN-T-0020 r10 (M-0002 r10 FAIL, FND-1 Major 'Save work'; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__r10-all.md) → DR-0133 (fixes for r11: 'Save work' step with persistence check; 'Include in submission' as the guard selection; AI note after an optional leading 'Note:'; post-submit people/property 'not displayed'; run-5 tab never used; cite DR-0132); package PS-MAIN-A-0017 r16; DR-0076, DR-0083, DR-0084, DR-0085, DR-0086, DR-0087; F-0008, F-0009, F-0010, F-0011, F-0105, F-0106, F-0111, F-0125, F-0127
status: DRAFT (r11 supersedes r1, r2, r3, r4, r5, r6, r7, r8, r9 and r10; r1–r10 must not be approved or run; r10 was not approved (A1 r10 FAIL, FND-1); the r9 approval (DR-0123) lapsed with r10 (L5§3.4); r11 makes only the DR-0133 changes; approval under AM-0017 only after the A1 and A2 delta audits r10→r11 pass; DR-0127, DR-0129, DR-0132, DR-0133; run-5 RUNLOG)

project / target / environment: PS-MAIN / Adobe Stock Contributor Portal (web, browser) / production: the Principal's own Chrome on his Mac, with his signed-in Adobe Stock contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token or code (L5§6.1–6.2).
risk basis: the risk is deliberately raised to R3 under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing: these are the first submissions of this project's AI content to the account (22 existing portfolio items, run 2); DR-0113(4)), per DR-0088 Q-?2. A 10-file canary would otherwise be R2 (DC-PS§5.1: below the profile threshold of 50 files per agency per day). The Principal approves by quoting the manifest ID and checksum (L5§3.3).
upload route (DR-0106, DR-0107): the Operator uploads nothing. Before the run, the Principal himself puts the 10 files into Uploaded Files by drag-and-drop from Drive 03-final (precondition E9). This is his own action, reversible before submission (F-0111). The Operator starts with a read-only check of Uploaded Files, then labels, checks, saves (DR-0133(1)), selects and submits.
leftover state from run 5 (DR-0129(3); DR-0133(4); run-5 RUNLOG): run 5 left a Chrome tab open on https://contributor.stock.adobe.com/en/uploads with file #1's (PS-MAIN-A-1014_sur-s02-vv1-i1.jpg) detail panel showing an unsaved "Created using generative AI tools" tick ("Save work" not pressed; the page data still showed isGenTech false). That run-5 tab is never used: the Operator does not read, click, save, untick, reload or close anything in it. The run starts in a new tab at action 1 and every action of this manifest is done in that new tab (the run-5 tick was never saved, run-5 RUNLOG; unsaved state is discarded, DR-0129(3)). Any unsaved-changes or leave-page prompt or dialog, at any point of the run → do not answer it (no button pressed), STOP (stop (u)). The Operator records in the RUNLOG whether the run-5 tab was seen (left unused) and that the run started in a new tab at action 1.
untouched files (DR-0113(1)): Uploaded Files also holds exactly these 3 named files, the project's own KEEP assets outside the canary, uploaded by the Principal (run-2 RUNLOG):
- U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg
- U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg
- U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg
They are left untouched: never labelled (no field entered, edited or saved; 'Save work' is never pressed for them, DR-0133(1)), never selected for submission ('Include in submission' never ticked) and never submitted. They are recorded (name, state, any size or dimensions shown) in the backup/export record and at actions 3, 8 and 13. Reading a file's name read-only, as in run 2 (viewing its detail panel without changing any field or tick; the submit control stayed at 0 files, run-2 RUNLOG), is not labelling or selecting. If reading a name would need any field change or tick → STOP.
portal language (DR-0113(2); derived navigation step, DR-0113): every Contributor Portal page (https://contributor.stock.adobe.com/…) is opened with the English locale path segment '/en/'. If a portal URL reached or shown carries '/ua/' or any other locale segment, the Operator re-opens the same URL with that segment replaced by '/en/' before reading or acting on the page. Examples (run-2 URLs with '/ua/' replaced): https://contributor.stock.adobe.com/en/portfolio, https://contributor.stock.adobe.com/en/uploads, https://contributor.stock.adobe.com/en/uploads/review. After action 1, these '/en/' URLs (and any other Contributor Portal '/en/' URL this manifest needs) may be opened directly, without clicking through the portal (A1 r7 FND-6). The action 1 help-page link (run 2: https://contributor.stock.adobe.com/, which redirected to /ua/portfolio) is followed as written; the URL it lands on is handled by this rule. A portal URL with no identifiable locale segment after that, the '/en/' URL does not load, redirects to another locale, or any doubt → STOP. Category language check (DR-0121 FND-1): it applies only to the 7 Category names this manifest uses (Food, The environment, Business, States of mind, Plants and flowers, Graphic resources, Lifestyle). If any of these 7 is not offered in the Category drop-down under the label rule (below) → STOP; there is no translation mapping. Other drop-down entries (e.g. 'Landscapes') are recorded in the RUNLOG and otherwise ignored; they are never selected.
label rule (DR-0119): wherever this manifest requires a portal label to equal a label it names (the Category names; navigation labels such as Uploaded Files; field and control labels such as 'Photos', "Created using generative AI tools", 'Save work' and 'Include in submission' (DR-0133(1)) and the Submit control, which is matched by the pattern 'Submit N files' (the label rule applies to the words; N must equal the selection-guard count: 2 at action 7, 8 at action 12; DR-0121 FND-2; run 3 observed 'Submit 0 files')), the portal label matches when the two are equal after ignoring letter case and collapsing whitespace (each run of spaces counts as one space). Spelling, words, punctuation and singular/plural must still be identical; anything else → STOP. The rule covers portal labels only: file names and the A-0016 r4 values entered (titles, keywords) must still match exactly. Observed in run 3 (RUNLOG 20261121T210905Z, action 4): on the '/en/' pages the Category drop-down shows the names in Title Case, among them 'The Environment', 'States of Mind', 'Plants and Flowers' and 'Graphic Resources'; under this rule they match the F-0125 names 'The environment', 'States of mind', 'Plants and flowers' and 'Graphic resources'. The drop-down also shows 'Landscapes' where F-0125 has 'Landscape': singular/plural differs, so 'Landscapes' ≠ 'Landscape' (not used in this manifest; recorded and ignored, DR-0121 FND-1).

objective: submit the 10 canary images of the PS-MAIN pilot (DR-0087) to Adobe Stock for review, to learn:
- the acceptance rate and the review time;
- whether files with no embedded colour profile (treated as sRGB) pass, and whether files carrying a Google C2PA manifest pass (DR-0084).
Every file is labelled as generative AI, typed Photos and not editorial. The canary inside this manifest is 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below. They are byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084). Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>" (Drive 03-final folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze). The Principal drags them from this folder into Uploaded Files before the run (E9); the Operator does not upload.
- Metadata: PS-MAIN-A-0016 r4 §3, using the row for each asset ID (title and keywords; unchanged from r2), and PS-MAIN-A-0016 r4 §3A (Adobe Stock Category name), entered by web form (Route W only, DR-0089 FND-6; DR-0094; DR-0107).
  - The Adobe CSV (A-0016 adobestock r4) is NOT used in this canary. It is deferred to the full batch (DR-0086 fallback; DR-0089; DR-0107: CSV route is a separate task). The A-0016 r4 CSV must not be uploaded as a CSV (names in a numeric column; F-0127 (b); A1 T-0023 FND-5).
- PASS records:
  - curation: PS-MAIN-A-0014 r1 + PS-MAIN-T-0016 A1 audit + DR-0083 (the Principal's review as A2, AM-0015);
  - file prep: PS-MAIN-A-0015 r1 + PS-MAIN-T-0018 A1 audit + DR-0087 (AM-0016);
  - metadata, titles and keywords: PS-MAIN-A-0016 r2 + PS-MAIN-T-0019 A1 audit + DR-0087 (AM-0016) (unchanged in A-0016 r3 and r4);
  - metadata, category values: PS-MAIN-A-0016 r4 + PS-MAIN-T-0023 A1 audit, accepted per DR-0098 (the Principal's recorded review as A2, AM-0015/AM-0016).
- Package listing: PS-MAIN-A-0017 r16.

file list (order = curation rank; # 1–2 = canary, labelled and submitted first). PASS column: C = curation (A-0014 r1 row, verdict, rank), T = technical (A-0015 r1 §3 row), M = metadata (A-0016 r4 §3 row; same row and title/keywords as r2). Category column = the Adobe Stock Category name from A-0016 r4 §3A (F-0125 names); the portal drop-down entry that matches it under the label rule is selected (DR-0119).

| # | asset | file | bytes | sha256 | PASS (C / T / M) | category (A-0016 r4 §3A) | stage |
|---|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1014 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | 8732894 | b7617fd6601070953257b629cc9131502fe05c8378c87bf73450b89a064bcd75 | C #9 KEEP rank 1 / T #6 / M #6 | Food | canary |
| 2 | PS-MAIN-A-1020 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | 8025762 | 90c6912ba532e2d0d0e7e21df7e9f5e241405430857da5b9ea97dcfdea19a680 | C #15 KEEP rank 2 / T #10 / M #10 | The environment | canary |
| 3 | PS-MAIN-A-1011 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | 7932147 | e6795b29f1cdecfb9c39dca1a8d1896d9fd2b82ec68a5ede73fcdeb9efca9500 | C #6 KEEP rank 3 / T #3 / M #3 | Business | remainder |
| 4 | PS-MAIN-A-1016 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | 7956474 | d9b0f2987a445cc9e9ccdf3e298eb0e131f94a956c5fd00d05e3cb49bd5999c7 | C #11 KEEP rank 4 / T #7 / M #7 | States of mind | remainder |
| 5 | PS-MAIN-A-1019 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | 9215991 | 82fe761b449eb83af2f93b5da77e3766c42084523f757a1005ef187452750a42 | C #14 KEEP rank 6 / T #9 / M #9 | Plants and flowers | remainder |
| 6 | PS-MAIN-A-1009 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | 8126083 | b47c4814d40ff046b790fb1d53b07ce91269686a8f1bced6e917cb6338166a07 | C #4 KEEP rank 10 / T #2 / M #2 | Plants and flowers | remainder |
| 7 | PS-MAIN-A-1022 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | 8249700 | 4ced95b13e000ec57a963cd9cbec73b2106b6f25b8893b03f361580f0924c922 | C #17 KEEP rank 11 / T #11 / M #11 | States of mind | remainder |
| 8 | PS-MAIN-A-1026 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | 7961028 | b0940f671221c1ae49af6e8a338ce2c635aaa3ba9fdf67d1598c862262decb1a | C #21 KEEP rank 13 / T #13 / M #13 | Graphic resources | remainder |
| 9 | PS-MAIN-A-1008 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | 11439426 | 956ff6981938ce87b0aeb3ace34875644b1779bb9b133109aa964980648a99cb | C #3 KEEP rank 14 / T #1 / M #1 | Plants and flowers | remainder |
| 10 | PS-MAIN-A-1013 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | 8258482 | 646eb7144ba73ef00a76a138498eaf5a49cdda2061c4ce45b894d400d514ef71 | C #8 KEEP rank 16 / T #5 / M #5 | Lifestyle | remainder |

facts relied on (all VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; statements are in PS-MAIN-A-0001 r2 'facts for register' and PS-MAIN-A-0005 r1/r2; F-0125 and F-0127 in PS-MAIN-A-0019 r1):
- F-0011 (PS-AGENCY-UPLOAD-adobestock, expires 2027-02-12):
  - T6-01: photos are uploaded in the Contributor Portal via Browse or drag-and-drop. Source: https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html (this is the route the Principal uses for E9; DR-0106).
  - T6-41: contributors upload directly through the Contributor Portal.
  - T6-07, quoted in full with its scope (A-0005 r2 'facts for register'): "JPEG and raw images can be published from Adobe Bridge via the Publish panel; titles, categories and keywords are then added and submitted in the Contributor Portal (T6-C8)". Source: https://helpx.adobe.com/bridge/using/publish-images-adobe-stock-contributor.html (page's canonical: https://helpx.adobe.com/bridge/desktop/share-and-export/publish-images-to-adobe-stock.html).
    - Scope: the statement describes the Adobe Bridge route. This manifest uses the browser route (T6-01).
    - Applying the statement's submit step to browser uploads is derived: both routes end in the Contributor Portal. Because of this, actions 7 and 12 stop if no explicit Submit control is shown (DR-0091 FND-2).
  - FR-025 / T6-09: upload limits and a review-queue cap exist; no numbers are published.
- F-0105 (PS-AGENCY-QUOTA-adobestock): Adobe applies a weekly submission limit and a cap on content pending moderation; hitting either pauses submission temporarily.
- F-0106 (PS-AGENCY-QUOTA-adobestock): no numeric limit, reset rule or new-contributor rule was found.
- F-0111 (PS-AGENCY-WITHDRAW-adobestock): before submission, files can be permanently deleted in Uploaded Files; deletion is not possible after submission; no changes during moderation and no withdraw-from-review path was found.
- F-0008 (PS-AGENCY-AI-adobestock, expires 2027-02-12):
  - #2: the "Created using generative AI tools" checkbox is required for all gen-AI content.
  - #3: the fictional people/property checkbox applies only when such content is present.
  - #7: releases are needed only for real people or real property.
  - #11: gen-AI content cannot go to Illustrative Editorial.
  - #12: at most three versions of similar assets.
  - #13: photorealistic AI is submitted as Photos.
- F-0010 (PS-AGENCY-META-adobestock, expires 2027-02-12):
  - #2: title ≤ 70 characters.
  - #3/#5: ≤ 50 or ≤ 49 keywords (conflict C1); the first 10 are the most important.
  - #6: one language, matching the account.
- F-0125 (PS-AGENCY-META-adobestock-CATEGORIES, expires 2027-05-20; registered VERIFIED by DR-0097; statement in PS-MAIN-A-0019 r1 F-?1a): the 21 contributor category names, names only. The 7 names used here (Food; The environment; Business; States of mind; Plants and flowers; Graphic resources; Lifestyle) are spelled exactly as in F-0125 and A-0016 r4 §3A. The portal displays them in Title Case (run 3: 'The Environment', 'States of Mind', 'Plants and Flowers', 'Graphic Resources'): same words, display case differs; F-0125 is not changed, and the portal labels are matched under the label rule (DR-0119). The portal's 'Landscapes' ≠ F-0125 'Landscape' (not used here).
- F-0127 (PS-AGENCY-META-adobestock-CATEGORY-REQUIRED, expires 2027-02-19; registered VERIFIED by DR-0097; statement in PS-MAIN-A-0019 r1 F-?2), channel-scoped:
  - (a) portal photo submission lists Category under 'Specify the required metadata'; Sensei suggests a category, and the contributor reviews or changes it via a drop-down. Source: https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html
  - (b) the CSV Category column takes a number; not used here (Route W only; numeric codes F-0126 UNVERIFIED and not relied on, DR-0094).
- F-0009 (PS-AGENCY-SPEC-adobestock, expires 2027-05-13): JPEG, sRGB, 4–100 MP, ≤ 45 MB.
  - All 10 files are 16.78–17.20 MP and 7.93–11.44 MB (A-0015 r1 §3).
  - None has an embedded colour profile; they are treated as sRGB per DR-0084. This canary tests whether Adobe accepts that.
- 'Photos' type reconciliation (DR-0089, FND-10): typing a file 'Photos' while ticking the gen-AI checkbox labels it as AI and does not present it as a photograph. This follows F-0008 #13 and is consistent with DL-PS-2§4.1.

backup / export:
- Source side: nothing changes. The 10 files stay in Drive 03-final. Their sha256 values are recorded above and in projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv.
- Agency side: before any write, the Operator records in the RUNLOG (read-only):
  - the full contents of Uploaded Files: every item's file name, its submitted/unsubmitted state, and any size or dimensions the portal shows for it (DR-0107 Q-?4), including the 3 untouched files U1–U3 (DR-0113(1));
  - the number of items in the submitted / in-review list;
  - whether any listed file name already appears in the submitted / in-review list;
  - the full text of the site-wide uploads banner about AI titles and real newsworthy events, if shown (DR-0113(3));
  - the portal URLs opened, each with the '/en/' segment (DR-0113(2));
  - the payout page-data flag values (DR-0127; DR-0132; run 4 and run 5: canSubmitAssetsToModeration = false, submissionEligibilityDisabledReason = "PAYMENT_PROVIDER_NOT_CONFIGURED"). The Principal has since connected Payoneer as the Adobe payout provider (DR-0132), so the flag should clear; the Operator records the values seen (or "flag not present"). Still set → record and proceed per DR-0127; not a stop by itself.

expected before (preconditions):
- E1: manifest status is APPROVED; the approver is the Principal (approving by ID and checksum); the approval is less than 72 h old; the checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's Adobe Stock contributor account. The Operator does not sign in.
- E3: an Orchestrator sha256 record of the 10 source files exists, taken from the Principal's connected 03-final folder after the last manifest change and no more than 72 h before the run; all match (DR-0091 FND-3; DR-0089).
  - All 10 hashes must equal the table above.
  - No record, a record outside that window or any mismatch → STOP.
- E4: no file name from the list is already in the submitted / in-review list or the portfolio. This prevents duplicate submission (DL-PS-2§5.3). The upload area (Uploaded Files) is governed by E9 (DR-0107 Q-?4).
- E5: the portal shows no submission-limit, review-queue or account warning.
- E6: M-0003 and M-0004 are not running at the same time (one agency at a time).
- E7: the Principal's confirmation that the existing Adobe Stock portfolio holds no near-duplicates of these 10 images (DL-PS-1§5.2) is recorded in the DR that records the approval of this manifest (DR-0091 FND-4; DR-0089 FND-9).
  - The Operator reads that DR and cites its ID in the RUNLOG.
  - It stops if the DR or the confirmation is absent.
  - The approvals line keeps its format.
- (E8 is not used in this manifest.)
- E9: before the run, the Principal himself has uploaded the 10 file names in the file list and the 3 untouched files U1–U3 into Uploaded Files, by drag-and-drop from Drive 03-final (DR-0106; DR-0113(1)). The Operator checks this in action 3 (read-only):
  - Uploaded Files holds exactly the 10 file names in the file list plus exactly the 3 untouched files U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (13 items), and nothing else; none of the 13 is submitted (DR-0107 Q-?1 B as amended by DR-0113(1)).
  - U1–U3 are left untouched (never labelled, selected or submitted) and recorded (DR-0113(1)).
  - Any missing, renamed or duplicate file (among the 10 or U1–U3), or any other file in Uploaded Files → STOP.
  - Size rule (DR-0107 Q-?2 B), for the 10 listed files: record every size and every dimension the portal shows. A shown size matches only if it equals the table's bytes rounded to the shown precision in decimal MB (bytes ÷ 10^6) or in binary MiB (bytes ÷ 2^20). A shown size that does not match, a size shown in any other unit, or any doubt → STOP. Dimensions are recorded only. No size shown → record "no size shown" (run 2 found none); E9 then rests on names and state (DR-0109). Any size or dimensions shown for U1–U3 are recorded only (they have no table bytes).
  - Reference values (derived from the table bytes; MB / MiB at 1 and 2 decimals): #1 8.7 / 8.3, 8.73 / 8.33; #2 8.0 / 7.7, 8.03 / 7.65; #3 7.9 / 7.6, 7.93 / 7.56; #4 8.0 / 7.6, 7.96 / 7.59; #5 9.2 / 8.8, 9.22 / 8.79; #6 8.1 / 7.7, 8.13 / 7.75; #7 8.2 / 7.9, 8.25 / 7.87; #8 8.0 / 7.6, 7.96 / 7.59; #9 11.4 / 10.9, 11.44 / 10.91; #10 8.3 / 7.9, 8.26 / 7.88. For any other shown precision, apply the rule to the table bytes.

field rules for every file (brief; DR-0088 Q-?3; DL-PS-2§2–§4; DR-0093; DR-0129(2); DR-0133(1)):
- Fill only these covered fields:
  - asset type Photos (F-0008 #13);
  - "Created using generative AI tools" ticked (F-0008 #2);
  - title = the A-0016 r4 §3 title exactly (F-0010 #2, ≤ 70);
  - keywords = the A-0016 r4 §3 keywords, all of them, in the given order (29–32 per file, within F-0010 #3/#5);
  - Category = select in the portal's Category drop-down the entry that matches, under the label rule (DR-0119; any other variant → STOP), the name given for the file in the "category" column of the file list (A-0016 r4 §3A; names from F-0125). Category is required portal metadata, and the contributor changes the Sensei suggestion via the drop-down (F-0127 (a); DR-0093, DR-0094):
    - the A-0016 r4 name overrides any category Sensei pre-suggests or pre-selects; change it to the A-0016 r4 name;
    - no drop-down entry matches the name under the label rule → STOP;
  - language English, if asked (F-0010 #6; DL-PS-2§2.4);
  - 'Recognizable people or property?' = select 'No' for every file (DR-0129(2)): A-0014 r1 curation found no people, faces, hands, logos or brands (DR-0054 people-free check); releases are needed only for real people or real property (F-0008 #7). The field label and the option 'No' are portal labels matched under the label rule (DR-0119). Run 5 found this field with no option chosen (Yes / No not chosen; run-5 RUNLOG). A field that asks for releases or property details after 'No' is selected → STOP (stop (t)). The field or the option 'No' cannot be found → STOP.
- Leave these as they are:
  - "fictional people/property" (run 5: "People and Property are fictional", shown after the AI tick): unticked, because no people or property are present (F-0008 #3; A-0014 r1 §1);
  - releases: none, nothing attached (F-0008 #7);
  - Editorial / Illustrative Editorial: not selected (F-0008 #11; DL-PS-2§4.1).
- Any other field (e.g. a description):
  - optional and blank, unticked or unselected → leave it so and list it in the RUNLOG;
  - STOP if it is required to proceed, comes pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price. ('Recognizable people or property?' is a covered field above, DR-0129(2).)
- Save (DR-0133(1); A1 r10 FND-1; run-5 RUNLOG: without 'Save work' the AI tick did not reach the page data, isGenTech stayed false):
  - files are labelled one at a time. For each of files #1–#10, after its fields are entered (action 4 / 9) and checked (action 5 / 10), the Operator presses the detail panel's 'Save work' control (label rule, DR-0119) for that file only: the panel must show only that file (one file ID, its original name) when 'Save work' is pressed; a panel showing more than one file or another file → STOP;
  - after saving, the Operator confirms that the entered values persist: it reselects the file's tile and reads the panel; the title, the full keyword list in order, the Category, the AI tick, the type Photos and 'Recognizable people or property?' = 'No' must equal the values checked before saving. Any value not persisted → STOP;
  - a save error or validation message, or no 'Save work' control found under the label rule → STOP (stop (v));
  - the Operator never navigates away from a file (to another tile, page or tab) while it has unsaved changes; any unsaved-changes or leave-page prompt → do not answer it (no button pressed), STOP (stop (u));
  - 'Save work' is never pressed for U1–U3 (DR-0113(1); DR-0133(1)), and is not pressed in actions 6–7 or 11–12.
- 'Include in submission' (DR-0133(1)): this portal include tick is the selection used by the selection guards (actions 6, 7, 11, 12) and stop (p). It is ticked only for the guarded files (#1–2 in action 6; #3–10 in action 11), never for U1–U3, and is not ticked in actions 4–5 or 9–10.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → in a new tab (DR-0133(4); the run-5 tab is never used, see "leftover state from run 5"), open https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html (source of F-0011 T6-01). On that page, follow its link to the Adobe Stock Contributor Portal upload page in the signed-in session, and record the resulting URL in the RUNLOG.
    - No VERIFIED register statement gives the portal's own URL; this help page is the best sourced entry point (DR-0089, FND-1).
    - The Operator never searches.
    - English locale (DR-0113(2); derived navigation step): if the resulting URL carries '/ua/' or any other locale segment, re-open the same URL with that segment replaced by '/en/' (e.g. https://contributor.stock.adobe.com/en/uploads), and open every later Contributor Portal page the same way (see "portal language"). Record each '/en/' URL opened. The '/en/' URL does not load, redirects to another locale, or any doubt → STOP.   reversible: yes (read-only)
 2. Preflight: check E2, E4, E5, E6 and E7 and record the backup/export state (including the full contents of Uploaded Files with U1–U3, and the full text of the site-wide uploads banner about AI titles and real newsworthy events, if shown; that banner is recorded, not a stop, DR-0113(3)). Record the payout page-data flag values (canSubmitAssetsToModeration, submissionEligibilityDisabledReason), or "flag not present" (DR-0127; DR-0132: the Principal connected Payoneer, so the flag should clear); still set → record and proceed per DR-0127; not a stop by itself. Record whether the run-5 tab was seen (left unused) and that the run started in a new tab at action 1 (see "leftover state from run 5"; DR-0129(3); DR-0133(4)).   reversible: yes (read-only)
 3. E9 check (read-only; DR-0106, DR-0107 Q-?1 B, Q-?2 B, DR-0113(1)):
    - Uploaded Files holds exactly the 10 file names in the file list plus exactly U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg and U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (13 items) and nothing else, each once, none submitted;
    - record U1–U3 (name, state, any size or dimensions shown); they are left untouched;
    - record every size and dimension shown; each shown size of the 10 listed files meets the E9 size rule; no size shown → record "no size shown".
    Any missing, renamed, duplicate or other file, a submitted item, a non-matching size or any doubt → STOP.   reversible: yes (read-only)
    Canary, files # 1–2:
 4. File by file (#1, then #2; DR-0133(1)): each file goes through action 4 (entry), action 5 (check, 'Save work', persistence check) before the next file is opened; the Operator never navigates away from a file with unsaved changes. For each of files # 1–2, enter the fields under "field rules" from A-0016 r4 §3 (rows #6 and #10) and select the Category from A-0016 r4 §3A in the portal drop-down (#1 Food; #2 The environment; F-0125, F-0127 (a)). Record the full list of drop-down entries in the RUNLOG. No drop-down entry matches the file's name under the label rule, or any of the 7 Category names this manifest uses (Food, The environment, Business, States of mind, Plants and flowers, Graphic resources, Lifestyle) is not offered under the label rule (no translation mapping, DR-0113(2); DR-0119; DR-0121 FND-1) → STOP. Other drop-down entries (e.g. 'Landscapes') are recorded and ignored. For each file, select 'No' at 'Recognizable people or property?' (DR-0129(2)); a field asking for releases or property details after 'No' → STOP. After ticking "Created using generative AI tools", the generic AI note (stop (b) exception, DR-0129(1); matched after an optional leading 'Note:', DR-0133(2)) is recorded in the RUNLOG each time it is shown, with the file name; any other AI message → STOP. 'Include in submission' is not ticked here (DR-0133(1)). U1–U3 are not labelled.   reversible: yes (editable before submission)
 5. Pre-submit check, save and persistence check for each of files # 1–2 (the check below, then 'Save work', then the persistence check; DR-0133(1)):
    - the title equals the A-0016 r4 title exactly;
    - the full keyword list equals A-0016 r4, keyword by keyword and in the same order (#1: 31 keywords from "surreal" to "summer"; #2: 30 keywords from "solar panel" to "concept");
    - the selected Category matches the A-0016 r4 §3A name under the label rule (#1 Food; #2 The environment; DR-0119), not a Sensei suggestion (F-0127 (a));
    - "Created using generative AI tools" is ticked;
    - the type is Photos;
    - 'Recognizable people or property?' shows 'No' selected (DR-0129(2));
    - nothing editorial is selected, no releases are attached, and fictional people/property is unticked.
    Record the fields in the RUNLOG. Any mismatch → STOP (nothing is saved).
    - Then press the panel's 'Save work' control for that file only (the panel shows only that file; label rule; DR-0133(1)). A save error or validation message, or no 'Save work' control → STOP (stop (v)).
    - Persistence check: reselect the file's tile and read the panel; every value checked above must still be shown. Any value not persisted → STOP (stop (v)). Record in the RUNLOG that 'Save work' was pressed and the persistence check result, with the file name.
    - Only then open the next file. Any unsaved-changes or leave-page prompt → not answered, STOP (stop (u)).   reversible: yes (the check is read-only; saved metadata stays editable before submission and nothing is submitted)
 6. Selection guard (DR-0107 Q-?3 A): in the guards (actions 6, 7, 11, 12) and stop (p), "selected" means included for submission: the portal's 'Include in submission' tick (A1 r7 FND-3; DR-0133(1)). In Uploaded Files, select only files # 1–2 (PS-MAIN-A-1014_sur-s02-vv1-i1.jpg, PS-MAIN-A-1020_home-s06-vv1-i1.jpg) by ticking 'Include in submission' for each of them (label rule); it is not ticked for any other file. 'Save work' is not pressed here (DR-0133(1)); any unsaved-changes or leave-page prompt → not answered, STOP (stop (u)). Confirm that exactly 2 items are selected and that their names are exactly these two; confirm that none of U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg is selected (DR-0113(1)). The portal cannot submit a selection (only all items), any of U1–U3 selected, or any other count or name → STOP.   reversible: yes (selection only; nothing is submitted)
 7. Immediately before pressing Submit, confirm again that exactly the 2 items of action 6, with those names, are selected and that none of U1–U3 is selected; then submit them with the Contributor Portal's explicit Submit control (F-0011 T6-07, scope as quoted above; RS-PS-08§2.2). The Submit control is matched by the pattern 'Submit N files' (the label rule applies to the words; run 3 observed 'Submit 0 files'), and N must equal the selection-guard count, here 2; this is also an extra count guard (DR-0121 FND-2). No explicit Submit control shown, a Submit control label not matching 'Submit N files', N other than 2, any of U1–U3 selected, or any other count or name selected → STOP (DR-0091 FND-2; DR-0107 Q-?3 A; DR-0121). If pressing 'Submit N files' shows an error, a payment / payout / tax setup form, a confirmation dialog or anything not covered → STOP without further interaction (nothing in it is pressed, filled or closed; stop (s); DR-0127).   IRREVERSIBLE: no withdrawal path is in VERIFIED facts (F-0111; DR-0089).
 8. Canary verification:
    - files # 1–2 appear in the submitted / in-review list with their titles;
    - opening each one shows the full keyword list and the AI flag as entered, the Category shown matches the A-0016 r4 §3A name under the label rule (#1 Food; #2 The environment), and 'Recognizable people or property?' shows 'No' (DR-0129(2)); if the in-review view does not display the 'Recognizable people or property?' field, record 'not displayed' (not a stop); a displayed value other than 'No' → STOP (DR-0133(3));
    - files # 3–10 are still in Uploaded Files, unsubmitted;
    - U1–U3 are still in Uploaded Files, unsubmitted and untouched (recorded).
    Continue only if both files pass and there is no warning; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 9. File by file as in action 4 (#3, #4, … #10; each file goes through action 9 (entry) and action 10 (check, 'Save work', persistence check) before the next file is opened; DR-0133(1)), enter the fields for files # 3–10 as in action 4 (A-0016 r4 §3 rows #3, #7, #9, #2, #11, #13, #1, #5), including the Category drop-down selection from A-0016 r4 §3A as in the file list. No drop-down entry matches the file's name under the label rule, or any of the 7 Category names this manifest uses is not offered under the label rule (DR-0113(2); DR-0119; DR-0121 FND-1) → STOP. Other drop-down entries are recorded and ignored. For each file, select 'No' at 'Recognizable people or property?' (DR-0129(2)); a field asking for releases or property details after 'No' → STOP. The generic AI note shown after ticking "Created using generative AI tools" is recorded each time, with the file name, as in action 4 (stop (b) exception, DR-0129(1); matched after an optional leading 'Note:', DR-0133(2)); any other AI message → STOP. 'Include in submission' is not ticked here (DR-0133(1)). U1–U3 are not labelled.   reversible: yes (editable before submission)
10. Pre-submit check, save and persistence check for each of files # 3–10 as in action 5: title, the full keyword list and its order, the selected Category, the AI tick, Photos, 'Recognizable people or property?' = 'No' (DR-0129(2)); then 'Save work' for that file only and the persistence check (reselect the tile, read the panel), as in action 5 (DR-0133(1)); a save error or validation message, a value not persisted or no 'Save work' control → STOP (stop (v)); only then open the next file; any unsaved-changes or leave-page prompt → not answered, STOP (stop (u)).
    - Keyword counts: #3 32, #4 31, #5 30, #6 32, #7 29, #8 30, #9 29, #10 29.
    - Categories (A-0016 r4 §3A): #3 Business, #4 States of mind, #5 Plants and flowers, #6 Plants and flowers, #7 States of mind, #8 Graphic resources, #9 Plants and flowers, #10 Lifestyle.   reversible: yes (the check is read-only; saved metadata stays editable before submission and nothing is submitted)
11. Selection guard as in action 6, for files # 3–10: select only these 8 files by ticking 'Include in submission' for each of them (DR-0133(1)); 'Save work' is not pressed here; any unsaved-changes or leave-page prompt → not answered, STOP (stop (u)); confirm that exactly 8 items are selected and that their names are exactly the 8 file names # 3–10 in the file list; confirm that none of U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg is selected (DR-0113(1)). The portal cannot submit a selection, any of U1–U3 selected, or any other count or name → STOP.   reversible: yes (selection only; nothing is submitted)
12. As in action 7: immediately before pressing Submit, confirm again exactly the 8 items of action 11 with those names and that none of U1–U3 is selected; then submit them with the explicit Submit control (F-0011 T6-07), matched by the pattern 'Submit N files' as in action 7, with N equal to the selection-guard count, here 8 (DR-0121 FND-2). No explicit Submit control shown, a Submit control label not matching 'Submit N files', N other than 8, any of U1–U3 selected, or any other count or name selected → STOP. If pressing 'Submit N files' shows an error, a payment / payout / tax setup form, a confirmation dialog or anything not covered → STOP without further interaction, as in action 7 (stop (s); DR-0127).   IRREVERSIBLE (as in action 7)
13. Post-verify:
    - all 10 files are in the submitted / in-review list;
    - none of them remains in Uploaded Files;
    - Uploaded Files holds exactly U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg and U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg afterwards, unsubmitted and untouched (DR-0113(1)); record them;
    - the counts reconcile with the backup/export record (submitted / in-review +10; Uploaded Files −10, i.e. 13 → 3, since it held these 10 plus U1–U3 at action 3).
    Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: all 10 files are already in Uploaded Files (E9, the Principal's upload; U1–U3 also there, untouched, DR-0113(1)); the first 2 files (# 1–2) are labelled, checked, saved (DR-0133(1)), selected, submitted and verified in actions 4–8 · verify: action 8 · then one batch of 8 (# 3–10) in actions 9–12. This sits inside the DL-PS-2§3.2 canary of 10 files to this agency for this new batch type. The rest of the pilot waits for the review results.
pacing / quotas:
- 10 files in one session on one day. That is below the profile R3 threshold (50 per agency per day).
- Limits exist but their numbers are unpublished (F-0011 FR-025, T6-09; F-0105: a weekly submission limit and a pending-moderation cap exist; F-0106: no numbers found; DR-0088 Q-?1), so any limit, quota or review-queue message is a stop.
- No other account is used (DL-PS-2§3.3).
similar content: the 10 images are 10 different shots across 6 themes, with no variants of the same shot. That is under Adobe's limit of three similar assets (F-0008 #12; A-0014 r1 §2). The check against the existing portfolio is covered by E7.

expected after / verification:
- 10 new items in the submitted / in-review list, each named as in the table. Each shows:
  - the A-0016 r4 title;
  - the full keyword list in order;
  - the Category shown matches, under the label rule, the A-0016 r4 §3A name given for the file in the file list;
  - "Created using generative AI tools" ticked;
  - type Photos;
  - 'Recognizable people or property?' = 'No' (DR-0129(2)), or 'not displayed' recorded where the in-review view does not display that field (DR-0133(3));
  - not editorial.
- 0 items from this manifest remain in Uploaded Files, and there are no warnings. Uploaded Files holds exactly U1–U3, unsubmitted and untouched (DR-0113(1)).
- The RUNLOG records:
  - the portal URL reached in action 1 and every '/en/' portal URL opened (DR-0113(2));
  - the full text of the site-wide uploads banner, if shown (DR-0113(3));
  - the full Uploaded Files contents (including U1–U3) and every size and dimension shown at action 3, or "no size shown";
  - U1–U3 as recorded at actions 3, 8 and 13;
  - the selected names and counts confirmed in actions 6, 7, 11 and 12;
  - every optional field left blank;
  - any message about colour profile, C2PA or metadata;
  - the payout page-data flag values at action 2, or "flag not present" (DR-0127; DR-0132);
  - the generic AI note (DR-0129(1); DR-0133(2)) each time it is shown, with the file name;
  - for each of files #1–#10: that 'Save work' was pressed and the persistence check result (DR-0133(1));
  - 'not displayed' for 'Recognizable people or property?' where the in-review view does not display it (DR-0133(3));
  - whether the run-5 tab was seen (left unused) and that the run started in a new tab at action 1 (DR-0129(3); DR-0133(4)).

rollback plan:
- Before actions 7 and 12: the files stay in Uploaded Files, unsubmitted (not public). The Operator does not delete them: permanent deletion in Uploaded Files is possible before submission (F-0111), but it is not done under this manifest. Report the state to ORCH-PS-MAIN (DR-0106; DR-0107 Q-?4).
- After submission: deletion is not possible and no withdraw-from-review path was found (F-0111), so the submission is IRREVERSIBLE. Report the state to ORCH-PS-MAIN. Any later withdrawal needs its own manifest and gate (DC-PS§5.1).
- The source files are never touched.
- U1–U3 are never touched: they stay in Uploaded Files, unsubmitted, in every outcome (DR-0113(1)).

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, submission limit, review queue, account standing, colour profile, C2PA or content credentials. Exception (DR-0113(3)): the site-wide uploads banner warning against AI titles that suggest real newsworthy events, shown to all contributors before any action, is recorded (full text), not a stop. Exception (DR-0129(1)): the generic note shown under "Created using generative AI tools" after ticking it, with the text 'Please review our requirements before submitting content created using generative artificial intelligence tools. Reminder, you cannot submit content generated with reference to other artist(s) in the prompt.' (as quoted in DR-0129; run 5 showed it after the lead-in 'Note:', run-5 RUNLOG), is matched on the text shown after an optional leading 'Note:' (DR-0133(2)): that remaining text must match the quoted text under the label rule (DR-0119); no other prefix (or suffix) and no other wording is tolerated. Such a note is recorded each time it is shown (with the file name), not a stop. Basis: DL-PS-1§2.1 / RS-PS-03§2.2 forbid artist names in prompts, and ORCH checked the canary prompts (A-0012 r2, A-0013 r2): no artist references (DR-0129(1)). Any other AI message that names or follows one of these files remains a STOP;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a form field outside the "field rules" that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3);
- (e) a file count that is not exactly the one stated (13 present in Uploaded Files before labelling: the 10 listed files plus U1–U3; 2 then 8 submitted; 3 (U1–U3) left after post-verify);
- (f) at the E9 check (action 3) or later: a missing, renamed or duplicate file (among the 10 or U1–U3), any other file in Uploaded Files, a listed file or U1–U3 already submitted, or a shown size of a listed file that does not meet the E9 size rule (or is shown in another unit);
- (g) E3 not met (no sha256 record within the E3 window, or any mismatch);
- (h) a file name already present in the submitted / in-review list or the portfolio (E4);
- (i) the portal renames a file or asks for one to be renamed;
- (j) E9 not met (Uploaded Files does not hold exactly the 10 listed file names plus U1–U3 and nothing else, unsubmitted, uploaded by the Principal before the run);
- (k) the action 1 page is not reachable at the named URL, redirects to an unrelated page, or has no link to the Contributor Portal; the Operator never searches (DR-0089);
- (l) the AI checkbox or the asset-type field cannot be found;
- (m) E7 not met (no approval DR with the near-duplicate confirmation);
- (n) no explicit Submit control is shown (actions 7, 12), or its label does not match the pattern 'Submit N files' under the label rule, or N is not the selection-guard count (2 at action 7, 8 at action 12) (DR-0121 FND-2);
- (o) any doubt;
- (p) the selection guard fails (actions 6, 7, 11, 12): the portal cannot submit a selection, or the selected items are not exactly 2 (then 8) with the listed names, or any of U1–U3 is selected (DR-0107 Q-?3 A; DR-0113(1));
- (q) English locale not reached: a Contributor Portal page cannot be opened with the '/en/' segment, redirects to another locale, or any of the 7 Category names this manifest uses (Food, The environment, Business, States of mind, Plants and flowers, Graphic resources, Lifestyle) is not offered under the label rule (no translation mapping; DR-0113(2); DR-0119; DR-0121 FND-1); other drop-down entries (e.g. 'Landscapes') are recorded and ignored, not a stop;
- (r) any of U1–U3 would be labelled, selected or submitted, or is missing, renamed or submitted at actions 3, 8 or 13 (DR-0113(1));
- (s) pressing 'Submit N files' (actions 7, 12) shows an error, a payment / payout / tax setup form, a confirmation dialog or anything not covered → STOP without further interaction. The payout page-data flag (canSubmitAssetsToModeration = false, PAYMENT_PROVIDER_NOT_CONFIGURED) is recorded at action 2 and is not a stop by itself; it should clear after the Principal connected Payoneer (DR-0132); still set → record and proceed (DR-0127; DR-0132; A1 r9 FND-2 noted in DR-0123);
- (t) after 'No' is selected at 'Recognizable people or property?', a field asks for releases or property details (DR-0129(2));
- (u) any unsaved-changes or leave-page prompt or dialog → not answered (no button pressed), STOP; the Operator never navigates away from a file with unsaved changes (DR-0129(3); DR-0133(1));
- (v) 'Save work' (actions 5, 10): no 'Save work' control found under the label rule, the panel shows more than one file or another file, a save error or validation message, or an entered value not persisted at the persistence check (DR-0133(1)).

checksum: sha256:4cd63ea8a594c451caf8fd2ccc32372964cac9a6f50397e83a11550f45998e2b
approvals: DRAFT — awaiting audits (AM-0017)
=== END MANIFEST ===
