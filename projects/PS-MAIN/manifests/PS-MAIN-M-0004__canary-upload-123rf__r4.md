=== MANIFEST PS-MAIN-M-0004 r4 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → fix directions DR-0089; A1 audit PS-MAIN-T-0020 r2 (PASS-WITH-MINORS; FND-1 123RF entry route) → DR-0091; A1 audit PS-MAIN-T-0020 r4 (PASS-WITH-MINORS; fixes adopted from M-0002 r4/r5); DR-0096 (quota and withdrawal facts registered); DR-0099 (metadata-limit facts registered; DR-0088 preconditions met); DR-0100 (M-0003/M-0004 r3 rulings: entry route, License Type, keywords, description); DR-0102 (ANSWERS to the r3 QBATCH: title field, near-duplicate confirmation); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r3 (PASS-WITH-MINORS) → DR-0103; A1 audit PS-MAIN-T-0020 r5 (M-0002 r5, PASS-WITH-MINORS); DR-0101 (A-0016 r4 accepted; M-0002 r5 review plan); DR-0103 (fixes to r3 before A2: (1) 123RF entry route, amending DR-0100(2); (3) FND-7, FND-10); metadata PS-MAIN-A-0016 r4 §3 (titles, descriptions, keywords; unchanged since r2); package PS-MAIN-A-0017 r6 (lists this r4; DR-0103(4)); DR-0076, DR-0083, DR-0084, DR-0085, DR-0087; F-0018, F-0019, F-0020, F-0021, F-0076, F-0120, F-0121, F-0123, F-0124, F-0131, F-0132
status: DRAFT (r4 supersedes r1–r3 on approval; r1–r3 must not be approved). The r2 blocking precondition (E0) is cleared: the 123RF quota statements (F-0120, F-0121) and metadata-limit statements (F-0131, F-0132) are VERIFIED (DR-0096, DR-0099).

project / target / environment: PS-MAIN / 123RF contributor web upload form (reached from https://www.123rf.com/ → the account menu opened via the username → the item labelled exactly 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe) → 'Upload Content' → select 'Photos / Illustrations'; DR-0103(1)) / production: the Principal's own Chrome on his Mac, his signed-in 123RF contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token, code or ID document (L5§6.1–6.2).
risk basis:
- Risk is deliberately raised to R3 under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing on first submissions to a new account), per DR-0088 Q-?2. Under DC-PS§5.1 a 10-file canary would otherwise be R2, since it is below the profile threshold of 50 files per agency per day.
- Account approval: these 10 images may also be the account-approval set. F-0076 #4 (restated in F-0120): a contributor is approved once a valid ID is uploaded and the initial 10 images pass. A weak result could therefore delay or deny the account itself, not just reject single files. This is part of the K§6.1 basis.
- Licence: License Type 'Commercial' for every file (F-0132; DR-0100(2)).
- Approval: the Principal quotes the manifest ID and checksum (L5§3.3).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to 123RF for review. The run tests:
- acceptance and review time;
- whether files with no embedded colour profile (treated as sRGB) and files carrying C2PA content credentials pass (DR-0084);
- whether the account gets approved (F-0076 #4).
Every file goes in the category "AI Generated Images" with License Type 'Commercial', with no people, no property and not editorial. The canary inside this manifest is 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084).
  - Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>"
  - Drive 03-final folder ID: 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze
- Metadata: PS-MAIN-A-0016 r4 §3, using the row for each asset ID (title, description, keywords). Titles, descriptions and keywords are identical to A-0016 r2 (A-0016 r4 §0). The Adobe Stock categories in A-0016 r4 §3A are NOT used for 123RF. No CSV (DR-0085 Q-?1).
- PASS records:
  - curation: PS-MAIN-A-0014 r1 + PS-MAIN-T-0016 A1 audit + DR-0083 (AM-0015);
  - file prep: PS-MAIN-A-0015 r1 + PS-MAIN-T-0018 A1 audit + DR-0087 (AM-0016);
  - metadata (titles, descriptions, keywords): PS-MAIN-A-0016 r2 + PS-MAIN-T-0019 A1 audit + DR-0087 (AM-0016), unchanged in A-0016 r3 and r4 (A-0016 r4 accepted, DR-0101).
