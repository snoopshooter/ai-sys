=== MANIFEST PS-MAIN-M-0003 r2 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → fix directions DR-0089; package PS-MAIN-A-0017 r2; DR-0076, DR-0083, DR-0084, DR-0085, DR-0087; F-0013, F-0014, F-0015, F-0016; research task PS-MAIN-T-0021
status: DRAFT. r2 supersedes r1 on approval; r1 must not be approved.

BLOCKING PRECONDITION (DR-0088 Q-?1; DC-PS§3.3): this manifest is NOT APPROVABLE until Dreamstime's upload-quota and metadata-limit statements are VERIFIED in registers/FACTS.md (research task PS-MAIN-T-0021). No such statement exists yet (A-0001 r2 gap G1). When they are verified:
- revise this manifest so the "pacing / quotas" line and the title/keyword checks cite them;
- recompute the checksum;
- submit it for approval.

project / target / environment: PS-MAIN / Dreamstime contributor upload section (website) / production: the Principal's own Chrome on his Mac, his signed-in Dreamstime contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token or code (L5§6.1–6.2).
risk basis: risk is deliberately raised to R3 under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing on first submissions to a new account), per DR-0088 Q-?2. Under DC-PS§5.1 a 10-file canary would otherwise be R2, because it is below the profile threshold of 50 files per agency per day. Approval: the Principal quotes this manifest's ID and checksum (L5§3.3).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to Dreamstime for review. The run tests:
- acceptance and review time;
- whether files with no embedded colour profile (treated as sRGB) are accepted;
- whether files carrying a C2PA manifest are accepted (DR-0084).
Each file:
- states in its description that it is AI-generated;
- goes in the category "Illustrations and Clip Art/AI-generated";
- has no people and no property, and is not editorial.
Canary inside the manifest: 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084).
  - Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>"
  - Drive 03-final folder ID: 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze
- Metadata: PS-MAIN-A-0016 r2 §3, one row per asset ID (title, description including "AI-generated image.", keywords). No CSV (DR-0085 Q-?2).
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

facts relied on (VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; statements are in PS-MAIN-A-0001 r2 'facts for register' and PS-MAIN-A-0005 r2):
- F-0016 (PS-AGENCY-UPLOAD-dreamstime, expires 2027-05-13):
  - T6-21: upload via the website. Source https://www.dreamstime.com/upload, the "Upload Section" with a "Start uploading" button.
    - KNOWN LIMITATION: the research marks this statement as derived, because the page names no browser route (DR-0089).
  - T6-14: processed images appear in "Unfinished" before their data is completed. That statement comes from the CSV tutorial; here it is used only to locate the files.
- F-0013 (PS-AGENCY-AI-dreamstime, expires 2027-02-12):
  - #1: AI images are accepted if the contributor holds all rights.
  - #3: the description must state the image is AI-generated.
  - #6: admin says the title or the description must state AI use (C6). The description ending "AI-generated image." satisfies both #3 and #6.
  - #4: the category "Illustrations and Clip Art/AI-generated" is mandatory.
  - #7: no AI-generated people. None are present (A-0014 r1 §1).
- F-0015 (PS-AGENCY-META-dreamstime, expires 2027-02-12): #1, title and description in English.
- F-0014 (PS-AGENCY-SPEC-dreamstime, expires 2027-05-13): JPEG at the highest quality, sRGB, ≥ 3 MP.
  - All 10 files are ≈q100 and 16.78–17.20 MP (A-0015 r1 §3).
  - They have no embedded colour profile and are treated as sRGB per DR-0084. This canary tests that.
- NOT VERIFIED (see the blocking precondition): quotas, title length, keyword count.

backup / export:
- Source side: no change. The files stay in Drive 03-final. Their sha256 values are recorded above and in the M-0001 provenance CSV.
- Agency side: before any write, record in the RUNLOG (read-only):
  - the number of items in "Unfinished" (or the equivalent pending area);
  - the number of items waiting for review;
  - whether any listed file name already appears in either.

expected before (preconditions):
- E0: the blocking precondition is cleared: the PS-MAIN-T-0021 facts are VERIFIED and this manifest has been revised.
- E1: status APPROVED; approver is the Principal (by ID and checksum); approval is less than 72 h old; checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's Dreamstime contributor account. The Operator does not sign in.
- E3: an Orchestrator sha256 record of the 10 source files exists:
  - taken from the Principal's connected 03-final folder;
  - dated within this manifest's approval validity (L5§3.4);
  - all 10 hashes match the table (DR-0089 FND-3).
  - Otherwise STOP.
- E4: no listed file name is already in the account (pending, in review or online), per DL-PS-2§5.3.
- E5: no quota, upload-limit or account warning is shown.
- E6: M-0002 and M-0004 are not running at the same time.

