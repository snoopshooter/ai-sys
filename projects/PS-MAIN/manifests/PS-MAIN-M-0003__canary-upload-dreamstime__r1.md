=== MANIFEST PS-MAIN-M-0003 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → Principal → OPS
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; package PS-MAIN-A-0017 r1; DR-0076, DR-0083, DR-0084, DR-0085, DR-0087; F-0013, F-0014, F-0015, F-0016; research task PS-MAIN-T-0021
status: DRAFT

BLOCKING PRECONDITION (DR-0088 Q-?1; DC-PS§3.3): this manifest is NOT APPROVABLE until Dreamstime's upload-quota and metadata-limit statements are VERIFIED in registers/FACTS.md (research task PS-MAIN-T-0021). FACTS currently has no such statement (A-0001 r2 gap G1). Once they are VERIFIED:
- revise this manifest (r2) so that the "pacing / quotas" line and the title and keyword checks cite them;
- recompute the checksum;
- then submit it for approval.

project / target / environment: PS-MAIN / Dreamstime contributor upload section (website) / production: the Principal's own Chrome on his Mac, his signed-in Dreamstime contributor account (Chrome connector). No staging copy exists.   risk: R3   gate: PRINCIPAL
risk basis: a deliberate raise under K§6.2 ("when in doubt, take the higher class") and K§6.1 (account standing: first submissions to a new account), per DR-0088 Q-?2. A 10-file canary would otherwise be R2 (DC-PS§5.1, below the profile threshold of 50 files per agency per day). Approval: the Principal quotes the manifest ID and checksum (L5§3.3).

objective: Submit the 10 canary images of the PS-MAIN pilot (DR-0087) to Dreamstime for review. The aim is to learn the acceptance rate and review time, and whether untagged-sRGB and C2PA-carrying files pass (DR-0084). Each file states in its description that it is AI-generated and goes in the category "Illustrations and Clip Art / AI-generated". No people, no property, not editorial. Canary inside the manifest: 2 files, then 8 (DL-PS-2§3.2, brief).

source artifacts:
- Files: the 10 final JPEGs listed below, byte-identical to the M-0001 originals (A-0015 r1 §4; DR-0084). Local path: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>" (Drive 03-final folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze).
- Metadata: PS-MAIN-A-0016 r2 §3, the row per asset ID (title, description including "AI-generated image.", keywords). No CSV is used for this canary (DR-0085 Q-?2).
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

facts relied on (VERIFIED in registers/FACTS.md, unexpired on 2026-11-21; statements in PS-MAIN-A-0001 r2 'facts for register' and PS-MAIN-A-0005 r2):
- F-0016 (PS-AGENCY-UPLOAD-dreamstime, expires 2027-05-13): T6-21, upload via the website. KNOWN LIMITATION: the research marks this statement as derived. The /upload page is the "Upload Section" with a "Start uploading" button but names no browser route (DR-0088 agreed handling). T6-14: images are processed and appear in "Unfinished" before data is completed (CSV context; used here only to locate the uploaded files).
- F-0013 (PS-AGENCY-AI-dreamstime, expires 2027-02-12):
  - #1, AI images are accepted if the contributor holds all rights;
  - #3, the description must state the image is AI-generated;
  - #6, admin: the title or the description must state AI use (C6). The A-0016 descriptions end with "AI-generated image.", which satisfies both readings;
  - #4, the category "Illustrations and Clip Art/AI-generated" is mandatory;
  - #7, no AI-generated people (C5). None of the images contains people (A-0014 r1 §1).
- F-0015 (PS-AGENCY-META-dreamstime, expires 2027-02-12): #1, title and description in English.
- F-0014 (PS-AGENCY-SPEC-dreamstime, expires 2027-05-13): JPEG at the highest quality, sRGB, ≥ 3 MP. All 10 files are ≈q100 and 16.78–17.20 MP (A-0015 r1 §3). They are untagged and treated as sRGB per DR-0084; acceptance is tested by this canary.
- NOT VERIFIED (blocking precondition above): upload quotas, title length, keyword count.

