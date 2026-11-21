=== MANIFEST PS-MAIN-M-0005 r1 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020)   to: ORCH-PS-MAIN → OPS
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; DR-0111 (binding: metadata-only run, R1, gate ORCH-PS-MAIN, self-check + A1; E9 record for Dreamstime and 123RF); DR-0106, DR-0107 (Principal-upload pattern; Q-?1 B, Q-?2 B, Q-?4 A); DR-0108 (E9 record for Adobe Stock); DR-0109 (FND-5: no size shown → record); DR-0110; M-0002 r6 (Adobe field rules, E9, stops); M-0003 r5 (Dreamstime field rules, E9, stops; route identical to r4); M-0004 r5 (123RF field rules, E9, stops; route identical to r4); DR-0089 (FND-1 named entry URLs, never search); DR-0094 (Adobe Route W: category picked by name); DR-0098, DR-0101 (A-0016 r4 accepted); DR-0100, DR-0102, DR-0103 (Dreamstime tab and category; 123RF route, title, License Type); metadata PS-MAIN-A-0016 r4 §3, §3A; F-0008, F-0010, F-0011, F-0013, F-0015, F-0016, F-0018, F-0019, F-0021, F-0076, F-0105, F-0106, F-0111, F-0113, F-0114, F-0116, F-0118, F-0120, F-0121, F-0123, F-0124, F-0125, F-0127, F-0129, F-0130, F-0131, F-0132
status: DRAFT

project / target / environment: PS-MAIN / three agency contributor portals, run in this order: (A) Adobe Stock Contributor Portal, (B) Dreamstime contributor upload section, (C) 123RF contributor web upload form / production: the Principal's own Chrome on his Mac with his signed-in contributor accounts (Chrome connector). No staging copy exists.   risk: R1   gate: ORCH-PS-MAIN
credentials: none handled; Principal's signed-in Chrome. The Operator never sees, types or stores a password, token, code or ID document (L5§6.1–6.2).
risk basis (DR-0111(2)):
- This manifest only enters metadata on files that the Principal has already uploaded and that are not submitted, and saves it as a draft where the portal offers save. It submits nothing.
- L5§3.1 names "save as draft, create an unpublished item" as R1 actions, approved by the Project Orchestrator. Nothing becomes public or enters review under this manifest.
- Audit plan: self-check + A1 (L4§2.1, R1; DR-0111(2): T-0020 already carried the first-task A2 for RS-PS-08@1.0.0).
- Submissions stay R3 under M-0002 r6, M-0003 r5 and M-0004 r5, each with the Principal's quoted approval. Those runs re-verify this metadata before they submit (DR-0111(3)). The Dreamstime licence tab and the 123RF License Type entered here take effect only at submission, which remains under those R3 manifests (DR-0102 Q-?1; L2§3.3).

objective: For each of the three agencies, enter the PS-MAIN-A-0016 r4 metadata on the 10 canary files (DR-0087) that the Principal uploaded himself (DR-0108 Adobe; DR-0111(1) Dreamstime and 123RF), save it as a draft where the portal offers save, and verify every filled field read-only. End state: all 10 files at each agency are labelled and saved, and NOT submitted.

HARD RULES (apply to every action in every section):
- H1. Never press any control labelled, or acting as, Submit, Submit for review, Send, Send for review, Publish, or any control whose label contains "Submit", "Send", "Publish" or "review". This includes combined controls such as "Save and submit".
- H2. STOP if the portal:
  - submits, publishes or queues for review by itself (auto-submit), including when a tab, category or field is selected;
  - shows a submit confirmation, a review-queue prompt, or a "send to review" dialog;
  - cannot keep a field without submitting (see H3).
  In any of these cases press nothing further, and do not cancel or confirm any dialog. Record the exact text shown.