field rules for every file (brief; DR-0088 Q-?3; DL-PS-2§2–§4):
- Fill only these covered fields:
  - title = the A-0016 r2 §3 title, exactly (F-0015 #1);
  - description = the A-0016 r2 §3 description, exactly, ending "AI-generated image." (F-0013 #3, #6);
  - keywords = the A-0016 r2 §3 keywords, all of them, in order (29–32 per file);
  - first category field = "Illustrations and Clip Art/AI-generated" (F-0013 #4).
- Model or property release: none, nothing attached (F-0013 #7; A-0014 r1).
- Editorial: not selected (DL-PS-2§4.1).
- Any other field (e.g. second and third category, exclusivity, extended licences):
  - if it is optional and blank, unticked or unselected, leave it that way and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or if it concerns AI, exclusivity, editorial, releases, licence type or price.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open https://www.dreamstime.com/upload (the F-0016 T6-21 source) in the signed-in session. Click the page's "Start uploading" button (named in T6-21). Record the resulting URL in the RUNLOG. The Operator never searches (DR-0089 FND-1).   reversible: yes (read-only)
 2. Preflight: check E0 and E2–E6, and record the backup/export counts.   reversible: yes (read-only)
    Canary, files # 1–2:
 3. Upload files # 1–2 from the 03-final path with the website's file chooser (F-0016 T6-21).
    - Wait until both appear as processed items in "Unfinished" or the equivalent area (F-0016 T6-14).
    - Exactly 2 new items must appear, with names and byte sizes matching the table.   reversible: yes. Before submission, delete them with the portal's own delete control if one is shown. If none is shown, leave them unsubmitted (not public) and report (DR-0089).
 4. For each of files # 1–2, enter the fields under "field rules" from A-0016 r2 §3 (rows #6 and #10).   reversible: yes (editable before submission)
 5. Pre-submit check for each of files # 1–2:
    - the title equals the A-0016 r2 title exactly;
    - the description equals A-0016 r2 exactly, including the ending "AI-generated image.";
    - the full keyword list equals A-0016 r2, keyword by keyword and in the same order (#1: 31 keywords; #2: 30 keywords);
    - the first category is "Illustrations and Clip Art/AI-generated";
    - no release is attached and the file is not editorial.
    Record the fields in the RUNLOG. Any mismatch → STOP.   reversible: yes (read-only)
 6. Submit files # 1–2 for review using the portal's explicit submit-for-review control (RS-PS-08§2.2). If no explicit submit-for-review control is shown → STOP (DR-0089 FND-4).   IRREVERSIBLE: no withdrawal path is in VERIFIED facts (DR-0089).
 7. Canary verification: files # 1–2 have left the pending area and show as submitted / waiting for review. Open each one and check that the title, the description (with the AI statement), the full keyword list and the category show as entered. Continue only if both files pass and no warning appears; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 8. Upload files # 3–10 as in action 3. Exactly 8 new items must appear, with matching names and byte sizes.   reversible: yes (as in action 3)
 9. Enter the fields for files # 3–10 as in action 4 (A-0016 r2 §3 rows #3, #7, #9, #2, #11, #13, #1, #5).   reversible: yes (editable before submission)
10. Pre-submit check for files # 3–10, as in action 5: title, description, the full keyword list and its order, category. Keyword counts: #3 32, #4 31, #5 30, #6 32, #7 29, #8 30, #9 29, #10 29.   reversible: yes (read-only)
11. Submit files # 3–10 using the explicit submit-for-review control. If no such control is shown → STOP.   IRREVERSIBLE (as in action 6)
12. Post-verify: all 10 files show as submitted / waiting for review, none is left in the pending area, and the counts reconcile (+10). Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: the first 2 files (# 1–2) are uploaded, labelled, submitted and verified in actions 3–7 · verify: action 7 · then one batch of 8 (# 3–10). This is all inside the DL-PS-2§3.2 canary of 10 files for this agency. The rest of the pilot waits for review results.
pacing / quotas:
- 10 files in one session on one day, below the profile R3 threshold of 50 per agency per day.
- The Dreamstime quota statement is still pending (blocking precondition, PS-MAIN-T-0021); the revised manifest must cite it.
- Any limit, quota or account message → STOP.
- No other account is used (DL-PS-2§3.3).

expected after / verification:
- 10 new items submitted / waiting for review, each named as in the table and each showing:
  - the A-0016 r2 title;
  - the description ending "AI-generated image.";
  - the full keyword list, in order;
  - the category "Illustrations and Clip Art/AI-generated";
  - no release, not editorial.
- 0 items left in the pending area.
- No warnings.
- The RUNLOG records the URL reached in action 1, every optional field left blank, and any message about colour profile, C2PA or metadata.

rollback plan:
- Before actions 6 and 11: delete the unsubmitted uploads with the portal's delete control, if one is shown. If none is shown, leave them unsubmitted and report (DR-0089).
- After submission: IRREVERSIBLE, because there is no VERIFIED withdrawal or deletion path. Report the state to ORCH-PS-MAIN. Any withdrawal needs its own manifest and gate (DC-PS§5.1).
- The source files are never touched.

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, people, quota, upload limit, account standing, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) an uncovered form field that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3);
- (e) a file count other than the one stated (2, 8 or 10 in total);
- (f) a missing file, or a name or byte size that does not match, at or after upload;
- (g) E3 not met;
- (h) a file name already in the account (E4);
- (i) a file is renamed, or a rename is requested;
- (j) the file chooser cannot be operated from the Chrome connector;
- (k) https://www.dreamstime.com/upload is not reachable at that URL, redirects to an unrelated page, or shows no "Start uploading" button. The Operator never searches (DR-0089);
- (l) the category "Illustrations and Clip Art/AI-generated" is not available;
- (m) the description field is missing, or truncates the AI statement;
- (n) no explicit submit-for-review control is shown;
- (o) the blocking precondition is not cleared;
- (p) any doubt.

checksum: sha256:619a136ae3d57116971805faac37f889963f573d6c2cc2d222b5383d66b29760
approvals: DRAFT — awaiting Principal
=== END MANIFEST ===
