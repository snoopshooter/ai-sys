=== MANIFEST PS-MAIN-M-0004 r2 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → fix directions DR-0089; package PS-MAIN-A-0017 r2; DR-0076, DR-0083, DR-0084, DR-0085, DR-0087; F-0018, F-0019, F-0020, F-0021, F-0076; research task PS-MAIN-T-0021
status: DRAFT. r2 supersedes r1 on approval; r1 must not be approved.

BLOCKING PRECONDITION (DR-0088 Q-?1; DC-PS§3.3): this manifest is NOT APPROVABLE until 123RF's upload-quota and metadata-limit statements are VERIFIED in registers/FACTS.md (research task PS-MAIN-T-0021). There are no such statements yet (A-0001 r2 gap G3). Once they are VERIFIED:
- revise this manifest so the "pacing / quotas" line and the title, description and keyword checks cite them;
- recompute the checksum;
- then submit it for approval.

project / target / environment: PS-MAIN / 123RF contributor web upload form / production: the Principal's own Chrome on his Mac, his signed-in 123RF contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token, code or ID document (L5§6.1–6.2).
risk basis:
- Risk is deliberately raised to R3 under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing on first submissions to a new account), per DR-0088 Q-?2. Under DC-PS§5.1 a 10-file canary would otherwise be R2, since it is below the profile threshold of 50 files per agency per day.
- Account approval: these 10 images may also be the account-approval set. F-0076 #4: a contributor is approved once a valid ID is uploaded and the initial 10 images pass. A weak result could therefore delay or deny the account itself, not just reject single files. This is part of the K§6.1 basis.
- Approval: the Principal quotes the manifest ID and checksum (L5§3.3).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to 123RF for review. The run tests:
- acceptance and review time;
- whether files with no embedded colour profile (treated as sRGB) and files carrying C2PA content credentials pass (DR-0084);
- whether the account gets approved (F-0076 #4).
Every file goes in the category "AI Generated Images", with no people, no property and not editorial. The canary inside this manifest is 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084).
  - Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>"
  - Drive 03-final folder ID: 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze
- Metadata: PS-MAIN-A-0016 r2 §3, using the row for each asset ID (title, description, keywords). No CSV (DR-0085 Q-?1).
- PASS records:
  - curation: PS-MAIN-A-0014 r1 + PS-MAIN-T-0016 A1 audit + DR-0083 (AM-0015);
  - file prep: PS-MAIN-A-0015 r1 + PS-MAIN-T-0018 A1 audit + DR-0087 (AM-0016);
  - metadata: PS-MAIN-A-0016 r2 + PS-MAIN-T-0019 A1 audit + DR-0087 (AM-0016).
- Package listing: PS-MAIN-A-0017 r2.