- H3. Save rule:
  - A "save control" is a control whose visible label contains the word "Save" and none of the words in H1. Examples: "Save", "Save draft", "Save as draft", "Save changes", "Save work".
  - If the portal offers a save control for a file's metadata, press it after entering that file's fields.
  - If it offers none, press nothing. Record "no save control; relying on portal retention".
  - In both cases the saved-state check of that section must show every entered value still present. If a value does not persist → STOP (the field cannot be saved without submitting).
  - A label you are not sure about is not pressed → STOP (doubt).
- H4. The Operator uploads nothing, selects no file for upload, deletes nothing, renames nothing (DL-PS-1§6.3) and never searches (DR-0089 FND-1).
- H5. A STOP in any section ends the whole run. The later sections are reported as "not started". Sections run one at a time, in the order A, B, C.

source artifacts:
- Files: the 10 final JPEGs in the file list. The Principal uploaded them himself from Drive 03-final: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>" (folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze).
  - Adobe Stock upload recorded in DR-0108; Dreamstime and 123RF uploads recorded in DR-0111(1).
  - Nothing was submitted. The Operator verifies this read-only (E9).
- Metadata: PS-MAIN-A-0016 r4 §3 (title, description, keywords; unchanged since r2) and §3A (Adobe Stock Category name), using the §3 row given in the file list. No CSV is used (DR-0085; DR-0107: the Adobe CSV route is a separate task).
- PASS records (as in M-0002 r6 / M-0003 r5 / M-0004 r5):
  - curation: A-0014 r1 + T-0016 A1 + DR-0083 (AM-0015);
  - file prep: A-0015 r1 + T-0018 A1 + DR-0087 (AM-0016);
  - metadata: A-0016 r2 + T-0019 A1 + DR-0087, unchanged in r4;
  - Adobe categories: A-0016 r4 + T-0023 A1 + DR-0098 (accepted DR-0101).

