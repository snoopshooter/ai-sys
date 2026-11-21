=== MANIFEST PS-MAIN-M-0002 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; package PS-MAIN-A-0017 r1; DR-0076, DR-0083, DR-0084, DR-0085, DR-0086, DR-0087; F-0008, F-0009, F-0010, F-0011
status: DRAFT

project / target / environment: PS-MAIN / Adobe Stock Contributor Portal (web, browser upload) / production: the Principal's own Chrome on his Mac, his signed-in Adobe Stock contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
risk basis: a deliberate raise under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing: these are the first submissions from this project to this account), per DR-0088 Q-?2. A 10-file canary would otherwise be R2 (DC-PS§5.1, below the profile threshold of 50 files per agency per day). Approval: the Principal quotes the manifest ID and checksum (L5§3.3).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to Adobe Stock for review. The aim is to learn the acceptance rate and review time, and whether untagged-sRGB files and files carrying a Google C2PA manifest pass (DR-0084). Every file is labelled as generative AI, typed as Photos, and not editorial. Canary inside the manifest: 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084). Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>" (Drive 03-final folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze).
- Metadata: PS-MAIN-A-0016 r2 §3, the row per asset ID (title, keywords). CSV: PS-MAIN-A-0016__metadata-M-0001-adobestock__r2.csv (r2). Used only if action 3 permits it (DR-0086).
- PASS records: curation PS-MAIN-A-0014 r1 + PS-MAIN-T-0016 A1 audit + DR-0083 (Principal review as A2, AM-0015). File prep PS-MAIN-A-0015 r1 + PS-MAIN-T-0018 A1 audit + DR-0087 (AM-0016). Metadata PS-MAIN-A-0016 r2 + PS-MAIN-T-0019 A1 audit + DR-0087 (AM-0016).
- Package listing: PS-MAIN-A-0017 r1.