backup / export:
- Source files: nothing on the source side changes. The 10 files stay in Drive 03-final; their sha256 values are recorded above and in the M-0001 provenance CSV.
- Agency side: before any write, the Operator records in the RUNLOG (read-only) the number of items in "Unfinished" (or the portal's equivalent pending area) and in the waiting-for-review list, and whether any listed file name already appears in either.

expected before:
- E0: the blocking precondition is cleared (PS-MAIN-T-0021 facts VERIFIED, manifest revised).
- E1: This manifest has status APPROVED, the approver is the Principal (by ID and checksum), the approval is under 72 h old, and the checksum matches (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's Dreamstime contributor account. The Operator does not sign in.
- E3: All 10 files are in the 03-final path, each with exactly the byte size above. If the environment can compute sha256, each hash matches; if it cannot, record "sha256 not checked; size matched".
- E4: None of the 10 file names is already in the account (pending, in review or online). This prevents duplicate submission (DL-PS-2§5.3).
- E5: The portal shows no quota, upload-limit or account warning.
- E6: M-0002 and M-0004 are not running at the same time.

field rules for every file (the brief, DR-0088 Q-?3, DL-PS-2§2–§4):
- Fill only these covered fields:
  - title = A-0016 r2 §3 title, exactly as written (F-0015 #1);
  - description = A-0016 r2 §3 description, exactly as written, ending "AI-generated image." (F-0013 #3, #6);
  - keywords = A-0016 r2 §3 keywords, in order, all of them;
  - first category field = "Illustrations and Clip Art / AI-generated" (F-0013 #4).
- Leave these as they are:
  - model release / property release: none, nothing attached; no people or property (F-0013 #7; A-0014 r1).
  - Editorial: not selected (DL-PS-2§4.1).
- Any other field (for example the second and third category fields, exclusivity, extended licences):
  - If it is optional and blank, unticked or unselected, leave it that way and list it in the RUNLOG.
  - STOP if such a field is required to proceed, comes pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price.
- Never rename a file (DL-PS-1§6.3).

actions:
 1. Chrome → open the Dreamstime upload section ("Upload Section", "Start uploading") in the already signed-in session (F-0016 T6-21, derived).   reversible: yes (read-only)
 2. Preflight: check E0–E5 and record the backup/export counts above.   reversible: yes (read-only)
    Canary, files # 1–2:
 3. Upload files # 1–2 from the 03-final path with the website's file chooser (F-0016 T6-21). Wait until both appear as processed items in "Unfinished" or the equivalent pending area (F-0016 T6-14). Confirm that exactly 2 new items appear, with unchanged names.   reversible: yes. Before submission, delete them with the portal's own delete control if one is shown (method not in VERIFIED facts). If no control is shown, leave them unsubmitted (not public) and report.
 4. For each of files # 1–2, enter the fields under "field rules" from A-0016 r2 §3 (rows #6 and #10).   reversible: yes (editable before submission)
 5. Pre-submit check, per file # 1–2:
    - the title matches A-0016 r2 exactly;
    - the description ends with "AI-generated image.";
    - the keyword count matches (#1: 31, #2: 30);
    - the first category is "Illustrations and Clip Art / AI-generated";
    - no release attached, not editorial;
    - record the field list in the RUNLOG.
    Any mismatch → STOP.   reversible: yes (read-only)
 6. Submit files # 1–2 for review (RS-PS-08§2.2).   IRREVERSIBLE: no withdrawal path is in VERIFIED facts. Treat as not reversible once submitted.
 7. Canary verification: files # 1–2 have left the pending area and show as submitted / waiting for review. Open each one and check that the title, description (AI statement), keywords and category display as entered. Continue only if both pass and the portal shows no warning; otherwise STOP.   reversible: yes (read-only)
    Remainder, files # 3–10:
 8. Upload files # 3–10 as in action 3. Confirm that exactly 8 new items appear.   reversible: yes (as in action 3)
 9. Enter the fields for files # 3–10 as in action 4 (A-0016 r2 §3 rows #3, #7, #9, #2, #11, #13, #1, #5).   reversible: yes (editable before submission)
10. Pre-submit check for files # 3–10, as in action 5. Keyword counts: #3 32, #4 31, #5 30, #6 32, #7 29, #8 30, #9 29, #10 29.   reversible: yes (read-only)
11. Submit files # 3–10 for review.   IRREVERSIBLE (as in action 6)
12. Post-verify: all 10 files show as submitted / waiting for review, and none is left in the pending area. The counts reconcile with the backup/export counts (+10). Write the RUNLOG (P-OPS§5).   reversible: yes (read-only)

canary: first 2 files (# 1–2), uploaded, labelled, submitted and verified in actions 3–7 · verify: action 7 · then one batch of 8 (# 3–10). This sits inside the DL-PS-2§3.2 canary: 10 files in total to this agency for this new batch type. The rest of the pilot waits for the review results.
pacing / quotas: 10 files in one session on one day. That is below the profile's R3 threshold (50 per agency per day). The Dreamstime quota statement is pending (blocking precondition, PS-MAIN-T-0021); r2 must cite it. Any limit, quota or account message is a stop condition. Never use another account (DL-PS-2§3.3).

expected after / verification:
- 10 new items submitted / waiting for review, each named as in the file list and each showing:
  - the A-0016 r2 title;
  - the description ending "AI-generated image.";
  - the full keyword list;
  - the category "Illustrations and Clip Art / AI-generated";
  - no release, not editorial.
- 0 items from this manifest left in the pending area.
- No warnings.
- The RUNLOG lists every optional field left blank and any message about colour profile, C2PA or metadata.

rollback plan:
- Before actions 6 and 11: delete the uploaded, unsubmitted files of this manifest with the portal's delete control, if one is shown. If none is shown, leave them unsubmitted and report.
- After submission: no VERIFIED withdrawal or deletion path exists, so submitted files are treated as IRREVERSIBLE. The Operator reports the state to ORCH-PS-MAIN. Any withdrawal later needs its own manifest and gate (DC-PS§5.1).
- The source files are never touched.

extra stop conditions (beyond P-OPS§4):
- (a) any error;
- (b) any message about AI, IP, similarity, people, quota, upload limit, account standing, colour profile, C2PA or content credentials;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a form field outside the "field rules" that is required, pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3);
- (e) the number of files found, uploaded or submitted is not exactly what the action states (2, 8 or 10 in total);
- (f) a file is missing, or its byte size or sha256 does not match;
- (g) a file name already appears in the account (E4);
- (h) the portal renames a file or asks for a rename;
- (i) the file chooser cannot be operated from the Chrome connector, or the website offers no browser upload (T6-21 is derived);
- (j) the category "Illustrations and Clip Art / AI-generated" is not available;
- (k) the description field is missing or truncates the AI statement;
- (l) the blocking precondition is not cleared;
- (m) any doubt.

checksum: sha256:cfe57cdd11c3f0d4a3fbaae10c39d12d803185ae21021d01a27f9f1d7a0f5c7e
approvals: DRAFT — awaiting Principal
=== END MANIFEST ===