file list (bytes and sha256 from projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv; order = curation rank; # 1–2 = canary within each section):

| # | asset | file | bytes | sha256 | A-0016 r4 §3 row | Adobe Category (§3A) | keywords: count, first … last |
|---|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1014 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | 8732894 | b7617fd6601070953257b629cc9131502fe05c8378c87bf73450b89a064bcd75 | 6 | Food | 31, "surreal" … "summer" |
| 2 | PS-MAIN-A-1020 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | 8025762 | 90c6912ba532e2d0d0e7e21df7e9f5e241405430857da5b9ea97dcfdea19a680 | 10 | The environment | 30, "solar panel" … "concept" |
| 3 | PS-MAIN-A-1011 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | 7932147 | e6795b29f1cdecfb9c39dca1a8d1896d9fd2b82ec68a5ede73fcdeb9efca9500 | 3 | Business | 32, "graduation cap" … "still life" |
| 4 | PS-MAIN-A-1016 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | 7956474 | d9b0f2987a445cc9e9ccdf3e298eb0e131f94a956c5fd00d05e3cb49bd5999c7 | 7 | States of mind | 31, "pear" … "fall" |
| 5 | PS-MAIN-A-1019 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | 9215991 | 82fe761b449eb83af2f93b5da77e3766c42084523f757a1005ef187452750a42 | 9 | Plants and flowers | 30, "lettuce" … "square" |
| 6 | PS-MAIN-A-1009 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | 8126083 | b47c4814d40ff046b790fb1d53b07ce91269686a8f1bced6e917cb6338166a07 | 2 | Plants and flowers | 32, "peonies" … "vertical" |
| 7 | PS-MAIN-A-1022 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | 8249700 | 4ced95b13e000ec57a963cd9cbec73b2106b6f25b8893b03f361580f0924c922 | 11 | States of mind | 29, "light bulb" … "home lighting" |
| 8 | PS-MAIN-A-1026 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | 7961028 | b0940f671221c1ae49af6e8a338ce2c635aaa3ba9fdf67d1598c862262decb1a | 13 | Graphic resources | 30, "bokeh" … "banner" |
| 9 | PS-MAIN-A-1008 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | 11439426 | 956ff6981938ce87b0aeb3ace34875644b1779bb9b133109aa964980648a99cb | 1 | Plants and flowers | 29, "ranunculus" … "botanical" |
| 10 | PS-MAIN-A-1013 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | 8258482 | 646eb7144ba73ef00a76a138498eaf5a49cdda2061c4ce45b894d400d514ef71 | 5 | Lifestyle | 29, "tassel" … "still life" |

E9 size reference values (derived from the table bytes; decimal MB / binary MiB at 1 and 2 decimals): #1 8.7 / 8.3, 8.73 / 8.33; #2 8.0 / 7.7, 8.03 / 7.65; #3 7.9 / 7.6, 7.93 / 7.56; #4 8.0 / 7.6, 7.96 / 7.59; #5 9.2 / 8.8, 9.22 / 8.79; #6 8.1 / 7.7, 8.13 / 7.75; #7 8.2 / 7.9, 8.25 / 7.87; #8 8.0 / 7.6, 7.96 / 7.59; #9 11.4 / 10.9, 11.44 / 10.91; #10 8.3 / 7.9, 8.26 / 7.88. For any other shown precision, apply the E9 size rule to the table bytes.

facts relied on (all VERIFIED in registers/FACTS.md and unexpired on 2026-11-21; statements as quoted in M-0002 r6, M-0003 r5 and M-0004 r5):
- Adobe Stock: F-0011 T6-01 (Contributor Portal upload by Browse or drag-and-drop; source page used for the entry route); F-0008 #2 (gen-AI checkbox required), #3, #7, #11 (no gen-AI as Illustrative Editorial), #13 (photorealistic AI as Photos); F-0010 #2 (title ≤ 70), #3/#5 (≤ 49/50 keywords; first 10 most important), #6 (one language); F-0125 (category names); F-0127 (a) (Category is required portal metadata; Sensei suggests a category and the contributor changes it via a drop-down); F-0105, F-0106 (limits exist, no numbers published); F-0111 (before submission files can be permanently deleted in Uploaded Files; not after submission).
- Dreamstime: F-0016 T6-21 (website upload, https://www.dreamstime.com/upload, "Start uploading"; derived, known limitation) and T6-14 ("Unfinished" before data is completed); F-0013 #3, #6 (AI statement in the description), #4 (AI category mandatory), #7; F-0116 (English; Generative AI category; AI statement; all keywords apply); F-0015 #1 (English); F-0129 (no published length/count limits); F-0130 (three category fields; AI pre-suggests categories; tabs RF commercial / RF no keywords / Editorial; 2020 source); F-0113, F-0114 (quota hedged, no numbers); F-0118 (pending files can be edited or deleted until allocated to a reviewer; manual deletion from Unfinished not found).
- 123RF: F-0021 (web form; source page gives the DR-0103(1) route); F-0076 #4 (account approved after a valid ID and the initial 10 images pass); F-0018 #2 (AI content only in "AI Generated Images"), #6; F-0019 #1, #2; F-0123 (English); F-0131 (≥ 7 keywords; description and keywords required for review; no title field found); F-0132 (License Type 'Commercial'); F-0120, F-0121 (no limits found); F-0124 (keywords editable only while pending; Pending/Draft deletion not found).
- Not VERIFIED and not relied on: any 123RF AI checkbox; the 123RF contributor agreement terms (F-0056, F-0060, F-0064). If either appears → STOP.

backup / export (read-only, recorded in the RUNLOG for each section before any write):
- Source side: nothing changes. The files stay in Drive 03-final; sha256 values are in the table and the provenance CSV.
- Agency side:
  - the full contents of the uploaded / not-submitted area: every item's file name, its state, and any size or dimensions shown (DR-0107 Q-?4);
  - any metadata already present on each of the 10 files (title, description, keywords, category, tab, licence, flags), with exact text;
  - the number of items in the submitted / in-review (pending-review, waiting-for-review) list;
  - whether any listed file name appears in that list or the portfolio.
- This record is the rollback reference: it gives the state before this run.

expected before (preconditions; checked at check-in and in each section's preflight):
- E1: status APPROVED by ORCH-PS-MAIN (L5§3.1); the approval is less than 72 h old (L5§3.4); the checksum matches (P-OPS§2.1).
- E2: Chrome is open and signed in to the agency's contributor account for the section being run. The Operator does not sign in.
- E5: no quota, submission-limit, upload-limit, review-queue or account warning is shown.
- E6: none of M-0002, M-0003 or M-0004 is running at the same time as this manifest.
- E9 (per section): the Principal himself uploaded exactly the 10 file names in the file list, and none is submitted (record: DR-0108 for Adobe Stock; DR-0111(1) for Dreamstime and 123RF; cite the ID in the RUNLOG). The portal side is checked read-only in each section's E9 check:
  - the uploaded / not-submitted area holds exactly these 10 file names and nothing else, each once (DR-0107 Q-?1 B);
  - none of the 10 is submitted, in review, or in the portfolio;
  - Size rule (DR-0107 Q-?2 B): record every size and dimension shown. A shown size matches only if it equals the table bytes rounded to the shown precision in decimal MB (bytes ÷ 10^6) or binary MiB (bytes ÷ 2^20). A non-matching size, a size in any other unit, or any doubt → STOP. Dimensions are recorded only. If no size is shown, record "no size shown"; E9 then rests on names and state only (DR-0109 FND-5).
  - Any missing, renamed, duplicate or other file, or any listed file submitted → STOP.
- Not used here, and why (derived): E3 (sha256 staging record), E4 as a separate check, E7 (near-duplicate confirmation) and the selection guard belong to upload and submission. This manifest uploads and submits nothing, and the files' identity in each portal rests on the E9 names, state and sizes. The R3 submission manifests keep E3, E4, E7 and the selection guard unchanged (DR-0111(3)).

canary (inside each section; brief "first 2 files"; L5§4.1): files # 1–2 are entered, saved and given the saved-state check first. Continue with # 3–10 only if both pass and nothing was submitted. The final check then covers all 10.

== SECTION A — Adobe Stock (field rules, E9 check and stops as in M-0002 r6) ==

A field rules (for every file; F-0008, F-0010, F-0125, F-0127 (a); DR-0093, DR-0094):
- Covered fields. Each must end holding exactly the value below. If a covered field already holds other text (for example an auto-suggestion), record that text in the RUNLOG and replace it.
  - asset type: Photos (F-0008 #13);
  - "Created using generative AI tools": ticked (F-0008 #2);
  - title = the A-0016 r4 §3 title, exactly (≤ 70, F-0010 #2);
  - keywords = the A-0016 r4 §3 keywords, all of them, in the given order, and no others (counts in the file list; within F-0010 #3/#5);
  - Category: select in the portal's Category drop-down the exact name in the file list's "Adobe Category" column (A-0016 r4 §3A; F-0125). Match is exact and case-sensitive.
    - This name overrides any category Sensei suggests or pre-selects (F-0127 (a)).
    - Name not offered, or only a variant offered → STOP.
  - language: English, if asked (F-0010 #6; DL-PS-2§2.4).
- Leave as they are:
  - "fictional people/property": unticked (F-0008 #3; no people or property, A-0014 r1);
  - releases: none attached (F-0008 #7);
  - Editorial / Illustrative Editorial: not selected (F-0008 #11; DL-PS-2§4.1).
- Any other field (e.g. a description):
  - optional and blank, unticked or unselected → leave it so and list it in the RUNLOG;
  - STOP if it is required to proceed, comes pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price.

A actions:
A1. Chrome → open https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html (source of F-0011 T6-01; DR-0089 FND-1). On that page, follow its link to the Adobe Stock Contributor Portal in the signed-in session, then open Uploaded Files. Record each resulting URL in the RUNLOG. Page not reachable at that URL, a redirect to an unrelated page, or no link to the Contributor Portal → STOP. Never search.   reversible: yes (read-only)
A2. Preflight: check E1, E2, E5, E6, cite DR-0108 for E9, and record the backup/export state.   reversible: yes (read-only)
A3. E9 check (read-only): Uploaded Files holds exactly the 10 file names and nothing else, each once, none submitted. Record every size and dimension shown; apply the E9 size rule. Any failure → STOP.   reversible: yes (read-only)
A4. Canary: for files # 1–2 (rows 6 and 10), enter the fields under "A field rules": #1 Food; #2 The environment. Then apply H3 (press a save control if one is offered).   reversible: yes (metadata editable before submission; files deletable in Uploaded Files before submission, F-0111)
A5. Saved-state check for files # 1–2 (read-only): open another file in Uploaded Files, then reopen each of # 1–2. Check:
    - title exactly as A-0016 r4;
    - the full keyword list, keyword by keyword and in order (#1 31; #2 30);
    - Category exactly the §3A name;
    - AI box ticked; type Photos;
    - no editorial, no releases, fictional people/property unticked.
    Also check that # 1–2 are still in Uploaded Files, unsubmitted, and that the submitted / in-review count is unchanged.
    A value not persisted → STOP (H3). A mismatch or a submitted item → STOP.   reversible: yes (read-only)
A6. Remainder: for files # 3–10 (rows 3, 7, 9, 2, 11, 13, 1, 5), enter the fields as in A4, with the Category from the file list (#3 Business, #4 States of mind, #5 Plants and flowers, #6 Plants and flowers, #7 States of mind, #8 Graphic resources, #9 Plants and flowers, #10 Lifestyle). Apply H3 after each file.   reversible: yes (as A4)
A7. Final read-only check of every filled field for all 10 files against A-0016 r4 §3 / §3A: as in A5, with keyword counts and first/last keywords from the file list. Also check:
    - Uploaded Files still holds exactly these 10, all unsubmitted;
    - the submitted / in-review count equals the backup record.
    Record each file's fields in the RUNLOG. Any mismatch, missing value or submitted item → STOP.   reversible: yes (read-only)

A extra stops (from M-0002 r6, beyond the common stops):
- the AI checkbox, the asset-type field or the Category drop-down cannot be found;
- the portal renames a file or asks for a rename;
- any message about colour profile, C2PA or content credentials.

== SECTION B — Dreamstime (field rules, E9 check and stops as in M-0003 r5) ==
Start only after Section A ended with A7 passed.

B names (exact and case-sensitive; any variant, including spacing, punctuation or case → STOP):
- submission tab: 'RF commercial' (F-0130; DR-0102 Q-?1);
- AI category: exactly one of
  - 'Illustrations and Clip Art/AI-generated' (F-0013 #4), or
  - 'Illustrations & Clipart/Generative AI' (F-0116 / F-0130) (DR-0102 Q-?2);
  - If the portal shows a parent selector and a child selector, the parent + child that join with '/' to exactly one of these strings count as a match (DR-0103(2)).
  - Anything else, or both strings offered at once → STOP.

B field rules (for every file; DR-0100(1), DR-0102, DR-0103):
- Submission tab: if tabs are shown, select the tab named exactly 'RF commercial'; missing or variant → STOP. No tabs shown → select nothing and record "no tabs shown". Never select 'RF no keywords' or 'Editorial' (DL-PS-2§4.1). If selecting the tab submits or queues anything → STOP (H2).
- Covered fields. Each must end holding exactly the value below. If a covered field already holds other text, record that text in the RUNLOG and replace it.
  - title = the A-0016 r4 §3 title, exactly (F-0015 #1, F-0116; F-0129);
  - description = the A-0016 r4 §3 description, exactly, ending "AI-generated image." (F-0013 #3, #6; F-0116);
  - keywords = the A-0016 r4 §3 keywords, all of them, in order, and no others (F-0116, F-0129);
  - first category field = the AI category (see "B names"). If it is pre-filled with any other category, replace it.
- Second and third category fields: they must end empty (DR-0100(1)). Handle them after the first, in this order (DR-0103(3)):
  1. Clear any pre-filled suggestion and record the cleared values. If a field is marked required, or refuses to clear → STOP.
  2. Then check that both show empty, with no required-field message and no "more than one category" message. Any such message, or a field that refills → STOP.
- Model or property release: none (F-0013 #7). Editorial: not selected.
- Any other field (e.g. exclusivity, extended licences):
  - optional and blank, unticked or unselected → leave it and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type or price (the tab and category fields above are the only exceptions).

B actions:
B1. Chrome → open https://www.dreamstime.com/upload (F-0016 T6-21 source) in the signed-in session and click the page's "Start uploading" button. Record the resulting URL. Then open the area where uploaded, not yet submitted files appear ("Unfinished" or equivalent, F-0016 T6-14) only through the links on these pages. Select no file and upload nothing (H4). URL not reachable, a redirect to an unrelated page, no "Start uploading" button, or the area cannot be reached without searching → STOP.   reversible: yes (read-only)
B2. Preflight: check E1, E2, E5, E6, cite DR-0111(1) for E9, and record the backup/export state.   reversible: yes (read-only)
B3. E9 check (read-only) in that area: exactly the 10 file names and nothing else, each once, none submitted. Record every size and dimension shown, or "no size shown"; apply the E9 size rule. Any failure → STOP.   reversible: yes (read-only)
B4. Canary: for files # 1–2 (rows 6 and 10), apply "B field rules": tab, title, description, keywords, first category field, then clear-then-check fields 2–3. Then apply H3.   reversible: yes (metadata editable before submission; F-0118: pending files editable or deletable until reviewer allocation)
B5. Saved-state check for files # 1–2 (read-only): leave each file's form (open another file or return to the list), then reopen it. Check:
    - tab 'RF commercial', or "no tabs shown" recorded;
    - title, and description including "AI-generated image.", exactly (#1 "Surreal orange half with a kiwi interior on a teal background"; #2 "White model house with a solar panel on a wooden desk");
    - the full keyword list in order (#1 31; #2 30);
    - first category field = an accepted AI-category string (or matching parent + child); fields 2–3 empty;
    - no release, not editorial.
    Also check that # 1–2 are still in the not-submitted area and that the waiting-for-review count is unchanged.
    A value not persisted → STOP (H3). A mismatch or a submitted item → STOP.   reversible: yes (read-only)
B6. Remainder: files # 3–10 (rows 3, 7, 9, 2, 11, 13, 1, 5) as in B4, applying H3 after each file.   reversible: yes (as B4)
B7. Final read-only check of every filled field for all 10 files against A-0016 r4 §3, as in B5, with keyword counts and first/last keywords from the file list. Also check:
    - the not-submitted area still holds exactly these 10;
    - the waiting-for-review count equals the backup record.
    Record each file's fields, which AI-category string was offered (single value or parent + child), whether tabs were shown, and any cleared suggestions. Any mismatch, missing value or submitted item → STOP.   reversible: yes (read-only)

B extra stops (from M-0003 r5, beyond the common stops):
- neither accepted AI-category string is offered, only a variant is offered, or both are offered at once;
- the portal requires more than one category, marks field 2 or 3 required, or a field 2–3 suggestion cannot be cleared or refills;
- tabs are shown but none is named exactly 'RF commercial';
- the description field is missing or truncates the AI statement, or any field truncates or rejects the A-0016 r4 value (F-0129);
- a message about people, weekly limit, colour profile, C2PA or content credentials;
- a file is renamed or a rename is requested.

== SECTION C — 123RF (field rules, E9 check and stops as in M-0004 r5) ==
Start only after Section B ended with B7 passed.

C names (exact and case-sensitive; any variant → STOP):
- category "AI Generated Images" (F-0018 #2);
- License Type 'Commercial' (F-0132);
- navigation (DR-0103(1)), in this order:
  1. account menu via the username;
  2. the item labelled exactly 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe; the only tolerated variant);
  3. 'Upload Content';
  4. 'Photos / Illustrations'.

C field rules (for every file; DR-0100(2), DR-0102 Q-?3):
- Covered fields. Each must end holding exactly the value below. If a covered field already holds other text, record that text in the RUNLOG and replace it.
  - title: only if a title field is shown, the A-0016 r4 §3 title exactly. If none is shown, record "no title field"; this is not a stop (F-0131);
  - description = the A-0016 r4 §3 description, exactly (required, F-0131; English, F-0123). No description field → STOP;
  - keywords = the A-0016 r4 §3 keywords, all of them, in order, and no others (≥ 7, F-0131; F-0019 #1, #2; F-0123);
  - category = "AI Generated Images" (F-0018 #2); not offered exactly → STOP;
  - License Type = 'Commercial' (F-0132). Field not shown, or 'Commercial' not offered exactly → STOP. Never 'Editorial'.
- Model or property release: none (F-0018 #6). Editorial: not selected.
- Any other field (e.g. an AI checkbox, exclusivity, other licence options, an agreement tick):
  - optional and blank, unticked or unselected → leave it and list it in the RUNLOG;
  - STOP if it is required, pre-filled or pre-ticked, or concerns AI, exclusivity, editorial, releases, licence type, price or the contributor agreement (License Type above is the only licence exception).

C actions:
C1. Chrome → open https://www.123rf.com/ in the signed-in session, then follow "C names" navigation 1–4 (DR-0103(1); F-0021 source page). Record each URL and the exact dashboard label shown. Not signed in, a control absent or labelled otherwise, or anything else → STOP. Never search; upload nothing (H4).   reversible: yes (read-only)
C2. Preflight: check E1, E2, E5, E6, cite DR-0111(1) for E9, and record the backup/export state. Also record the account approval / ID state as displayed (F-0076 #4). A notice that an ID upload is pending or required, or that the account cannot submit → STOP (as M-0004 r5 E8). The Operator never handles ID documents.   reversible: yes (read-only)
C3. E9 check (read-only) in the upload area of that flow: exactly the 10 file names and nothing else, each once, none submitted. Record every size and dimension shown, or "no size shown"; apply the E9 size rule. Any failure → STOP.   reversible: yes (read-only)
C4. Canary: for files # 1–2 (rows 6 and 10), apply "C field rules": title if shown, description, keywords, category, License Type. Then apply H3.   reversible: yes (metadata editable before submission per DR-0111(2); F-0124: keywords editable while pending; a value that cannot be edited or kept → STOP)
C5. Saved-state check for files # 1–2 (read-only): leave and reopen each file. Check:
    - title (or "no title field" recorded);
    - description exactly;
    - the full keyword list in order (#1 31; #2 30);
    - category exactly "AI Generated Images";
    - License Type exactly 'Commercial';
    - no release, not editorial.
    Also check that # 1–2 are still in the upload area, unsubmitted, and that the submitted / pending-review count is unchanged.
    A value not persisted → STOP (H3). A mismatch or a submitted item → STOP.   reversible: yes (read-only)
C6. Remainder: files # 3–10 (rows 3, 7, 9, 2, 11, 13, 1, 5) as in C4, applying H3 after each file.   reversible: yes (as C4)
C7. Final read-only check of every filled field for all 10 files against A-0016 r4 §3, as in C5, with keyword counts and first/last keywords from the file list. Also check:
    - the upload area still holds exactly these 10, unsubmitted;
    - the submitted / pending-review count equals the backup record;
    - the account approval / ID state is unchanged.
    Record each file's fields and whether a title field was shown. Any mismatch, missing value or submitted item → STOP.   reversible: yes (read-only)

C extra stops (from M-0004 r5, beyond the common stops):
- the category or License Type is not offered exactly;
- the description field is missing, or any field truncates or rejects the A-0016 r4 value;
- an ID-pending, ID-required or cannot-submit notice;
- any agreement prompt, or a message about agreement, ID verification, colour profile, C2PA or content credentials;
- a file is renamed or a rename is requested.

pacing / quotas: no files are uploaded or submitted, so the submission quotas (F-0105, F-0106, F-0113, F-0114, F-0120, F-0121) are not consumed. Any limit, quota or account message is still a stop (L5§4.3). One agency at a time; no other account is used (DL-PS-2§3.3).

expected after / verification (per section, checked in A7 / B7 / C7):
- the 10 files are in the agency's uploaded / not-submitted area, each carrying exactly the A-0016 r4 metadata under that section's field rules, saved where the portal offers save;
- the submitted / in-review list has the same count as in the backup record (+0);
- no warnings were shown.

rollback plan:
- All actions are reversible. Before submission, metadata stays editable and the files stay unsubmitted and not public (DR-0111(2)):
  - Adobe: files can be permanently deleted in Uploaded Files before submission (F-0111);
  - Dreamstime: pending files can be edited or deleted until a reviewer is allocated; manual deletion from Unfinished was not found (F-0118);
  - 123RF: keywords editable while pending; deletion of Pending/Draft items was not found (F-0124).
- Rollback = leave everything as it is and report the state to ORCH-PS-MAIN, with the backup/export record as the "before" reference. The Operator deletes nothing and reverts nothing under this manifest; any deletion or bulk revert needs its own manifest and gate.
- The source files are never touched.

common stop conditions (beyond P-OPS§4; apply in every section):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, submission limit, upload limit, review queue or account standing;
- (c) any sign-in, 2FA or CAPTCHA prompt;
- (d) a form field outside the section's field rules that is required, pre-filled or pre-ticked, or that concerns AI, exclusivity, editorial, releases, licence type or price (DR-0088 Q-?3);
- (e) any variant of a name this manifest fixes (file names, category, tab, licence, navigation labels);
- (f) E9 not met: a missing, renamed or duplicate file; any other file in the area; a listed file already submitted; or a shown size that does not meet the E9 size rule;
- (g) a file count other than exactly 10 in the uploaded / not-submitted area;
- (h) H1–H3 triggers: auto-submit, publish or review-queue behaviour; a submit confirmation or review prompt; a field that cannot be saved without submitting; any change in the submitted / in-review count;
- (i) an entry page not reachable at its named URL, a redirect to an unrelated page, or a missing route control (never search);
- (j) any doubt.

RUNLOG requirements (P-OPS§5; filed by ORCH under projects/PS-MAIN/runs/PS-MAIN-M-0005__run-<n>-<UTC timestamp>-runlog__r1.md):
- header: started / ended, environment (Principal's Chrome), operator model, manifest ID, revision and checksum, and the approval line;
- per section (A, B, C):
  - the URLs reached;
  - the E9 record DR cited (DR-0108 or DR-0111(1));
  - the backup/export record: the full area contents, sizes and dimensions or "no size shown", pre-existing metadata, and the submitted / in-review count;
  - for each file: every field entered and its final value; any pre-filled value replaced or cleared; whether a save control was offered and its exact label, or "no save control; relying on portal retention"; the saved-state result;
  - every optional field left blank;
  - the counts before and after;
  - Dreamstime only: tab shown or "no tabs shown", which AI-category string was offered and in what form;
  - 123RF only: title field shown or not, and the approval / ID state;
  - any message about colour profile, C2PA or metadata;
- per action: # | target | result | evidence;
- canary verdict per section; totals ok / failed / skipped; deviations; halted: no | yes (reason, section, file, the exact text shown, state left in, sections not started); rollback performed: no (by design).

checksum: sha256:9b17a224d87794ad406decbf688b3c8f2fbc7c7c286336292b14eea9c077f89a
approvals: DRAFT — awaiting ORCH-PS-MAIN
=== END MANIFEST ===