file list (upload order = curation rank; # 1–2 = canary):
In the PASS column, C = curation (A-0014 r1 table row, verdict, rank), T = technical (A-0015 r1 §3 row), M = metadata (A-0016 r2 §3 row).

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

facts relied on (all VERIFIED in registers/FACTS.md, unexpired on 2026-11-21; statements in PS-MAIN-A-0001 r2 'facts for register' and PS-MAIN-A-0005 r2):
- F-0011 (PS-AGENCY-UPLOAD-adobestock, expires 2027-02-12): T6-01, photos are uploaded in the Contributor Portal via Browse or drag-and-drop. T6-41, contributors upload directly through the Contributor Portal. FR-025, a weekly submission limit and a review-queue cap exist, but the numbers are unpublished.
- F-0008 (PS-AGENCY-AI-adobestock, expires 2027-02-12): #2, the "Created using generative AI tools" checkbox is required for all gen-AI content. #3, the fictional people/property checkbox is only for content that contains them. #7, releases are only needed for real people or real property. #11, gen-AI content cannot go to Illustrative Editorial. #12, at most three versions of similar assets. #13, photorealistic AI is submitted as Photos.
- F-0010 (PS-AGENCY-META-adobestock, expires 2027-02-12): #1, CSV in UTF-8, ≤ 5,000 rows, ≤ 1 MB. #2, title ≤ 70 characters. #3/#5, keywords ≤ 50 or ≤ 49 (conflict C1), with the first 10 the most important. #4, the CSV has no AI column. #6, one language, matching the account.
- F-0009 (PS-AGENCY-SPEC-adobestock, expires 2027-05-13): JPEG, sRGB, 4–100 MP, ≤ 45 MB. All 10 files are 16.78–17.20 MP and 7.93–11.44 MB (A-0015 r1 §3). They are untagged (no ICC profile) and treated as sRGB per DR-0084; whether Adobe accepts that is one of the things this canary tests.
- Not a VERIFIED register statement: the CSV columns and the 30-character Filename limit (A-0001 r2 AD-10 only). That is why action 3 makes the Operator check the live rules (DR-0085, DR-0086).

backup / export:
- Source files: nothing on the source side changes. The 10 files stay in Drive 03-final, and their sha256 values are recorded above and in projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv.
- Agency side: before any write, the Operator records in the RUNLOG (read-only) the number of items in the portal's upload area (not yet submitted) and in the submitted / in-review list, and whether any file name from the list above already appears in either.

expected before:
- E1: This manifest has status APPROVED, the approver is the Principal (by ID and checksum), the approval is under 72 h old, and the checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's Adobe Stock contributor account. The Operator does not sign in.
- E3: All 10 files are in the 03-final path, each with exactly the byte size above. If the environment can compute sha256, each hash matches the value above; if it cannot, record "sha256 not checked; size matched".
- E4: None of the 10 file names is already in the upload area, the submitted list or the portfolio. This prevents duplicate submission (DL-PS-2§5.3).
- E5: The portal shows no submission-limit, review-queue or account warning.
- E6: M-0003 and M-0004 are not running at the same time (one agency at a time).

field rules for every file (the brief, DR-0088 Q-?3, DL-PS-2§2–§4):
- Fill only these covered fields:
  - asset type Photos (F-0008 #13);
  - "Created using generative AI tools" ticked (F-0008 #2);
  - title = A-0016 r2 §3 title, exactly as written (F-0010 #2, ≤ 70);
  - keywords = A-0016 r2 §3 keywords in the given order, all of them (28–32, within F-0010 #3/#5);
  - language English, if the form asks (F-0010 #6; DL-PS-2§2.4).
- Leave these as they are:
  - "fictional people/property" stays unticked: no people or property appear (F-0008 #3; A-0014 r1 §1).
  - Recognisable people or property / releases: none, nothing attached (F-0008 #7).
  - Editorial or Illustrative Editorial: not selected (F-0008 #11; DL-PS-2§4.1).
- Any other field (for example Category, whose code list is unverified, or a description):
  - If it is optional and blank, unticked or unselected, leave it that way and list it in the RUNLOG.
  - STOP if such a field is required to proceed, comes pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open the Adobe Stock Contributor Portal upload page, in the already signed-in session (F-0011 T6-01, T6-41).   reversible: yes (read-only)
 2. Preflight: check E2–E5 and record the backup/export counts above.   reversible: yes (read-only)
 3. Chrome → open Adobe's live CSV requirements page for contributors (DR-0086). Record two things in the RUNLOG: the Filename character limit, and the keyword delimiter in the Keywords cell.
    - Route C (CSV) applies only if the limit is ≥ 34 characters AND the delimiter is a comma.
    - Otherwise use Route W (web form).
    - In both routes the AI checkbox and the asset type are set per file in the web form, because the CSV has no AI column (F-0010 #4).   reversible: yes (read-only)
    Canary, files # 1–2:
 4. Upload files # 1–2 from the 03-final path with Browse or drag-and-drop (F-0011 T6-01). Confirm that exactly 2 new items appear in the upload area, with unchanged names.   reversible: yes. Before submission, delete them with the portal's own delete control if one is shown (method not in VERIFIED facts). If no control is shown, leave them unsubmitted (not public) and report.
 5. Route W: for each of files # 1–2, enter the fields under "field rules" from A-0016 r2 §3 (rows #6 and #10).
    Route C: upload PS-MAIN-A-0016__metadata-M-0001-adobestock__r2.csv (F-0010 #1; DR-0085 Q-?3) and check that files # 1–2 now show the CSV title and keywords. The CSV also holds 11 rows for files not uploaded at this point (8 later canary files plus 3 files outside the package). If the portal shows any error or warning about rows, STOP. Then set the asset type and the AI checkbox per file.   reversible: yes (metadata is editable before submission)
 6. Pre-submit check, per file # 1–2:
    - the title matches A-0016 r2 exactly;
    - the keyword count matches (#1: 31, #2: 30) and the first keyword matches ("surreal", "solar panel");
    - "Created using generative AI tools" is ticked;
    - the type is Photos;
    - nothing editorial, no releases, fictional people/property unticked;
    - record the field list in the RUNLOG.
    Any mismatch → STOP.   reversible: yes (read-only)
 7. Submit files # 1–2 for review (RS-PS-08§2.2).   IRREVERSIBLE: no withdrawal path is in VERIFIED facts. Treat as not reversible once submitted.
 8. Canary verification: files # 1–2 appear in the submitted / in-review list with their titles. Open each one and check that the keywords and the AI flag display as entered. Continue only if both files pass and the portal shows no warning; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 9. Upload files # 3–10 as in action 4. Confirm that exactly 8 new items appear in the upload area.   reversible: yes (as in action 4)
10. Enter the metadata for files # 3–10 as in action 5 (A-0016 r2 §3 rows #3, #7, #9, #2, #11, #13, #1, #5). If Route C is used, do not upload the CSV a second time; that would re-apply rows to files 1–2, which are already submitted. Use Route W for files # 3–10 instead.   reversible: yes (editable before submission)
11. Pre-submit check for files # 3–10, as in action 6. Keyword counts: #3 32, #4 31, #5 30, #6 32, #7 29, #8 30, #9 29, #10 29.   reversible: yes (read-only)
12. Submit files # 3–10 for review.   IRREVERSIBLE (as in action 7)
13. Post-verify: all 10 files are in the submitted / in-review list, and none of them is left in the upload area. The counts reconcile with the backup/export counts (+10 submitted). Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: first 2 files (# 1–2), uploaded, labelled, submitted and verified in actions 4–8 · verify: action 8 · then one batch of 8 (# 3–10). This sits inside the DL-PS-2§3.2 canary: 10 files in total to this agency for this new batch type. The rest of the pilot waits for the review results.
pacing / quotas: 10 files in one session on one day. That is below the profile's R3 threshold (50 per agency per day) and is the smallest batch that meets the canary. The weekly limit and review-queue cap exist, but their numbers are unpublished (F-0011 FR-025; DR-0088 Q-?1), so any limit, quota or review-queue message is a stop condition. Never use another account (DL-PS-2§3.3).
similar content: the 10 images are 10 different shots in 6 themes, with no variants of the same shot. That is under Adobe's limit of three similar assets (F-0008 #12; A-0014 r1 §2).

expected after / verification:
- 10 new items in the submitted / in-review list, each named as in the file list and each showing:
  - the A-0016 r2 title;
  - the full keyword list;
  - "Created using generative AI tools" ticked;
  - type Photos;
  - not editorial.
- 0 items from this manifest left in the upload area.
- No warnings.
- The RUNLOG lists the route used (C or W), the live Filename limit and delimiter, every optional field left blank, and any message the portal showed about colour profile, C2PA or metadata.

rollback plan:
- Before actions 7 and 12: delete the uploaded, unsubmitted files of this manifest with the portal's delete control, if one is shown. If none is shown, leave them unsubmitted and report. Unsubmitted files are not public.
- After submission: no VERIFIED withdrawal or deletion path exists, so submitted files are treated as IRREVERSIBLE. The Operator reports the state to ORCH-PS-MAIN. Any withdrawal later needs its own manifest and gate (DC-PS§5.1: deleting portfolio items is R3).
- The source files are never touched.

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, submission limit, review queue, account standing, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a form field outside the "field rules" that is required, pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3);
- (e) the number of files found, uploaded or submitted is not exactly what the action states (2, 8 or 10 in total);
- (f) a file is missing, or its byte size or sha256 does not match;
- (g) a file name already appears in the account (E4);
- (h) the portal renames a file or asks for a rename;
- (i) the file picker or drag-and-drop cannot be operated from the Chrome connector;
- (j) the live CSV rules cannot be read in action 3 → use Route W; if the AI checkbox or the asset type cannot be found in the web form → STOP;
- (k) any doubt.

checksum: sha256:2a782345eab3567fa7beb79932847b19020b3d26a762c95dffdfa3fd808b174c
approvals: DRAFT — awaiting Principal
=== END MANIFEST ===