- Package listing: PS-MAIN-A-0017 r6, which lists this r4, its checksum and the current entry route (DR-0103(4)).

file list (upload order = curation rank; # 1–2 = canary). PASS: C = curation (A-0014 r1 row, verdict, rank), T = technical (A-0015 r1 §3 row), M = metadata (A-0016 r4 §3 row; same row, title, description and keywords as r2).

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

facts relied on (all VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; statements in PS-MAIN-A-0001 r2 'facts for register', PS-MAIN-A-0008 r2, PS-MAIN-A-0018 r2 and PS-MAIN-A-0020 r1):
- F-0021 (PS-AGENCY-UPLOAD-123rf, expires 2027-05-13): use the web form for fewer than 10 files and FTP for large batches. Source: https://blog.123rf.com/how-to-upload-photos-or-illustrations.
  - RF-4e says the web form is "best for <10 files"; that is advice, not a limit.
  - DR-0085 Q-?1 and DR-0089 set the web form for this 10-file canary. Each upload round (2, then 8) stays under 10.
  - Entry route (DR-0103(1), amending DR-0100(2) per the F-0021 source page as live-read by A1): signed in at https://www.123rf.com/ → the account menu opened via the username → the item labelled exactly 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe) → 'Upload Content' → select 'Photos / Illustrations'; anything else → STOP. No VERIFIED statement gives the form's own URL.
- F-0076 (PS-AGENCY-ELIG-123rf-UA, expires 2027-02-13), sources https://www.blog.123rf.com/get-started-as-a-123rf-contributor and https://www.123rf.com/submit/photographersfaq.php:
  - #1: the contributor must be over 18 (the Principal);
  - #4: the account is approved once a valid ID is uploaded and the initial 10 images pass. This drives preflight action 2b and the risk basis.
- F-0120 (PS-AGENCY-QUOTA-123rf, expires 2027-02-19; undated source): no limit on the number of images submitted; new contributors are approved after ID and passing the initial 10 images.
- F-0121 (PS-AGENCY-QUOTA-123rf, expires 2027-02-19): no review-queue limit or pending cap found on the four pages checked.
- F-0131 (PS-AGENCY-META-123rf, expires 2027-05-20): all image submissions need at least 7 keywords per image; no maximum is published (30–50 'ideal'); images without a description and/or keywords are not reviewed; no title field or character limits were found on the pages checked.
- F-0132 (PS-AGENCY-META-123rf, expires 2027-02-19): commercial-licence (RF) submissions select License Type 'Commercial'; editorial submissions use 'Editorial' (not used here).
- F-0123 (PS-AGENCY-META-123rf, expires 2027-02-19): description and keywords in English.
- F-0124 (PS-AGENCY-WITHDRAW-123rf, expires 2027-02-19): keywords are editable only while pending; portfolio removal is via the Upload History checkbox (FAQ) or the Manage Content bin (2022 blog; path disputed 2026, C-8); rejected files stay until deleted; deletion of Pending/Draft items was not found; removal is R3 (DC-PS§5.1).
- F-0018 (PS-AGENCY-AI-123rf, expires 2027-02-12):
  - #2: AI content goes only in the "AI Generated Images" category.
  - #3: the generation tool must grant the right to license. Covered by F-0042, DR-0017 and DR-0052.
  - #4: no watermarks, nudity or anatomy errors (A-0014 r1).
  - #5: near-duplicates count as spam. These are 10 different shots; the existing portfolio is covered by E7.
  - #6: releases are needed only for identifiable people, brands or property. None are present.
  - #7: no company or product names, brands, dates or trademarked designs (A-0014 r1; A-0016 r4 §2).
- F-0019 (PS-AGENCY-META-123rf, expires 2027-02-12): #1, no real places, property, people or brands in tags. #2, no copyrighted keywords or camera brand.
- F-0020 (PS-AGENCY-SPEC-123rf, expires 2027-05-13): AI images ≥ 6 MP; photos must be JPEG, ≥ 80% quality, ≥ 6 MP, ≤ 30 MB.
  - All 10 files are 16.78–17.20 MP, ≈q100 and 7.93–11.44 MB (A-0015 r1 §3).
  - None has an embedded colour profile; DR-0084 treats them as sRGB. This canary tests that.
- Still NOT VERIFIED and not relied on:
  - any AI checkbox in the web form. If one appears, the Operator stops (field rules).
  - the 123RF contributor agreement terms (F-0056, F-0060, F-0064; DR-0099 A1 FND-7). Any agreement prompt is a stop.

backup / export:
- Source side: no change. The files stay in Drive 03-final; their sha256 values are recorded above and in projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv.
- Agency side: before any write, record in the RUNLOG (read-only):
  - the number of items in the upload / pending area and in the submitted / pending-review list;
  - whether any listed file name already appears;
  - the account's approval / ID state as the portal displays it (action 2b).

expected before (preconditions):
- E1: status is APPROVED, the approver is the Principal (by ID and checksum), the approval is less than 72 h old, and the checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's 123RF contributor account. The Operator does not sign in.
- E3: an Orchestrator sha256 record of the 10 source files exists, taken from the Principal's connected 03-final folder after the last manifest change and no more than 72 h before the run; all match (DR-0091 FND-3; DR-0089).
  - All 10 hashes must equal the table above.
  - No record, a record outside that window or any mismatch → STOP.
- E4: no listed file name is already in the account (DL-PS-2§5.3).
- E5: no quota, upload-limit, review-queue or account warning is shown (F-0120, F-0121).
- E6: M-0002 and M-0003 are not running at the same time (one agency at a time).
- E7: the Principal's confirmation that the existing 123RF portfolio holds no near-duplicates of these 10 images, or is empty (DL-PS-1§5.2; F-0018 #5), is recorded in the DR that records the approval of this manifest (DR-0102 Q-?4; DR-0091 FND-4 pattern).
  - The Operator reads that DR and cites its ID in the RUNLOG.
  - It stops if the DR or the confirmation is absent.
  - The approvals line keeps its format.
- E8: the portal shows no notice that an ID upload is pending or required, or that the account cannot submit (action 2b; F-0076 #4).

names (all names in this manifest are exact and case-sensitive; any variant, including spacing, punctuation or case → STOP):
- category: "AI Generated Images" (F-0018 #2);
- License Type: 'Commercial' (F-0132; DR-0100(2));
- navigation (DR-0103(1), amending DR-0100(2)), in this order:
  1. the account menu, opened via the username;
  2. the item labelled exactly 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe, typographic ’ or straight '; the only tolerated variant in this manifest);
  3. 'Upload Content';
  4. select 'Photos / Illustrations';
  - anything else, including a missing control or a different label → STOP.

field rules for every file (brief; DR-0088 Q-?3; DR-0100(2); DR-0102 Q-?3; DL-PS-2§2–§4):
- Fill only these covered fields:
  - title: if the form shows a title field, enter the A-0016 r4 §3 title exactly, and check it before and after submit. If no title field is shown, enter nothing and record "no title field" in the RUNLOG; this is not a stop (F-0131; DR-0102 Q-?3);
  - description = the A-0016 r4 §3 description, exactly. It is required: images without a description are not reviewed (F-0131; DR-0100(2)). English (F-0123). No description field → STOP;
  - keywords = the A-0016 r4 §3 keywords: all of them, in order, 29–32 per file. This meets the minimum of 7 (F-0131; DR-0100(2)); no maximum is published (F-0131). English (F-0123); no real places, brands or copyrighted terms (F-0019 #1, #2);
  - License Type = 'Commercial' (F-0132; DR-0100(2)). License Type field not shown, or 'Commercial' not offered exactly → STOP;
  - category = "AI Generated Images" (F-0018 #2). Not offered exactly → STOP.
- Model or property release: none, nothing attached (F-0018 #6).
- Editorial: not selected; License Type is never 'Editorial' (DL-PS-2§4.1; F-0132 scope note).
- Any other field (for example an AI checkbox, exclusivity, other licence options, an agreement tick):
  - leave it as it is if it is optional and blank, unticked or unselected, and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or if it concerns AI, exclusivity, editorial, releases, licence type, price or the contributor agreement (DR-0088 Q-?3 B). License Type is covered above (DR-0100(2)) and is the only licence exception.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open https://www.123rf.com/ in the Principal's signed-in session. Then, as stated on the F-0021 source page (DR-0103(1)): open the account menu via the username → click the item labelled 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe) → click 'Upload Content' → select 'Photos / Illustrations'. Record each resulting URL and the exact dashboard label shown in the RUNLOG.
    - The page shows the session as not signed in, or any of these controls is absent or labelled otherwise → STOP. Anything else → STOP. The Operator does not sign in and never searches (DR-0089 FND-1; DR-0103(1)).   reversible: yes (read-only)
 2. Preflight: check E2–E7, and record the backup/export counts.   reversible: yes (read-only)
 2b. Read-only preflight of the account's approval / ID state, as displayed on the upload form or the Contributor Dashboard (either label under "names") (F-0076 #4). Record it in the RUNLOG.
    - The portal says an ID upload is pending or required, or that the account cannot yet submit → STOP. The Operator never handles ID documents.   reversible: yes (read-only)
    Canary, files # 1–2:
 3. Upload files # 1–2 from the 03-final path with the web form (F-0021).
    - Exactly 2 new items must appear, with names and byte sizes matching the table.   reversible: yes. Before submission, delete them with the portal's own delete control if one is shown. If none is shown, leave them unsubmitted (not public) and report (DR-0089; F-0124: Pending/Draft deletion not found).
 4. For each of files # 1–2, enter the fields under "field rules" from A-0016 r4 §3 (rows #6 and #10): title (if a title field is shown), description, keywords, License Type 'Commercial', category "AI Generated Images".   reversible: yes (editable before submission; keywords editable while pending, F-0124)
 5. Pre-submit check, for each of files # 1–2:
    - the title equals A-0016 r4 exactly (#1 "Surreal orange half with a kiwi interior on a teal background"; #2 "White model house with a solar panel on a wooden desk"), or "no title field" is recorded;
    - the description equals A-0016 r4 exactly;
    - the full keyword list equals A-0016 r4, keyword by keyword and in the same order (#1: 31 keywords from "surreal" to "summer"; #2: 30 keywords from "solar panel" to "concept");
    - License Type is exactly 'Commercial';
    - the category is exactly "AI Generated Images";
    - no release is attached and the file is not editorial.
    Record the fields in the RUNLOG. Any mismatch → STOP.   reversible: yes (read-only)
 6. Submit files # 1–2 for review with the portal's explicit submit-for-review control (RS-PS-08§2.2). If no explicit submit-for-review control is shown → STOP (DR-0089 FND-4; DR-0091).   IRREVERSIBLE: no withdrawal from review is in VERIFIED facts; portfolio removal (F-0124) is R3 and needs its own manifest (DC-PS§5.1).
 7. Canary verification (every filled field, post-submit): files # 1–2 show as submitted / pending review. Open each one and check that, as entered and as in action 5:
    - the title (if a title field was shown);
    - the description;
    - the full keyword list, keyword by keyword and in order;
    - License Type 'Commercial';
    - the category "AI Generated Images";
    - no release, not editorial.
    A field that cannot be displayed after submission is recorded as "not displayed" in the RUNLOG; a displayed value that differs → STOP. Continue only if both pass and there is no warning; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 8. Upload files # 3–10 as in action 3. Exactly 8 new items must appear, with matching names and byte sizes.   reversible: yes (as in action 3)
 9. Enter the fields for files # 3–10 as in action 4 (A-0016 r4 §3 rows #3, #7, #9, #2, #11, #13, #1, #5).   reversible: yes (editable before submission)
10. Pre-submit check for files # 3–10 as in action 5: title (if shown), description, the full keyword list and its order, License Type, category, no release, not editorial.
    - Keyword counts with first and last keyword: #3 32 ("graduation cap" … "still life"), #4 31 ("pear" … "fall"), #5 30 ("lettuce" … "square"), #6 32 ("peonies" … "vertical"), #7 29 ("light bulb" … "home lighting"), #8 30 ("bokeh" … "banner"), #9 29 ("ranunculus" … "botanical"), #10 29 ("tassel" … "still life"). All ≥ 7 (F-0131).   reversible: yes (read-only)
11. Submit files # 3–10 with the explicit submit-for-review control. No such control shown → STOP.   IRREVERSIBLE (as in action 6)
12. Post-verify: all 10 files show as submitted / pending review, none is left in the upload area, and the counts reconcile with the backup/export record (+10). Check every filled field of files # 3–10 as in action 7. Record any change in the account approval state. Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: first 2 files (# 1–2), uploaded, labelled, submitted and verified in actions 3–7 · verify: action 7 · then one batch of 8 (# 3–10). This is inside the DL-PS-2§3.2 canary of 10 files for this agency, and it is also the F-0076 #4 initial set. The rest of the pilot waits for the review results.
pacing / quotas:
- 10 files in one session on one day, which is below the profile R3 threshold of 50 per agency per day.
- 123RF publishes no limit on the number of images submitted (F-0120, undated source) and no review-queue or pending cap was found (F-0121). The web form is used in rounds of 2 and 8, each under 10 (F-0021).
- Any limit, quota, review-queue or account message → STOP (DR-0088 Q-?1; L5§4.3).
- No other account is used (DL-PS-2§3.3).

expected after / verification:
- 10 new items show as submitted / pending review, each named as in the table and each showing:
  - the A-0016 r4 title (if a title field exists) and the A-0016 r4 description;
  - the full keyword list, in order;
  - License Type 'Commercial';
  - the category "AI Generated Images";
  - no release, and not editorial.
- 0 items are left in the upload area, and there are no warnings.
- The RUNLOG records:
  - the URLs reached in action 1;
  - the E7 approval DR ID;
  - the approval / ID state before and after the run;
  - whether a title field was shown;
  - every optional field left blank;
  - every field "not displayed" after submission;
  - any message about colour profile, C2PA or metadata.

rollback plan:
- Before actions 6 and 11: delete unsubmitted uploads with the portal's delete control if one is shown. Otherwise leave them unsubmitted and report (DR-0089; F-0124: Pending/Draft deletion not found).
- After submission: IRREVERSIBLE for this manifest; no withdrawal from review is in VERIFIED facts. Later portfolio removal is via the routes in F-0124 (Upload History checkbox or Manage Content bin; path disputed), is R3 and needs its own manifest and gate (DC-PS§5.1). Report the state to ORCH-PS-MAIN.
- The source files are never touched.

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, upload limit, review queue, account standing, agreement, ID verification, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a field outside the field rules that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type, price or the contributor agreement (DR-0088 Q-?3), other than License Type 'Commercial' (DR-0100(2));
- (e) a file count other than the one stated (2, 8, 10 total);
- (f) a missing file, or a name or byte size that does not match, at or after upload;
- (g) E3 not met (no sha256 record within the E3 window, or any mismatch);
- (h) a file name already in the account (E4);
- (i) a file is renamed, or a rename is requested;
- (j) the web form cannot be operated from the Chrome connector, or it refuses a batch of 8 and points to FTP;
- (k) https://www.123rf.com/ is not reachable, redirects to an unrelated page, shows the session as not signed in, or any step of the route under "names" (account menu via the username, 'Contributor Dashboard' / 'Contributor’s Dashboard' / "Contributor's Dashboard", 'Upload Content', 'Photos / Illustrations') is absent or labelled otherwise. The Operator never searches (DR-0089; DR-0103(1));
- (l) E8 not met: ID pending or required, or the account cannot submit;
- (m) the category "AI Generated Images" is not offered exactly;
- (n) the License Type field is not shown, or 'Commercial' is not offered exactly (F-0132);
- (o) the description field is missing, or any field truncates or rejects the A-0016 r4 value;
- (p) no explicit submit-for-review control is shown;
- (q) E7 not met (no approval DR with the near-duplicate / empty-portfolio confirmation);
- (r) any doubt.

checksum: sha256:016e9150408b6ca08c01eac3408850b645e3db72bf336be4f4bc97160f9d05a2
approvals: DRAFT — awaiting Principal
=== END MANIFEST ===