file list (upload order = curation rank; # 1–2 = canary). PASS: C = curation (A-0014 r1 row, verdict, rank), T = technical (A-0015 r1 §3 row), M = metadata (A-0016 r2 §3 row).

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

facts relied on (VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; the statements are in PS-MAIN-A-0001 r2 'facts for register' and PS-MAIN-A-0008 r2):
- F-0021 (PS-AGENCY-UPLOAD-123rf, expires 2027-05-13): use the web form for fewer than 10 files and FTP for large batches. Source: https://blog.123rf.com/how-to-upload-photos-or-illustrations.
  - RF-4e says the web form is "best for <10 files"; that is advice, not a limit.
  - DR-0085 Q-?1 and DR-0089 set the web form for this 10-file canary. Each upload round (2, then 8) stays under 10.
- F-0076 (PS-AGENCY-ELIG-123rf-UA, expires 2027-02-13), sources https://www.blog.123rf.com/get-started-as-a-123rf-contributor and https://www.123rf.com/submit/photographersfaq.php:
  - #1: the contributor must be over 18 (the Principal);
  - #4: the account is approved once a valid ID is uploaded and the initial 10 images pass. This drives preflight action 2b and the risk basis.
- F-0018 (PS-AGENCY-AI-123rf, expires 2027-02-12):
  - #2: AI content goes only in the "AI Generated Images" category.
  - #3: the generation tool must grant the right to license. Covered by F-0042, DR-0017 and DR-0052.
  - #4: no watermarks, nudity or anatomy errors (A-0014 r1).
  - #5: near-duplicates count as spam. These are 10 different shots.
  - #6: releases are needed only for identifiable people, brands or property. None are present.
  - #7: no company or product names, brands, dates or trademarked designs (A-0014 r1; A-0016 r2 §2).
- F-0019 (PS-AGENCY-META-123rf, expires 2027-02-12): #1, no real places, property, people or brands in tags. #2, no copyrighted keywords or camera brand.
- F-0020 (PS-AGENCY-SPEC-123rf, expires 2027-05-13): AI images ≥ 6 MP; photos must be JPEG, ≥ 80% quality, ≥ 6 MP, ≤ 30 MB.
  - All 10 files are 16.78–17.20 MP, ≈q100 and 7.93–11.44 MB (A-0015 r1 §3).
  - None has an embedded colour profile; DR-0084 treats them as sRGB. This canary tests that.
- NOT VERIFIED (see the blocking precondition):
  - quotas, title and description length, keyword count;
  - any AI checkbox in the web form. If one appears, the Operator stops (field rules).
  - The 123RF contributor agreement terms are UNVERIFIED (F-0056, F-0060, F-0064). Any agreement prompt is a stop.

backup / export:
- Source side: no change. The files stay in Drive 03-final; their sha256 values are recorded above and in the M-0001 provenance CSV.
- Agency side: before any write, record in the RUNLOG (read-only):
  - the number of items in the upload / pending area and in the submitted / pending-review list;
  - whether any listed file name already appears;
  - the account's approval / ID state as the portal displays it (action 2b).

expected before (preconditions):
- E0: the blocking precondition is cleared (PS-MAIN-T-0021 facts VERIFIED, manifest revised).
- E1: status is APPROVED, the approver is the Principal (by ID and checksum), the approval is less than 72 h old, and the checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's 123RF contributor account. The Operator does not sign in.
- E3: an Orchestrator sha256 record of the 10 source files exists. It must be taken from the Principal's connected 03-final folder and dated within this manifest's approval validity (L5§3.4), with all 10 matching the table (DR-0089 FND-3). Otherwise STOP.
- E4: no listed file name is already in the account (DL-PS-2§5.3).
- E5: no quota, upload-limit or account warning is shown.
- E6: M-0002 and M-0003 are not running at the same time.
- E8: the portal shows no notice that an ID upload is pending or required, or that the account cannot submit (action 2b; F-0076 #4).

field rules for every file (brief; DR-0088 Q-?3; DL-PS-2§2–§4):
- Fill only these covered fields:
  - title = the A-0016 r2 §3 title, exactly;
  - description = the A-0016 r2 §3 description, exactly;
  - keywords = the A-0016 r2 §3 keywords: all of them, in order, 29–32 per file (F-0019 #1, #2);
  - category = "AI Generated Images" (F-0018 #2).
- Model or property release: none, nothing attached (F-0018 #6).
- Editorial: not selected (DL-PS-2§4.1).
- Any other field (for example an AI checkbox, exclusivity, licence options, an agreement tick):
  - leave it as it is if it is optional and blank, unticked or unselected, and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or if it concerns AI, exclusivity, editorial, releases, licence type, price or the contributor agreement.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open https://blog.123rf.com/how-to-upload-photos-or-illustrations (the F-0021 source) in the signed-in session. Follow that page's link to the 123RF web upload form and record the resulting URL in the RUNLOG.
    - No VERIFIED statement gives the form's own URL; this is the best sourced entry point (DR-0089 FND-1).
    - The Operator never searches.   reversible: yes (read-only)
 2. Preflight: check E0 and E2–E6, and record the backup/export counts.   reversible: yes (read-only)
 2b. Read-only preflight of the account's approval / ID state, as displayed on the upload form or the account area reached from it (F-0076 #4). Record it in the RUNLOG.
    - The portal says an ID upload is pending or required, or that the account cannot yet submit → STOP. The Operator never handles ID documents.   reversible: yes (read-only)
    Canary, files # 1–2:
 3. Upload files # 1–2 from the 03-final path with the web form (F-0021).
    - Exactly 2 new items must appear, with names and byte sizes matching the table.   reversible: yes. Before submission, delete them with the portal's own delete control if one is shown. If none is shown, leave them unsubmitted (not public) and report (DR-0089).
 4. For each of files # 1–2, enter the fields under "field rules" from A-0016 r2 §3 (rows #6 and #10).   reversible: yes (editable before submission)
 5. Pre-submit check, for each of files # 1–2:
    - the title equals A-0016 r2 exactly;
    - the description equals A-0016 r2 exactly;
    - the full keyword list equals A-0016 r2, keyword by keyword and in the same order (#1: 31 keywords; #2: 30 keywords);
    - the category is "AI Generated Images";
    - no release is attached and the file is not editorial.
    Record the fields in the RUNLOG. Any mismatch → STOP.   reversible: yes (read-only)
 6. Submit files # 1–2 for review with the portal's explicit submit-for-review control (RS-PS-08§2.2). If no explicit submit-for-review control is shown → STOP (DR-0089 FND-4).   IRREVERSIBLE: no withdrawal path is in VERIFIED facts (DR-0089).
 7. Canary verification: files # 1–2 show as submitted / pending review. Open each one and check that the title, description, full keyword list and category display as entered. Continue only if both pass and there is no warning; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 8. Upload files # 3–10 as in action 3. Exactly 8 new items must appear, with matching names and byte sizes.   reversible: yes (as in action 3)
 9. Enter the fields for files # 3–10 as in action 4 (A-0016 r2 §3 rows #3, #7, #9, #2, #11, #13, #1, #5).   reversible: yes (editable before submission)
10. Pre-submit check for files # 3–10 as in action 5: title, description, the full keyword list and its order, category. Keyword counts: #3 32, #4 31, #5 30, #6 32, #7 29, #8 30, #9 29, #10 29.   reversible: yes (read-only)
11. Submit files # 3–10 with the explicit submit-for-review control. No such control shown → STOP.   IRREVERSIBLE (as in action 6)
12. Post-verify: all 10 files show as submitted / pending review, none is left in the upload area, and the counts reconcile (+10). Record any change in the account approval state. Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: first 2 files (# 1–2), uploaded, labelled, submitted and verified in actions 3–7 · verify: action 7 · then one batch of 8 (# 3–10). This is inside the DL-PS-2§3.2 canary of 10 files for this agency, and it is also the F-0076 #4 initial set. The rest of the pilot waits for the review results.
pacing / quotas: 10 files in one session on one day, which is below the profile R3 threshold of 50 per agency per day. The 123RF quota statement is pending (blocking precondition, PS-MAIN-T-0021); the revised manifest must cite it. Any limit, quota or account message → STOP. No other account is used (DL-PS-2§3.3).

expected after / verification:
- 10 new items show as submitted / pending review, each named as in the table and each showing:
  - the A-0016 r2 title and description;
  - the full keyword list, in order;
  - the category "AI Generated Images";
  - no release, and not editorial.
- 0 items are left in the upload area, and there are no warnings.
- The RUNLOG records:
  - the form URL reached in action 1;
  - the approval / ID state before and after the run;
  - every optional field left blank;
  - any message about colour profile, C2PA or metadata.

rollback plan:
- Before actions 6 and 11: delete unsubmitted uploads with the portal's delete control if one is shown. Otherwise leave them unsubmitted and report (DR-0089).
- After submission: IRREVERSIBLE, because there is no VERIFIED withdrawal or deletion path. Report the state to ORCH-PS-MAIN. Any withdrawal needs its own manifest and gate (DC-PS§5.1).
- The source files are never touched.

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, upload limit, account standing, agreement, ID verification, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a field outside the field rules that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type, price or the contributor agreement (DR-0088 Q-?3);
- (e) a file count other than the one stated (2, 8, 10 total);
- (f) a missing file, or a name or byte size that does not match, at or after upload;
- (g) E3 not met;
- (h) a file name already in the account (E4);
- (i) a file is renamed, or a rename is requested;
- (j) the web form cannot be operated from the Chrome connector, or it refuses a batch of 8 and points to FTP;
- (k) the action 1 page is not reachable at the named URL, redirects to an unrelated page, or has no link to the web upload form. The Operator never searches (DR-0089);
- (l) E8 not met: ID pending or required, or the account cannot submit;
- (m) the category "AI Generated Images" is not available;
- (n) no explicit submit-for-review control is shown;
- (o) the blocking precondition is not cleared;
- (p) any doubt.

checksum: sha256:b95d1ef5b7ba862a56d95d85902a4801520b4576f50070ac2107a823ef89030e
approvals: DRAFT — awaiting Principal
=== END MANIFEST ===
