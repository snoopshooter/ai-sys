=== MANIFEST PS-MAIN-M-0003 r10 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016, AM-0017
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → fix directions DR-0089; A1 audit PS-MAIN-T-0020 r2 (PASS-WITH-MINORS) → DR-0091; A1 audit PS-MAIN-T-0020 r4 (PASS-WITH-MINORS; fixes adopted from M-0002 r4/r5); DR-0096 (quota and withdrawal facts registered); DR-0099 (metadata-limit facts registered; DR-0088 preconditions met); DR-0100 (M-0003/M-0004 r3 rulings); DR-0102 (ANSWERS to the r3 QBATCH: submission tab, AI category strings, near-duplicate confirmation; amends DR-0100(1)); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r3 (PASS-WITH-MINORS) → DR-0103; A1 audit PS-MAIN-T-0020 r5 (M-0002 r5, PASS-WITH-MINORS); DR-0101 (A-0016 r4 accepted; M-0002 r5 review plan); DR-0103 (fixes to r3 before A2: (2) parent + child category rule; (3) FND-2, FND-3, FND-6, FND-10); A2 audit PS-MAIN-T-0020 M-0003/M-0004 r4 (PASS; issue #31); RUNLOG PS-MAIN-M-0002 run 1 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-1-20261121T154913Z-runlog__r1.md; Chrome file_upload limit 3.8 MB); DR-0106 (Principal uploads the 10 files himself; precondition E9); DR-0107 (Q-?1 B, Q-?2 B, Q-?3 A, Q-?4 A); M-0002 r6 (the pattern applied here); A1 audit PS-MAIN-T-0020 r6 (M-0002 r6, PASS-WITH-MINORS; FND-1 action 2 must name E3; FND-2 E9 record) → DR-0109; DR-0110 (revise M-0003/M-0004 to the DR-0106/DR-0107 Principal-upload pattern, r5); DR-0111 (first E9 record: the Principal's upload to Dreamstime and 123RF, not submitted); DR-0112 (AM-0017 ratified; M-0003/M-0004 run under AM-0017 after their A1 + A2 pass); RUNLOG PS-MAIN-M-0002 run 2 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-2-20261121T203133Z-runlog__r1.md; 13 files in Uploaded Files, portal in Ukrainian); DR-0113 (M-0002 r7 fixes; (1) the 3 named untouched files); M-0002 r7 (U1–U3 handling applied here); DR-0114 (E9 record: all 13 files of Drive 03-final uploaded to Dreamstime and 123RF, not submitted; the DR-0113(1) pattern; interface language); AM-0017; A2 audit PS-MAIN-T-0020 M-0003/M-0004 r5 (PASS; projects/PS-MAIN/audits/a2/PS-MAIN-T-0020__A2-audit__M3M4-r5.md); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r6 (FAIL, FND-1 action 3 wording; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__M3M4-r6.md); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r7 (PASS, Notes only; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__M3M4-r7.md; Notes FND-1 to FND-3 folded in here); A2 audit PS-MAIN-T-0020 M-0003/M-0004 r7 (PASS, issue #35); DR-0116 (E7 confirmation; E10 not yet confirmed); DR-0118 (r7 accepted; not approved, waits for E10); RUNLOG PS-MAIN-M-0002 run 3 (projects/PS-MAIN/runs/PS-MAIN-M-0002__run-3-20261121T210905Z-runlog__r1.md; halted at action 4: the Adobe portal shows its English labels in Title Case; no external change); DR-0119 (label rule for all three manifests, replacing the exact-case rule of DR-0100(3)); A1 audit PS-MAIN-T-0020 r8 (M-0003 r8 PASS, Notes; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__r8-all.md); A2 audit PS-MAIN-T-0020 r8 (PASS, issue #36); DR-0120 (E10: the Principal's 'RF commercial OK'); DR-0121 (run order); DR-0122 (M-0003 r8 accepted); DR-0123 (M-0003 r8 approved under AM-0017; that approval lapsed with this change, L5§3.4); RUNLOG PS-MAIN-M-0003 run 1 (projects/PS-MAIN/runs/PS-MAIN-M-0003__run-1-20261121T213010Z-runlog__r1.md; halted at action 1: 'Start uploading' on /upload led to the buyer home page; after Back, /upload showed 'Submit files › Uploads'; no external change); DR-0125 (Dreamstime route for r9: entry /upload, the 'Uploads' tab, one reload of a public sign-up page, never 'Start uploading', full file names from the detail/edit panel, both grid pages, approval ratio and uploads-left recorded); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r9 (PASS-WITH-MINORS; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__M3M4-r9.md) → DR-0130 (r10 fixes: (3) transient header rule, (4) grid pager and 'Uploads' count badge, (5) detail-panel pre-fill, (6) F-0016 T6-21 wording, A1 r9 Note FND-10); metadata PS-MAIN-A-0016 r4 §3 (titles, descriptions, keywords; unchanged since r2); package PS-MAIN-A-0017 r15 (lists this r10); DR-0076, DR-0083, DR-0084, DR-0085, DR-0087; F-0013, F-0014, F-0015, F-0016, F-0113, F-0114, F-0116, F-0118, F-0119, F-0129, F-0130
status: DRAFT (r10 supersedes r1–r9; r1–r9 must not be approved or run; r9 passed A1 (A1 audit PS-MAIN-T-0020 M-0003/M-0004 r9, PASS-WITH-MINORS; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__M3M4-r9.md) and was not approved; r10 makes only the DR-0130 changes: (3) the transient header rule (a 'Login' / 'Sign up' header or sign-in redirect that resolves to the signed-in state by itself within 10 s with no action is not a sign-in screen and is recorded; otherwise, or any sign-in form → STOP); (4) the grid pager (next/previous page, page numbers) is a permitted read-only control, per-page and 'Show more' / 'Show less' settings are not changed, and the count badge on the 'Uploads' tab is not part of the label; (5) a detail panel that pre-fills fields by itself on opening is closed without saving, which is not a change by the Operator, and any save prompt → do not save, STOP; (6) the F-0016 T6-21 bullet no longer presents the 'Start uploading' button as part of the route (A1 r9 Note FND-10); approval under AM-0017 only after the A1 and A2 audits of r10 pass (DR-0112(3)); DR-0130. Earlier history: r8 was accepted (A1 r8 PASS, A2 r8 PASS; DR-0122) and approved under AM-0017 (DR-0123; E10 DR-0120); run 1 of r8 halted at action 1 before any write (RUNLOG 20261121T213010Z) and the DR-0123 approval lapsed with the r9 change (L5§3.4); r9 made only the DR-0125 changes (entry = https://www.dreamstime.com/upload; upload area = the 'Uploads' tab of 'Submit files › Uploads'; a public sign-up page → one reload, then STOP; 'Start uploading' never clicked; full file names read from each item's detail/edit panel (read-only), grid truncation not a mismatch, both grid pages checked, a name not readable in full → STOP; approval ratio and uploads-left values recorded); DR-0125; run-1 RUNLOG; r7 was accepted (A1 M3M4-r7 PASS, A2 M3M4-r7 PASS; DR-0118) but not approved: it waited for E10; r8 made only the DR-0119 label-rule change and the A1 M3M4-r7 Notes FND-1, FND-2 and FND-3; r6 was not approved (A1 audit PS-MAIN-T-0020 M-0003/M-0004 r6 FAILED it on FND-1); r4 passed A2 but was not offered for approval because it still contained Operator browser uploads (DR-0110); DR-0106, DR-0107, DR-0110, DR-0113, DR-0114). The r2 blocking precondition (E0) is cleared: the Dreamstime quota statements (F-0113, F-0114) and metadata-limit statements (F-0129, F-0130) are VERIFIED (DR-0096, DR-0099).

project / target / environment: PS-MAIN / Dreamstime contributor upload area: the 'Uploads' tab of the page 'Submit files › Uploads' at https://www.dreamstime.com/upload (route derived from M-0003 run 1, RUNLOG 20261121T213010Z; DR-0125; not a VERIFIED fact) / production: the Principal's own Chrome on his Mac, his signed-in Dreamstime contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token or code (L5§6.1–6.2).
risk basis:
- Risk is deliberately raised to R3 under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing on first submissions to a new account), per DR-0088 Q-?2. Under DC-PS§5.1 a 10-file canary would otherwise be R2, because it is below the profile threshold of 50 files per agency per day.
- Licence choice: this manifest selects the Dreamstime submission tab 'RF commercial' (F-0130; DR-0102 Q-?1). The Principal's 'RF commercial' confirmation is recorded in the approval DR (precondition E10; DR-0102 Q-?1; L2§3.3).
- Approval: approval under AM-0017 (Principal's own request + Orchestrator notice of ID and checksum, recorded in the approval DR) or by quoting ID and checksum (L5§3.3 as amended by AM-0017).
upload route (DR-0106, DR-0107, DR-0110): the Operator uploads nothing. Before the run, the Principal himself uploads the 10 files from Drive 03-final into the Dreamstime upload area, i.e. the 'Uploads' tab of 'Submit files › Uploads' at https://www.dreamstime.com/upload, where uploaded, not yet submitted files appear (DR-0125; observed in M-0003 run 1 with count 13) (precondition E9). This is his own action; the files are not public before submission. The Operator starts with a read-only check of that area, then labels, checks, selects and submits.
untouched files (DR-0114, applying DR-0113(1)): the upload area also holds exactly these 3 named files, the project's own KEEP assets outside the canary, uploaded by the Principal together with the 10 files (DR-0114):
- U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg
- U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg
- U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg
They are left untouched: never labelled (no field entered, edited or saved), never selected for submission and never submitted. They are recorded (name, state, any size or dimensions shown) in the backup/export record and at actions 3, 8 and 13. Reading a file's name read-only (without changing any field or tick) is not labelling or selecting. If reading a name would need any field change or tick → STOP.
portal language (DR-0114): every label this manifest requires (the submission tab, the category values and the category fields, the licence or tab names, the field names and the controls it names or uses, such as the 'Uploads' tab and the submit-for-review control; named labels under "names") must be shown in English and, where this manifest names the label, match it under the label rule (below). This manifest names no locale path and no language control, so the Operator does not change the site language (no locale-path change, no language control). There is no translation mapping. Any required label shown in a language other than English, or not matching as named under the label rule → STOP (stop (u)).
label rule (DR-0119): a portal label matches a label this manifest names (the submission tab, each AI-category string or its parent and child parts, licence or tab names, the page heading 'Submit files' and its tab 'Uploads', field names, and controls such as the submit-for-review control) when the two are equal after ignoring letter case and collapsing whitespace (each run of spaces counts as one space). Spelling, words, punctuation and singular/plural must still be identical (e.g. 'Landscape' ≠ 'Landscapes'; '&' ≠ 'and', so each of the two AI-category strings is matched on its own); anything else → STOP. The rule covers portal labels only: file names and the A-0016 r4 values entered (titles, descriptions, keywords) must still match exactly. It replaces the exact-case rule of DR-0100(3); background: in M-0002 run 3 Adobe showed its English labels in Title Case (RUNLOG 20261121T210905Z).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to Dreamstime for review. The run tests:
- acceptance and review time;
- whether files with no embedded colour profile (treated as sRGB) are accepted;
- whether files carrying a C2PA manifest are accepted (DR-0084).
Each file:
- states in its description that it is AI-generated;
- carries the Dreamstime AI category in the first category field and nothing in the other two (DR-0100(1), DR-0102 Q-?2, DR-0103(2));
- is submitted under the 'RF commercial' tab (DR-0102 Q-?1);
- has no people and no property, and is not editorial.
Canary inside the manifest: 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084).
  - Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>"
  - Drive 03-final folder ID: 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze
  - The Principal uploads them from this folder into the upload area before the run (E9); the Operator does not upload.
- Metadata: PS-MAIN-A-0016 r4 §3, one row per asset ID (title, description ending "AI-generated image.", keywords). Titles, descriptions and keywords are identical to A-0016 r2 (A-0016 r4 §0). The Adobe Stock categories in A-0016 r4 §3A are NOT used for Dreamstime. No CSV (DR-0085 Q-?2).
- PASS records:
  - curation: PS-MAIN-A-0014 r1 + PS-MAIN-T-0016 A1 audit + DR-0083 (AM-0015);
  - file prep: PS-MAIN-A-0015 r1 + PS-MAIN-T-0018 A1 audit + DR-0087 (AM-0016);
  - metadata (titles, descriptions, keywords): PS-MAIN-A-0016 r2 + PS-MAIN-T-0019 A1 audit + DR-0087 (AM-0016), unchanged in A-0016 r3 and r4 (A-0016 r4 accepted, DR-0101).
- Package listing: PS-MAIN-A-0017 r15, which lists this r10 and its checksum.

file list (order = curation rank; # 1–2 = canary, labelled and submitted first). PASS: C = curation (A-0014 r1 row, verdict, rank), T = technical (A-0015 r1 §3 row), M = metadata (A-0016 r4 §3 row; same row, title, description and keywords as r2).

| # | asset | file | bytes | sha256 | PASS (C / T / M) | stage |
|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1014 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | 8732894 | b7617fd6601070953257b629cc9131502fe05c8378c87bf73450b89a064bcd75 | C #9 KEEP rank 1 / T #6 / M #6 | canary |
| 2 | PS-MAIN-A-1020 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | 8025762 | 90c6912ba532e2d0d0e7e21df7e9f5e241405430857da5b9ea97dcfdea19a680 | C #15 KEEP rank 2 / T #10 / M #10 | canary |
| 3 | PS-MAIN-A-1011 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | 7932147 | e6795b29f1cdecfb9c39dca1a8d1896d9fd2b82ec68a5ede73fcdeb9efca9500 | C #6 KEEP rank 3 / T #3 / M #3 | remainder |
| 4 | PS-MAIN-A-1016 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | 7956474 | d9b0f2987a445cc9e9ccdf3e298eb0e131f94a956c5fd00d05e3cb49bd5999c7 | C #11 KEEP rank 4 / T #7 / M #7 | remainder |
| 5 | PS-MAIN-A-1019 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | 9215991 | 82fe761b449eb83af2f93b5da77e3766c42084523f757a1005ef187452750a42 | C #14 KEEP rank 6 / T #9 / M #9 | remainder |
| 6 | PS-MAIN-A-1009 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | 8126083 | b47c4814d40ff046b790fb1d53b07ce91269686a8f1bced6e917cb6338166a07 | C #4 KEEP rank 10 / T #2 / M #2 | remainder |
| 7 | PS-MAIN-A-1022 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | 8249700 | 4ced95b13e000ec57a963cd9cbec73b2106b6f25b8893b03f361580f0924c922 | C #17 KEEP rank 11 / T #11 / M #11 | remainder |
| 8 | PS-MAIN-A-1026 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | 7961028 | b0940f671221c1ae49af6e8a338ce2c635aaa3ba9fdf67d1598c862262decb1a | C #21 KEEP rank 13 / T #13 / M #13 | remainder |
| 9 | PS-MAIN-A-1008 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | 11439426 | 956ff6981938ce87b0aeb3ace34875644b1779bb9b133109aa964980648a99cb | C #3 KEEP rank 14 / T #1 / M #1 | remainder |
| 10 | PS-MAIN-A-1013 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | 8258482 | 646eb7144ba73ef00a76a138498eaf5a49cdda2061c4ce45b894d400d514ef71 | C #8 KEEP rank 16 / T #5 / M #5 | remainder |

facts relied on (all VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; statements in PS-MAIN-A-0001 r2 'facts for register', PS-MAIN-A-0005 r2, PS-MAIN-A-0018 r2 and PS-MAIN-A-0020 r1):
- F-0016 (PS-AGENCY-UPLOAD-dreamstime, expires 2027-05-13):
  - T6-21: upload via the website. Source https://www.dreamstime.com/upload, the "Upload Section" (website upload is the route the Principal uses for E9; DR-0106, DR-0110). The source page's "Start uploading" link is not used by this manifest: in run 1 it led to the buyer home page (DR-0125; DR-0130(6)).
    - KNOWN LIMITATION: the research marks this statement as derived, because the page names no browser route (DR-0089). Earlier reads of the button conflict (A1 r2 FND-5).
    - Entry route (DR-0125, derived from M-0003 run 1, not a VERIFIED fact): https://www.dreamstime.com/upload itself renders the contributor area 'Submit files › Uploads' (tabs 'Uploads', 'Under review', 'Refused files', 'Donate free photos', 'Upload newsworthy'; side panel with the approval ratio and the uploads left this week). On first load it may instead render the public marketing / sign-up page, whose "Start uploading" link led to the buyer home page https://www.dreamstime.com/ in run 1. The Operator never clicks "Start uploading" (DR-0125).
  - T6-14: processed images appear in "Unfinished" before their data is completed (CSV tutorial). r9 no longer uses it to locate the files: the E9 upload area is the 'Uploads' tab (DR-0125).
- F-0013 (PS-AGENCY-AI-dreamstime, expires 2027-02-12):
  - #1: AI images are accepted if the contributor holds all rights.
  - #3: the description must state the image is AI-generated.
  - #6: admin says the title or the description must state AI use (C6). The description ending "AI-generated image." satisfies both #3 and #6.
  - #4: the category "Illustrations and Clip Art/AI-generated" is mandatory.
  - #7: no AI-generated people. None are present (A-0014 r1 §1).
- F-0116 (PS-AGENCY-META-dreamstime, expires 2027-02-19): media info in English only; AI images need the Generative AI category (source wording "Illustrations & Clipart/Generative AI", A-0018 r2 DT-M2, A-0020 r1 DT-C4) and an AI statement in the title or description; all keywords must apply (relevance checked in A-0016 r4 §4).
- F-0015 (PS-AGENCY-META-dreamstime, expires 2027-02-12): #1, title and description in English.
- F-0129 (PS-AGENCY-META-dreamstime, expires 2027-05-20): no numeric limit on title, description or keyword count/length is published on the pages checked (scoped negative). The A-0016 r4 values (titles 53–69 characters; 29–32 keywords) are therefore checked against nothing beyond exact equality with A-0016 r4; any length, count or truncation message → STOP.
- F-0130 (PS-AGENCY-META-dreamstime, expires 2027-02-19; 2020 source, UI may have changed): the submission page shows three image category fields; how many are mandatory is not published; Dreamstime AI pre-suggests categories; there are three submission tabs: RF commercial / RF no keywords / Editorial.
- F-0113 (PS-AGENCY-QUOTA-dreamstime, expires 2027-02-19): there may be a weekly submission limit (hedged in source), reset every Sunday and scaled by approval rate; new contributors get the full tier for their first 50 submissions.
- F-0114 (PS-AGENCY-QUOTA-dreamstime, expires 2027-02-19): no base weekly number, no cap on files waiting for review and no AI-specific limit found.
- F-0118 (PS-AGENCY-WITHDRAW-dreamstime, expires 2027-02-19): pending files can be edited or deleted until allocated to a reviewer, after which the edit buttons disappear; manual deletion from Unfinished not found.
- F-0119 (PS-AGENCY-WITHDRAW-dreamstime, expires 2027-02-19), quoted as registered: "Approved files: disable at any time after six months; of recent files 30% may be disabled, 70% stay online six months from approval (C-6); disabled files kept offline 12 months, then auto-deleted; accounts with licences cannot be deleted. Removal is R3 (DC-PS§5.1)".
- F-0014 (PS-AGENCY-SPEC-dreamstime, expires 2027-05-13): JPEG at the highest quality, sRGB, ≥ 3 MP.
  - All 10 files are ≈q100 and 16.78–17.20 MP (A-0015 r1 §3).
  - They have no embedded colour profile and are treated as sRGB per DR-0084. This canary tests that.

backup / export:
- Source side: no change. The files stay in Drive 03-final. Their sha256 values are recorded above and in projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv.
- Agency side: before any write, record in the RUNLOG (read-only):
  - the full contents of the upload area (the 'Uploads' tab, DR-0125), on every grid page: every item's full file name (read as in action 3), its submitted/unsubmitted state, and any size or dimensions the portal shows for it (DR-0107 Q-?4), including the 3 untouched files U1–U3 (DR-0114, applying DR-0113(1));
  - the count shown on the 'Uploads' tab and the number of grid pages;
  - the number of items waiting for review;
  - whether any listed file name already appears among the items waiting for review or online;
  - the approval ratio and the uploads-left value shown on the page (run 1: "100% Your approval ratio", "7000 Uploads left this week"), as quota context (DR-0125; F-0113, F-0114).

expected before (preconditions):
- E1: status APPROVED; approver is the Principal — approval under AM-0017 (Principal's own request + Orchestrator notice of ID and checksum, recorded in the approval DR) or by quoting ID and checksum; approval is less than 72 h old; checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's Dreamstime contributor account. The Operator does not sign in.
- E3: an Orchestrator sha256 record of the 10 source files exists, taken from the Principal's connected 03-final folder after the last manifest change and no more than 72 h before the run; all match (DR-0091 FND-3; DR-0089).
  - All 10 hashes must equal the table above.
  - No record, a record outside that window or any mismatch → STOP.
- E4: no listed file name is already in the account as submitted / waiting for review or online, per DL-PS-2§5.3. The upload area (the 'Uploads' tab) is governed by E9 (DR-0107 Q-?4; DR-0125).
- E5: no quota, upload-limit, review-queue or account warning is shown (F-0113, F-0114). The approval ratio and uploads-left values shown on the page are recorded as quota context (DR-0125); the counters themselves are not warnings. Any limit or warning message → STOP.
- E6: M-0002 and M-0004 are not running at the same time (one agency at a time).
- E7: the Principal's confirmation that the existing Dreamstime portfolio holds no near-duplicates of these 10 images, or is empty (DL-PS-1§5.2), is recorded in the DR that records the approval of this manifest (DR-0102 Q-?4; DR-0091 FND-4 pattern).
  - The Operator reads that DR and cites its ID in the RUNLOG.
  - It stops if the DR or the confirmation is absent.
  - The approvals line keeps its format.
- (E8 is not used in this manifest.)
- E9: before the run, the Principal himself has uploaded the 10 listed files and U1–U3 into the upload area (the 'Uploads' tab of 'Submit files › Uploads' at https://www.dreamstime.com/upload; DR-0125), from Drive 03-final through the website upload (F-0016 T6-21) (DR-0106, DR-0110).
  - Record of the upload: the E9 record DR is DR-0114 (with DR-0111): the Principal uploaded all 13 files of Drive 03-final (the 10 listed files plus U1–U3) to Dreamstime, not submitted. The approval DR cites it. The Operator reads the E9 record DR cited in the approval DR and cites its ID in the RUNLOG; no such DR, or no citation of it in the approval DR → STOP (DR-0109 FND-2 pattern).
  - The Operator checks the portal state in action 3 (read-only): the upload area holds exactly the 10 file names in the file list plus exactly the 3 untouched files U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (13 items), and nothing else, each once; none of the 13 is submitted (DR-0107 Q-?1 B as amended by DR-0114, applying DR-0113(1)).
  - U1–U3 are left untouched (never labelled, selected or submitted) and recorded (DR-0114).
  - File names (DR-0125): the grid truncates names (run 1: "Filename: PS-MAIN-A-.."); a truncated grid name is not a mismatch. Each item's full name is read from its detail/edit panel, opened read-only, or from the page's own full-name display. The panel is closed without saving; the Operator changes, ticks or saves no field. If opening the panel pre-fills fields by itself, the panel is closed without saving; that is not a change by the Operator (DR-0130(5)). Any save prompt → do not save, STOP; any field changed by the Operator → STOP. All grid pages are checked (run 1: 12 per page, 2 pages), moving between them with the grid pager (next/previous page, page numbers), a permitted read-only control; the per-page and 'Show more' / 'Show less' settings are not changed (DR-0130(4)). Any name that cannot be read in full → STOP.
  - Any missing, renamed or duplicate file (among the 10 or U1–U3), or any other file in the upload area → STOP.
  - Size rule (DR-0107 Q-?2 B), for the 10 listed files: record every size and every dimension the portal shows. A shown size matches only if it equals the table's bytes rounded to the shown precision in decimal MB (bytes ÷ 10^6) or in binary MiB (bytes ÷ 2^20). A shown size that does not match, a size shown in any other unit, or any doubt → STOP. Dimensions are recorded only. If the portal shows no size, record "no size shown"; E9 then rests on names and state only. Any size or dimensions shown for U1–U3 are recorded only (they have no table bytes).
  - Reference values (derived from the table bytes; MB / MiB at 1 and 2 decimals): #1 8.7 / 8.3, 8.73 / 8.33; #2 8.0 / 7.7, 8.03 / 7.65; #3 7.9 / 7.6, 7.93 / 7.56; #4 8.0 / 7.6, 7.96 / 7.59; #5 9.2 / 8.8, 9.22 / 8.79; #6 8.1 / 7.7, 8.13 / 7.75; #7 8.2 / 7.9, 8.25 / 7.87; #8 8.0 / 7.6, 7.96 / 7.59; #9 11.4 / 10.9, 11.44 / 10.91; #10 8.3 / 7.9, 8.26 / 7.88. For any other shown precision, apply the rule to the table bytes.
- E10: the Principal's confirmation of the 'RF commercial' licence choice (DR-0102 Q-?1) is recorded in the DR that records the approval of this manifest.
  - The confirmation must be the Principal's own explicit statement choosing 'RF commercial'; his AM-0017 request for the task alone does not count (A1 M3M4-r7 FND-1; DR-0118).
  - The Operator reads that DR and cites its ID in the RUNLOG.
  - It stops if the DR or the confirmation is absent.

names (each name below is matched under the label rule: letter case is ignored and whitespace is collapsed; any other variant, including spelling, words, punctuation or singular/plural → STOP):
- entry and upload area (DR-0125; derived from M-0003 run 1, not a VERIFIED fact): the URL https://www.dreamstime.com/upload; the page heading 'Submit files' and its tab 'Uploads' (each matched on its own under the label rule; the separator between them in the breadcrumb 'Submit files › Uploads' is not matched; a count badge on the 'Uploads' tab (run 1: 13) is not part of the label and is recorded as the tab count, DR-0130(4)). The link "Start uploading" is never clicked;
- grid pager (DR-0130(4)): the grid's next/previous page and page-number controls are permitted read-only controls of the 'Uploads' tab; per-page and 'Show more' / 'Show less' settings are not changed;
- submission tab: 'RF commercial' (F-0130; DR-0102 Q-?1);
- AI category, accepted strings, either one, each matched under the label rule (DR-0102 Q-?2, amending DR-0100(1)):
  - 'Illustrations and Clip Art/AI-generated' (F-0013 #4), or
  - 'Illustrations & Clipart/Generative AI' (F-0116 / F-0130 source wording);
  - parent + child selectors (DR-0103(2)): if the portal shows the category as a parent selector and a child selector, the parent and child that join with '/' to one of the two strings above (matched under the label rule) count as a match (that is, parent 'Illustrations and Clip Art' + child 'AI-generated', or parent 'Illustrations & Clipart' + child 'Generative AI');
  - anything else, or both strings offered at once → STOP.

field rules for every file (brief; DR-0088 Q-?3; DR-0100(1); DR-0102; DL-PS-2§2–§4):
- Submission tab (the licence tabs of F-0130, not the page tabs 'Uploads', 'Under review' etc. of 'Submit files'): if the submission page shows tabs, select the tab whose name matches 'RF commercial' under the label rule. That tab missing, or shown only under a name that does not match under the label rule → STOP. If no tabs are shown, select nothing and record "no tabs shown" in the RUNLOG (DR-0102 Q-?1). 'RF no keywords' is never selected (keywords are entered); 'Editorial' is never selected (DL-PS-2§4.1).
- Fill only these covered fields:
  - title = the A-0016 r4 §3 title, exactly (F-0015 #1, F-0116; no published limit, F-0129);
  - description = the A-0016 r4 §3 description, exactly, ending "AI-generated image." (F-0013 #3, #6; F-0116);
  - keywords = the A-0016 r4 §3 keywords, all of them, in order (29–32 per file; no published count limit, F-0129; all apply, F-0116);
  - first category field = the AI category, i.e. whichever one of the two accepted strings (see "names") the portal offers (F-0013 #4, F-0116, F-0130; DR-0100(1), DR-0102 Q-?2). If the first field is shown as a parent selector and a child selector, select the parent and child that join with '/' to one accepted string under the label rule (DR-0103(2); DR-0119). If the first field is pre-filled with any other category, replace it with the AI category.
- Second and third category fields: they must end empty (DR-0100(1)). Handle them after the first category field, in this order (DR-0103(3), A1 FND-6):
  1. Clear: if Dreamstime has pre-filled field 2 or 3 with suggested categories (F-0130), clear each pre-filled field and record the cleared values in the RUNLOG. If the portal already marks field 2 or 3 as required, or refuses to clear a pre-filled field → STOP.
  2. Then check: with fields 2–3 cleared (or never filled), confirm that both show empty and that the portal shows no required-field message for them and no message that more than one category is required. Any such message, or a field that refills → STOP.
- Model or property release: none, nothing attached (F-0013 #7; A-0014 r1).
- Editorial: not selected (DL-PS-2§4.1).
- Any other field (e.g. exclusivity, extended licences):
  - if it is optional and blank, unticked or unselected, leave it that way and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or if it concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3 B). The submission tab and the category fields are covered above (DR-0100(1), DR-0102) and are the only exceptions.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open https://www.dreamstime.com/upload (the F-0016 T6-21 source; entry per DR-0125) in the signed-in session. Expected: the contributor area, i.e. the page heading 'Submit files' with the tab 'Uploads' ("Submit files › Uploads"). Select or stay on the 'Uploads' tab; that is the upload area (DR-0125).
    - If the public marketing / sign-up page appears instead (e.g. "Sign up and start making money", a "Start uploading" link), reload https://www.dreamstime.com/upload once. If the page is then still not the contributor area 'Submit files' with the tab 'Uploads' → STOP (DR-0125).
    - Never click "Start uploading" (run 1: it led to the buyer home page; DR-0125). Never use the page's drop zone, 'Delete', 'Autofill' or any other control not named in this manifest (P-OPS§4.1). The grid pager (next/previous page, page numbers) is named and permitted as a read-only control; per-page and 'Show more' / 'Show less' settings are not changed (DR-0130(4)).
    - The public sign-up page is not a sign-in prompt; any sign-in form or page → STOP (stop (c)).
    - Transient header (DR-0130(3)): a 'Login' / 'Sign up' header or a sign-in redirect that resolves to the signed-in state by itself within 10 s, with no action by the Operator, is not a sign-in screen; record it. Otherwise (it does not resolve by itself within 10 s), or any sign-in form → STOP (basis: M-0002 run 3 and M-0004 run 1 RUNLOGs). The public marketing / sign-up page of /upload is handled by the one reload above (DR-0125); the 10 s test applies to the page reached (after that reload, if it was used).
    - Record in the RUNLOG each URL reached, whether the sign-up page appeared and whether the reload was used, any transient 'Login' / 'Sign up' header or sign-in redirect that resolved by itself (DR-0130(3)), the tabs shown, the 'Uploads' tab count, the number of grid pages, and the approval ratio and uploads-left values (DR-0125).
    - The Operator never searches (DR-0089 FND-1). The Operator uploads nothing and selects no file (DR-0106, DR-0110). Any required label shown in a language other than English or not matching as named under the label rule → STOP; the Operator does not change the site language ("portal language"; DR-0114).   reversible: yes (read-only; one page reload)
 2. Preflight: check E2, E3, E4, E5, E6, E7, E9 and E10 (E8 is not used), and record the backup/export state (including the full contents of the upload area with U1–U3).
    - E3: the Orchestrator sha256 record exists, lies within the E3 window and all 10 hashes match the table (A1 r6 (M-0002) FND-1; DR-0109).
    - E7: the approval DR with the near-duplicate / empty-portfolio confirmation exists; cite its ID.
    - E9: the E9 record DR cited in the approval DR exists; cite its ID. The portal side of E9 is checked in action 3.
    - E10: the approval DR records the Principal's own explicit 'RF commercial' confirmation (see E10); cite its ID.
    Any precondition not met → STOP.   reversible: yes (read-only)
 3. E9 check (read-only; DR-0106, DR-0107 Q-?1 B, Q-?2 B, DR-0114, DR-0125):
    - check every grid page of the 'Uploads' tab (run 1: 12 per page, 2 pages), using the grid pager (next/previous page, page numbers) as a read-only control; per-page and 'Show more' / 'Show less' settings are not changed (DR-0130(4)); read each item's full file name from its detail/edit panel, opened read-only and closed without saving, or from the page's own full-name display; a truncated grid name is not a mismatch; fields that the panel pre-fills by itself on opening are not a change by the Operator: close the panel without saving (DR-0130(5)); a name that cannot be read in full, any save prompt (do not save) or any field changed by the Operator → STOP (DR-0125; DR-0130(5));
    - the upload area (the 'Uploads' tab, DR-0125) holds exactly the 10 file names in the file list plus exactly U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg and U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (13 items) and nothing else, each once, none submitted (DR-0114);
    - record U1–U3 (name, state, any size or dimensions shown); they are left untouched;
    - record every size and dimension shown; each shown size of the 10 listed files meets the E9 size rule (no size shown → record "no size shown").
    Any missing, renamed, duplicate or other file (i.e. not among those 13), a submitted item, a non-matching size or any doubt → STOP (DR-0114).   reversible: yes (read-only)
    Canary, files # 1–2:
 4. For each of files # 1–2: select the 'RF commercial' tab if tabs are shown, then enter the fields under "field rules" from A-0016 r4 §3 (rows #6 and #10), set the first category field to the AI category, then clear and check fields 2–3 in the order under "field rules" (DR-0100(1), DR-0102, DR-0103(2)–(3)). Any required label (tab, category, field name, control) not shown in English or not matching as named under the label rule → STOP; no translation (DR-0114; DR-0119). U1–U3 are not labelled.   reversible: yes (editable before submission, F-0118)
 5. Pre-submit check for each of files # 1–2:
    - the submission tab matches 'RF commercial' under the label rule, or "no tabs shown" is recorded;
    - the title equals the A-0016 r4 title exactly (#1 "Surreal orange half with a kiwi interior on a teal background"; #2 "White model house with a solar panel on a wooden desk");
    - the description equals A-0016 r4 exactly, including the ending "AI-generated image.";
    - the full keyword list equals A-0016 r4, keyword by keyword and in the same order (#1: 31 keywords from "surreal" to "summer"; #2: 30 keywords from "solar panel" to "concept");
    - the first category field shows one of the two accepted AI-category strings, matched under the label rule (or a parent + child pair that joins with '/' to one of them, DR-0103(2); DR-0119); fields 2 and 3 are empty;
    - no release is attached and the file is not editorial.
    Record the fields in the RUNLOG. Any mismatch → STOP.   reversible: yes (read-only)
 6. Selection guard (DR-0107 Q-?3 A): in the guards (actions 6, 7, 11, 12) and stop (s), "selected" means included for submission (the portal's include/submit selection). In the upload area, select only files # 1–2 (PS-MAIN-A-1014_sur-s02-vv1-i1.jpg, PS-MAIN-A-1020_home-s06-vv1-i1.jpg). Confirm that exactly 2 items are selected and that their names are exactly these two; confirm that none of U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg is selected (DR-0114). The portal cannot submit a selection (only all items), any of U1–U3 selected, or any other count or name → STOP.   reversible: yes (selection only; nothing is submitted)
 7. Immediately before submitting, confirm again that exactly the 2 items of action 6, with those names, are selected and that none of U1–U3 is selected; then submit them for review using the portal's explicit submit-for-review control (RS-PS-08§2.2). If no explicit submit-for-review control is shown, any of U1–U3 is selected, or any other count or name is selected → STOP (DR-0089 FND-4; DR-0091; DR-0107 Q-?3 A; DR-0114).   IRREVERSIBLE: after submission, removal is not within this manifest. The F-0118 edit/delete window before reviewer allocation is not timed and is not relied on; disabling approved files follows F-0119 (quoted under "facts relied on"); any removal is R3 and needs its own manifest (DC-PS§5.1).
 8. Canary verification (every filled field, post-submit): files # 1–2 have left the upload area and show as submitted / waiting for review. Open each one and check that, as entered and as in action 5:
    - the title;
    - the description, including "AI-generated image.";
    - the full keyword list, keyword by keyword and in order;
    - the first category field (the accepted AI-category string, or parent + child pair, selected in action 4) and fields 2–3 empty;
    - the 'RF commercial' tab or licence type, where the portal displays it;
    - no release, not editorial.
    Also check, on every grid page of the 'Uploads' tab and reading full names as in action 3 (DR-0125), that files # 3–10 are still in the upload area, unsubmitted, and that U1–U3 are still in the upload area, unsubmitted and untouched (recorded; DR-0114).
    A field that cannot be displayed after submission is recorded as "not displayed" in the RUNLOG; a displayed value that differs → STOP. Continue only if both files pass and no warning appears; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 9. Enter the fields for files # 3–10 as in action 4 (A-0016 r4 §3 rows #3, #7, #9, #2, #11, #13, #1, #5), including the tab and the category rules. Any required label not shown in English or not matching as named under the label rule → STOP (DR-0114; DR-0119). U1–U3 are not labelled.   reversible: yes (editable before submission)
10. Pre-submit check for files # 3–10, as in action 5: tab, title, description, the full keyword list and its order, first category field, fields 2–3 empty, no release, not editorial.
    - Keyword counts with first and last keyword: #3 32 ("graduation cap" … "still life"), #4 31 ("pear" … "fall"), #5 30 ("lettuce" … "square"), #6 32 ("peonies" … "vertical"), #7 29 ("light bulb" … "home lighting"), #8 30 ("bokeh" … "banner"), #9 29 ("ranunculus" … "botanical"), #10 29 ("tassel" … "still life").   reversible: yes (read-only)
11. Selection guard as in action 6, for files # 3–10: select only these 8 files; confirm that exactly 8 items are selected and that their names are exactly the 8 file names # 3–10 in the file list; confirm that none of U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg is selected (DR-0114). The portal cannot submit a selection, any of U1–U3 selected, or any other count or name → STOP.   reversible: yes (selection only; nothing is submitted)
12. As in action 7: immediately before submitting, confirm again exactly the 8 items of action 11 with those names and that none of U1–U3 is selected; then submit them using the explicit submit-for-review control. If no such control is shown, any of U1–U3 is selected, or any other count or name is selected → STOP.   IRREVERSIBLE (as in action 7)
13. Post-verify: all 10 files show as submitted / waiting for review; none of them remains in the upload area; reading full names as in action 3 on every grid page (DR-0125), the upload area holds exactly U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg afterwards, unsubmitted and untouched (DR-0114); record them; the counts reconcile with the backup/export record (waiting for review +10; upload area −10, i.e. 13 → 3, since it held these 10 plus U1–U3 at action 3). Check every filled field of files # 3–10 as in action 8. Record the approval ratio and uploads-left values again (DR-0125). Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: all 10 files are already in the upload area (E9, the Principal's upload; U1–U3 also there, untouched, DR-0114); the first 2 files (# 1–2) are labelled, checked, selected, submitted and verified in actions 4–8 · verify: action 8 · then one batch of 8 (# 3–10) in actions 9–12. This is all inside the DL-PS-2§3.2 canary of 10 files for this agency. The rest of the pilot waits for review results.
pacing / quotas:
- 10 files in one session on one day, below the profile R3 threshold of 50 per agency per day.
- F-0113 (hedged in source: there "may be" a weekly submission limit) scales any weekly limit by approval rate and gives new contributors the full tier for their first 50 submissions. No base weekly number, review-queue cap or AI-specific limit was found (F-0114).
  - Derived, not a VERIFIED statement: these 10 files would be among the account's first 50 submissions, so the approval-rate scaling of F-0113 should not yet reduce the tier. F-0113 grants no number of files; whether 10 files fit inside any weekly limit is not published (F-0114).
- Any limit, quota, weekly-limit, review-queue or account message → STOP (DR-0088 Q-?1; L5§4.3).
- No other account is used (DL-PS-2§3.3).

expected after / verification:
- 10 new items submitted / waiting for review, each named as in the table and each showing:
  - the A-0016 r4 title;
  - the A-0016 r4 description ending "AI-generated image.";
  - the full keyword list, in order;
  - one accepted AI-category string (or a parent + child pair joining with '/' to it, DR-0103(2)) in the first category field, fields 2–3 empty;
  - the 'RF commercial' tab or licence type, where displayed;
  - no release, not editorial.
- 0 items from this manifest left in the upload area. The upload area holds exactly U1–U3, unsubmitted and untouched (DR-0114).
- No warnings.
- The RUNLOG records: the URLs reached in action 1, whether the public sign-up page appeared and whether the one reload was used (DR-0125); any transient 'Login' / 'Sign up' header or sign-in redirect that resolved by itself within 10 s (DR-0130(3)); the 'Uploads' tab count and the number of grid pages; how each full file name was read (detail/edit panel or full-name display; DR-0125); the approval ratio and uploads-left values before and after the run (DR-0125); the E7 approval DR ID; the E9 record DR ID; the E10 approval DR ID (A1 M3M4-r7 FND-2); the full upload-area contents (including U1–U3) and every size and dimension shown at action 3 (or "no size shown"); U1–U3 as recorded at actions 3, 8 and 13; any required label found not in English or not matching as named under the label rule (DR-0114; DR-0119); the selected names and counts confirmed in actions 6, 7, 11 and 12; which AI-category string was offered, and whether as a single value or as parent + child; whether tabs were shown; any category suggestions cleared from fields 2–3; every optional field left blank; every field "not displayed" after submission; any message about colour profile, C2PA or metadata.

rollback plan:
- Before actions 7 and 12: the files stay in the upload area, unsubmitted (not public). The Operator does not delete them and never uses the page's 'Delete' control; manual deletion from Unfinished was not found (F-0118), and no deletion is done under this manifest. Report the state to ORCH-PS-MAIN (DR-0106; DR-0107 Q-?4).
- After submission: IRREVERSIBLE for this manifest. The F-0118 window (edit or delete until a reviewer is allocated) is not relied on, because its timing is not controlled. Disabling approved files follows F-0119 as registered ("disable at any time after six months; of recent files 30% may be disabled, 70% stay online six months from approval"). Report the state to ORCH-PS-MAIN. Any withdrawal or disabling is R3 and needs its own manifest and gate (DC-PS§5.1).
- The source files are never touched.
- U1–U3 are never touched: they stay in the upload area, unsubmitted, in every outcome (DR-0114).

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, people, quota, weekly limit, upload limit, review queue, account standing, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt (any sign-in form or page; a 'Login' / 'Sign up' header or sign-in redirect that does not resolve to the signed-in state by itself within 10 s with no action; one that does is not a sign-in prompt and is recorded, DR-0130(3); the public marketing / sign-up rendering of /upload is handled by action 1: one reload, then stop (k); DR-0125);
- (d) an uncovered form field that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3), other than the tab and category fields covered by DR-0100(1) and DR-0102;
- (e) a file count that is not exactly the one stated (13 present in the upload area before labelling: the 10 listed files plus U1–U3; 2 then 8 submitted; 3 (U1–U3) left after post-verify);
- (f) at the E9 check (action 3) or later: a missing, renamed or duplicate file (among the 10 or U1–U3), any other file in the upload area, a listed file or U1–U3 already submitted, or a shown size of a listed file that does not meet the E9 size rule (or is shown in another unit);
- (g) E3 not met (no sha256 record within the E3 window, or any mismatch);
- (h) a file name already in the account as submitted / waiting for review or online (E4);
- (i) a file is renamed, or a rename is requested;
- (j) E9 not met (the upload area does not hold exactly the 10 listed file names plus U1–U3 and nothing else, unsubmitted, uploaded by the Principal before the run; or the E9 record DR cited in the approval DR is absent);
- (k) https://www.dreamstime.com/upload is not reachable at that URL, redirects to an unrelated page (other than a sign-in redirect that resolves to the signed-in state by itself within 10 s, DR-0130(3)), or, after the one reload allowed in action 1, still does not show the contributor area 'Submit files' with the tab 'Uploads'; or "Start uploading" would be clicked. The Operator never searches (DR-0089; DR-0125);
- (l) neither accepted AI-category string is offered (as a single value, or as a parent + child pair joining with '/' to it), only a variant that does not match under the label rule is offered, or both are offered at once (DR-0102 Q-?2; DR-0103(2));
- (m) the portal requires more than one category, marks field 2 or 3 as required, or a pre-filled category in fields 2–3 cannot be cleared or refills (DR-0100(1); DR-0103(3));
- (n) tabs are shown but none matches 'RF commercial' under the label rule (DR-0102 Q-?1);
- (o) the description field is missing, or truncates the AI statement; any field truncates or rejects the A-0016 r4 value (F-0129);
- (p) no explicit submit-for-review control is shown (actions 7, 12);
- (q) E7 not met (no approval DR with the near-duplicate / empty-portfolio confirmation);
- (r) any doubt;
- (s) the selection guard fails (actions 6, 7, 11, 12): the portal cannot submit a selection, or the selected items are not exactly 2 (then 8) with the listed names, or any of U1–U3 is selected (DR-0107 Q-?3 A; DR-0114);
- (t) any of U1–U3 would be labelled, selected or submitted, or is missing, renamed or submitted at actions 3, 8 or 13 (DR-0114, applying DR-0113(1));
- (u) a required label (tab, category, licence, field name, control) is shown in a language other than English or does not match as named under the label rule; there is no translation mapping and the Operator does not change the site language (see "portal language"; DR-0114);
- (v) a file name in the upload area cannot be read in full (from its detail/edit panel or the page's own full-name display) on any grid page, not every grid page could be checked, or reading a name would need a field change, tick or save by the Operator, or a save prompt appears (do not save) (DR-0125; DR-0130(5); fields the detail panel pre-fills by itself on opening are not a change by the Operator: close the panel without saving).

checksum: sha256:1fbbe90840fba8c6a411f46d6556c67a4cb8c1ad3d902b9a9afd32a89794d8a0
approvals: APPROVED Principal 2026-11-22T08:40Z (AM-0017 notice; DR-0134; E10 DR-0120)
=== END MANIFEST ===
