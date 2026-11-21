---
id: PS-MAIN-A-0017
title: Canary submission package — 10 images × Adobe Stock, Dreamstime, 123RF
task: PS-MAIN-T-0020
revision: r9
rule set: RS-PS-08@1.0.0
risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → DR-0089; A1 audit PS-MAIN-T-0020 r2 (PASS-WITH-MINORS) → DR-0091; A2 audit PS-MAIN-T-0020 r3 (PASS-WITH-MINORS) → DR-0093; DR-0097 (F-0125, F-0127 VERIFIED); A1 audit PS-MAIN-T-0020 r4 (PASS-WITH-MINORS); DR-0098 (Principal category decisions; A-0016 r4); DR-0094; DR-0096, DR-0099 (quota, withdrawal and metadata-limit facts VERIFIED); DR-0100, DR-0102 (M-0003/M-0004 r3 rulings and ANSWERS); DR-0101 (A-0016 r4 accepted; M-0002 r5 review plan); A1 audit PS-MAIN-T-0020 r5 (M-0002 r5, PASS-WITH-MINORS); A2 audit PS-MAIN-T-0020 r5 (M-0002 r5, PASS; Codex); A1 audit PS-MAIN-T-0020 M-0003/M-0004 r3 (PASS-WITH-MINORS) → DR-0103; DR-0076, DR-0083–DR-0087; A-0014 r1, A-0015 r1, A-0016 r2 (PASS, DR-0087) and A-0016 r4 (§3 unchanged; §3A Category; accepted DR-0101); DR-0105 (approval of M-0002 r5, lapsed with r6, L5§3.4); RUNLOG PS-MAIN-M-0002 run 1 (20261121T154913Z, halted at check-in); DR-0106, DR-0107 (Principal uploads the 10 files himself; E9; QBATCH answers); M-0002 r6 (supersedes r1–r5); A1 audit PS-MAIN-T-0020 r6 (M-0002 r6, PASS-WITH-MINORS); A2 audit PS-MAIN-T-0020 r6 (M-0002 r6, PASS; issue #32); A2 audit PS-MAIN-T-0020 M-0003/M-0004 r4 (PASS; issue #31); DR-0108 (record of the Principal's Adobe upload, E9); DR-0109 (A1 r6 Minors handled); DR-0110 (M-0002 r6 accepted for approval; M-0003/M-0004 to be revised to the Principal-upload pattern); M-0003 r5, M-0004 r5 (supersede r1–r4); DR-0111; DR-0112 (AM-0017 ratified; approval of M-0002 r6, lapsed with r7, L5§3.4); RUNLOG PS-MAIN-M-0002 run 2 (20261121T203133Z, halted at action 3, E9); DR-0113 (fixes for M-0002 r7); M-0002 r7 (supersedes r1–r6)
status: SUBMITTED (not accepted; the executor does not accept its own work, K§2.4)
---

# PS-MAIN-A-0017 r9 — Canary submission package

## 00000000 M-0002 r6 → r7 after run 2 stopped (DR-0113; changes only in M-0002 r7 and this file)

Run 2 of M-0002 r6 halted at action 3 (RUNLOG 20261121T203133Z). Uploaded Files held 13 items: the 10 listed files plus 3 project KEEP files that the Principal had uploaded. The portal was in Ukrainian ('/ua/'), so the Category names were not the F-0125 English names. A site-wide AI banner was shown, and the portfolio held 22 existing items. Nothing was edited, selected, submitted or deleted. DR-0113 sets the fixes. The r7 file is new; r6 is not edited.

| Item | Answer | What changed in M-0002 r7 |
|---|---|---|
| DR-0113(1) three named untouched files | DONE | New "untouched files" line naming U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg and U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg. They are never labelled, selected or submitted, and they are recorded. E9 and action 3 now require exactly the 10 listed names plus exactly U1–U3 (13 items) and nothing else, none submitted; any missing, renamed, duplicate or other file → STOP. Selection guards (actions 6, 11) and submit re-confirmations (actions 7, 12) explicitly confirm that none of U1–U3 is selected. Actions 4 and 9 say U1–U3 are not labelled. Canary verification (action 8) checks that U1–U3 are still unsubmitted and untouched. Post-verify (action 13): Uploaded Files holds exactly U1–U3 afterwards (13 → 3). Backup/export, expected after, rollback ("never touched") and stops (e), (f), (j), (p) are updated, and a new stop (r) is added. The size rule is unchanged for the 10 files, with "no size shown" recorded (run 2 found none). Sizes shown for U1–U3 are recorded only. |
| DR-0113(2) English locale | DONE | New "portal language" line (a derived navigation step, DR-0113). Every Contributor Portal page is opened with the '/en/' segment; a '/ua/' or other locale segment is replaced by '/en/' (e.g. https://contributor.stock.adobe.com/en/uploads). Action 1 applies this to the URL reached from the help-page link and records each '/en/' URL. Actions 4 and 9: Category names not shown exactly as the F-0125 English names → STOP; no translation mapping. New stop (q). |
| DR-0113(3) uploads banner | DONE | Stop (b) adds an exception: the site-wide uploads banner warning against AI titles that suggest real newsworthy events is recorded (full text) in the backup/export record and action 2, and it is not a stop. Any AI message that names or follows one of these files remains a STOP. Expected after lists the banner text. |
| DR-0113(4) risk basis | DONE | "first submissions to this account" is replaced by "first submissions of this project's AI content to the account (22 existing portfolio items, run 2)". R3 / PRINCIPAL is unchanged (K§6.2). |
| DR-0113(5) / header | DONE | The header names r7, which supersedes r1–r6. The r6 approval (DR-0112) lapsed with this change (L5§3.4); re-approval under AM-0017 only after A1 + A2. Refs add A1/A2 r6, DR-0108–DR-0113, the run-2 RUNLOG and AM-0017; the package reference is A-0017 r9. Approvals: "DRAFT — awaiting audits (AM-0017)". |

Nothing else changed in M-0002 r7. The file rows, facts, field rules (fields, values and Category names), E1–E8, Route W, the canary order (label, check, select, submit #1–2; verify; then #3–10), pacing, similar content and the IRREVERSIBLE labels are as in r6. M-0003 r5 and M-0004 r5 are unchanged.

## 0000000 M-0003 / M-0004 r4 → r5: Principal-upload pattern of M-0002 r6 (DR-0110; changes only in M-0003 r5, M-0004 r5 and this file)

M-0003 r4 and M-0004 r4 passed A2 (issue #31) but still had the Operator upload the files through the browser file chooser. The Chrome tool cannot do that for files over 3.8 MB (M-0002 run-1 RUNLOG; DR-0106), so both would predictably stop at the file picker. DR-0110 directs a revision to the DR-0106/DR-0107 pattern. The r5 files are new; r4 is not edited.

| Item | Answer | What changed in M-0003 r5 and M-0004 r5 |
|---|---|---|
| DR-0110 / DR-0106 upload route | DONE | Operator uploads removed (r4 actions 3 and 8), and so is the file-chooser / web-form stop (r4 stop (j)). New "upload route" line and source-artifacts note: the Operator uploads nothing. New precondition E9: before the run, the Principal himself has uploaded exactly the 10 listed file names into the upload area. Dreamstime: "Unfinished" or the equivalent area where uploaded, not yet submitted files appear (F-0016 T6-14), via the website upload (F-0016 T6-21). 123RF: the area of the Upload Content flow, reached by the DR-0103(1) route, where uploaded, not yet submitted files appear, via the web form (F-0021). F-0016 T6-21 and F-0021 are annotated as the routes the Principal uses. Action 1 adds "the Operator uploads nothing and selects no file". |
| E9 record (A1 r6 FND-2; DR-0109) | DONE | E9 states that the Orchestrator records the Principal's upload in a DR before approval and that the approval DR cites it. The Operator reads "the E9 record DR cited in the approval DR" and cites its ID in the RUNLOG. No such DR, or no citation → STOP (in E9, action 2 and stop (j)). |
| DR-0107 Q-?1 B | DONE | New read-only action 3 (E9 check): the upload area holds exactly these 10 names and nothing else, each once, none submitted. Any missing, renamed, duplicate or other file → STOP. |
| DR-0107 Q-?2 B | DONE | E9 size rule as in M-0002 r6: record every size and dimension shown. A shown size matches only if it equals the table bytes rounded to the shown precision in decimal MB or binary MiB. Otherwise, another unit, or any doubt → STOP. Dimensions are recorded only. No size shown → record "no size shown"; E9 then rests on names and state (A1 r6 FND-5 made explicit). The same 40 derived reference values as M-0002 r6 (recomputed). |
| DR-0107 Q-?3 A | DONE | New selection guards, action 6 (#1–2) and action 11 (#3–10): select only those files and confirm exactly 2 (then 8) selected items with those names. Submit actions 7 and 12 re-confirm the selection immediately before submitting. The portal cannot submit a selection, or another count or name → STOP (new stop (s) in both manifests; (a)–(r) keep their r4 meanings except (e), (f), (h), (j)). |
| A1 r6 FND-1 lesson | DONE | Action 2 explicitly checks E2, E3, E4, E5, E6, E7 and E9 (M-0003; E8 not used) and E2–E9 (M-0004; E8 via action 2b). For E3 it checks that the sha256 record exists, lies within the window and matches 10/10. For E7 and E9 it checks that the DRs exist and cites their IDs. |
| DR-0107 Q-?4 A (consequential) | DONE | E4 covers only the submitted / waiting-for-review list and online items (Dreamstime) or the submitted / pending-review list and portfolio (123RF); the upload area is governed by E9. Backup/export records the full upload-area contents (names, state, any size or dimensions shown). Stop (e) counts: "10 present in the upload area before labelling; 2 then 8 submitted". Stop (f) is restated for the E9 check. Slot (j) is reused for "E9 not met". Stop (h) follows E4. Rollback before submit: the files stay in the upload area, unsubmitted (not public); the Operator does not delete them (Dreamstime: manual deletion from Unfinished not found, F-0118; 123RF: Pending/Draft deletion not found, F-0124); report. Post-verify: submitted +10, upload area −10 (empty). |

Consequential edits in M-0003 r5 and M-0004 r5:
- Actions are renumbered 1–13: 1 entry route; 2 preflight; (M-0004: 2b approval / ID state, unchanged); 3 E9 check; 4 labelling #1–2; 5 pre-submit check; 6 selection guard; 7 submit (IRREVERSIBLE); 8 canary verification (now also checks that #3–10 are still unsubmitted in the upload area); 9 labelling #3–10; 10 pre-submit check; 11 selection guard; 12 submit (IRREVERSIBLE); 13 post-verify.
- Cross-references follow the new numbering: post-verify "as in action 8", the canary line, stop (p) names actions 7 and 12, rollback "before actions 7 and 12".
- "Expected after" and the RUNLOG list add the E9 record DR ID, the upload-area contents and sizes at action 3, and the confirmed selections.
- M-0003 notes that E8 is not used.
- M-0004: the F-0021 note "each upload round (2, then 8) stays under 10" is replaced. RF-4e remains advice, not a limit. How the Principal splits his own upload is outside the manifest, and E9 checks only the result. The pacing line now says that submission runs in rounds of 2 and 8.
- The header, refs and status name r5, which supersedes r1–r4. Refs cite DR-0106, DR-0107, DR-0109 and DR-0110, the M-0002 r6 pattern, A1 r6, A2 M3M4-r4 and the run-1 RUNLOG. The package listing points to A-0017 r8.
- Approvals: "DRAFT — awaiting Principal".

Nothing else changed:
- file rows, facts (except the annotations above), the names lists, the field rules, E1–E3 and E5–E8, the metadata, the canary order (label, check, submit #1–2; verify; then #3–10), the M-0004 entry route and action 2b, pacing (except the M-0004 line above), and the IRREVERSIBLE labels are as in r4;
- M-0002 r6 is unchanged (accepted for approval, DR-0110).

## 000000 M-0002 r5 → r6 after run 1 stopped (DR-0106, DR-0107; changes only in M-0002 r6 and this file)

Run 1 of M-0002 r5 halted at check-in (RUNLOG 20261121T154913Z): the Chrome connector was not connected, and its file_upload tool accepts at most 3.8 MB per call, while the files are 7.93–11.44 MB. No external action was taken. DR-0106 sets the route: the Principal uploads the 10 files himself. DR-0107 answers the r6 QBATCH (Q-?1 B, Q-?2 B, Q-?3 A, Q-?4 A).

| Item | Answer | What changed in M-0002 r6 |
|---|---|---|
| DR-0106 upload route | DONE | r5 actions 3 and 8 (Operator uploads) are removed, and so is stop (j) (file picker / drag-and-drop not operable). New precondition E9: before the run, the Principal himself has uploaded exactly the 10 listed file names into Uploaded Files by drag-and-drop from Drive 03-final. New "upload route" line and source-artifacts note: the Operator uploads nothing. F-0011 T6-01 is annotated as the route the Principal uses. |
| DR-0107 Q-?1 B | DONE | New read-only action 3 (E9 check): Uploaded Files holds exactly these 10 names and nothing else, each once, none submitted. Any missing, renamed, duplicate or other file → STOP. |
| DR-0107 Q-?2 B | DONE | E9 size rule: record every size and dimension shown. A shown size matches only if it equals the table bytes rounded to the shown precision in decimal MB (10^6) or binary MiB (2^20). Otherwise, another unit, or any doubt → STOP. Dimensions are recorded only. Derived reference values at 1 and 2 decimals are listed in E9. |
| DR-0107 Q-?3 A | DONE | New selection guards, action 6 (files #1–2) and action 11 (files #3–10): select only those files and confirm exactly 2 (then 8) selected items with those names. The submit actions 7 and 12 re-confirm the selection immediately before Submit. The portal cannot submit a selection, or another count or name → STOP (new stop (p)). |
| DR-0107 Q-?4 A | DONE | E4 now covers only the submitted / in-review list and the portfolio (the upload area is governed by E9). Backup/export records the full Uploaded Files contents (names, state, any size or dimensions shown). Stop (e) counts: "10 present in Uploaded Files before labelling; 2 then 8 submitted". Stop (f) is restated for the E9 check. Slot (j) is reused for "E9 not met". Rollback before submit: the files stay in Uploaded Files, unsubmitted; deletion is possible per F-0111 but is not done under this manifest; report. |

Consequential edits in M-0002 r6:
- Actions are renumbered 1–13: 1 entry route; 2 preflight (E2, E4–E7, backup); 3 E9 check; 4 labelling #1–2; 5 pre-submit check; 6 selection guard; 7 submit (IRREVERSIBLE); 8 canary verification (now also checks that #3–10 are still unsubmitted); 9 labelling #3–10; 10 pre-submit check; 11 selection guard; 12 submit (IRREVERSIBLE); 13 post-verify.
- Every cross-reference follows the new numbering: the T6-07 note, stop (n), rollback, canary line and RUNLOG list.
- Post-verify reconciles submitted +10 and Uploaded Files −10 (empty).
- "Expected after" names Uploaded Files. The RUNLOG list adds the E9 contents and sizes and the confirmed selections.
- A note says E8 is not used in this manifest.
- The header, refs and status name r6, which supersedes r1–r5. The r5 approval (DR-0105) lapsed with this change (L5§3.4). Refs cite DR-0105, DR-0106, DR-0107 and the run-1 RUNLOG.
- Approvals: "DRAFT — awaiting Principal".

Nothing else changed:
- file rows, facts, field rules, E1–E3 and E5–E7, metadata (Route W), the canary (label, check, submit #1–2; verify; then #3–10), pacing and the IRREVERSIBLE labels are as in r5;
- M-0003 r4 and M-0004 r4 are unchanged.

## 00000 Response to A1 M-0003/M-0004 r3 and A1 r5 (DR-0103; changes in M-0003 r4, M-0004 r4 and this file)

| Item | Sev. | Answer | What changed |
|---|---|---|---|
| M3M4-r3 FND-1 / DR-0103(1) | Minor | FIXED | M-0004 r4 entry route exactly as DR-0103(1): https://www.123rf.com/ (signed in) → account menu via the username → 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe) → 'Upload Content' → select 'Photos / Illustrations'; anything else → STOP (F-0021 source page; DR-0103(1)). Applied in the environment line, the F-0021 facts entry, "names" (new four-step navigation list; the apostrophe is the only tolerated variant), action 1 (also records the dashboard label shown), action 2b and stop (k). |
| M3M4-r3 FND-2 | Minor | FIXED | M-0003 r4 pacing: the "first-50 allowance" sentence is replaced. It now states what F-0113 says (hedged weekly limit, approval-rate scaling, full tier for the first 50 submissions) and marks as derived, not VERIFIED, that 10 files fall within the first 50 submissions so the scaling should not yet reduce the tier; F-0113 grants no number of files (F-0114). |
| M3M4-r3 FND-3 | Minor | FIXED | M-0003 r4 quotes F-0119 as registered ("disable at any time after six months; of recent files 30% may be disabled, 70% stay online six months from approval (C-6); …"). "Only after six months" is removed from the facts entry, action 6 and the rollback plan. |
| M3M4-r3 FND-4 | Minor | FIXED | This r6 lists M-0002 r5, M-0003 r4 and M-0004 r4 with checksums, current entry routes and approval status (§3). |
| M3M4-r3 FND-5 / DR-0103(2) | Note | FIXED | M-0003 r4: if the portal shows the category as a parent selector and a child selector, parent + child that join with '/' to exactly one of the two DR-0102 Q-?2 strings count as a match; anything else → STOP. Applied in "names", field rules, actions 4, 5 and 7, "expected after", the RUNLOG list and stop (l). |
| M3M4-r3 FND-6 | Note | FIXED | M-0003 r4 field rules give fields 2–3 an explicit order: (1) clear pre-filled suggestions (stop if a field is already marked required or will not clear); (2) then check that both are empty and that no required-field or more-than-one-category message is shown. Action 4 points to this order; stop (m) adds "marked required" and "refills". |
| M3M4-r3 FND-7 | Note | FIXED | M-0004 r4 rollback: "possible only through the routes in F-0124" → "via the routes in F-0124". |
| M3M4-r3 FND-8 | Note | deferred per DR-0103(5) | FACTS source-cell housekeeping (F-0016/F-0021) is for the next register pass; not in this task. |
| M3M4-r3 FND-9 | Note | FIXED | §4 OUTPUT below covers M-0003/M-0004 r2→r3 and r3→r4. |
| M3M4-r3 FND-10 | Note | FIXED | M-0003 r4 and M-0004 r4 refs add the A1 M-0003/M-0004 r3 audit, A1 r5, DR-0101 and DR-0103. |
| A1 r5 FND-1 | Minor | FIXED | §3 "Approvable now?" for M-0002 r5 names the completed A1 r5 and A2 r5 gates and cites DR-0101 for the A-0016 r4 acceptance, then the remaining steps (new E3 record, E7 in the approval DR, Principal approval by ID + checksum). |
| A1 r5 FND-4 | Note | FIXED | The §4 limitation on deletion now says: Adobe Stock deletion is possible only before submission (permanent delete in Uploaded Files), with no withdraw-from-review path (F-0111); per-agency positions for Dreamstime (F-0118) and 123RF (F-0124) are stated alongside. |

Consequential edits in M-0003 r4 and M-0004 r4 (needed for consistency, not new content): the header names r4; the status line says r4 supersedes r1–r3; the package reference and the "Package listing" line now point to this A-0017 r6 instead of the stale r5 note. Nothing else changed in M-0003 or M-0004: file rows, facts other than F-0119, E1–E8, other field rules and actions are as in r3. M-0002 r5 is unchanged (A1 r5: "needs no revision"). Approvals stay "DRAFT — awaiting Principal" in all three.

## 0000 Response to A1 r4 and DR-0098 (changes only in M-0002 r5 and this file)

| Item | Sev. | Answer | What changed |
|---|---|---|---|
| DR-0098 | — | DONE | M-0002 r5 takes Category values from A-0016 r4: file #5 A-1019 → Plants and flowers and file #10 A-1013 → Lifestyle (file table and action 10 list; #10 per ORCH answer to Q-?1, citing DR-0098). Every A-0016 r3 reference → A-0016 r4. The F-0125 names line now lists the 7 names used. |
| FND-1 | Minor | FIXED | Category PASS record: A-0016 r4 + T-0023 A1 audit, accepted per DR-0098 (category values), added next to the existing A-0016 r2 PASS for titles and keywords (M-0002 r5 source artifacts; §2 and §3 below). |
| FND-2 | Minor | FIXED | Action 7 and "expected after / verification" now check that Category shows the A-0016 r4 §3A name. |
| FND-3 | Note | FIXED | Category field rule: "exact, case-sensitive; any variant → STOP". |
| FND-4 | Note | FIXED | DR-0094 added to the refs line. |
| FND-5 | Note | FIXED | Pacing/quotas cites F-0105 (weekly limit and pending-moderation cap exist) and F-0106 (no numbers), next to F-0011. Rollback cites F-0111 (permanent delete in Uploaded Files before submission; none after). The three facts are listed under "facts relied on" and in refs. |
| T-0023 FND-5 | Note | FIXED | M-0002 r5 states that the A-0016 r4 CSV must not be uploaded as a CSV (names in a numeric column; F-0127 (b)) (ORCH answer to Q-?1). |

Nothing else changed in M-0002. The header, refs and status lines now name r5, which supersedes r1–r4 and cites DR-0098. Approvals stay "DRAFT — awaiting Principal". The file rows are unchanged apart from the category cells of #5 and #10.

## 000 Response to A2 r3 (DR-0093; changes only in M-0002 r4 and this file)

| FND | Sev. | Answer | What changed |
|---|---|---|---|
| FND-1 | Minor | FIXED | M-0002 r4 sets Adobe Stock Category for every file. Field rules and actions 4/9: select in the portal drop-down the exact name from A-0016 r3 §3A (names from F-0125; Category is required portal metadata and is changed via the drop-down, F-0127 (a)). The A-0016 r3 name overrides any Sensei pre-suggestion; a name absent from the drop-down → STOP. Pre-submit checks (actions 5/10) confirm the selected Category equals A-0016 r3. The file list has a new category column. Category is removed from the 'uncovered field' examples. Metadata source references now point to A-0016 r3 (titles and keywords unchanged from r2). |

Nothing else changed in M-0002. The header, refs and status lines now name r4, which supersedes r1–r3 and cites DR-0093 and DR-0097. E3 wording is unchanged. Approvals stay "DRAFT — awaiting Principal".


## 00 Response to A1 r2 (DR-0091; changes only in M-0002 r3 and this file)

| FND | Sev. | Answer | What changed |
|---|---|---|---|
| FND-2 | Minor | FIXED | M-0002 r3 quotes F-0011 T6-07 in full, including its Bridge scope. It also states that applying T6-07 to browser uploads is derived. Actions 6 and 11 now say "No explicit Submit control shown → STOP", with new stop (n). |
| FND-3 | Minor | FIXED | M-0002 r3 E3 and §1 of this file now use one window: "Orchestrator sha256 record of the 10 source files taken after the last manifest change and no more than 72 h before the run; all match". M-0003 r2 and M-0004 r2 are not revised now, because they wait for T-0021. Their E3 wording will follow the same window at their next revision. |
| FND-4 | Minor | FIXED | M-0002 r3 E7: the Principal's near-duplicate confirmation is recorded in the DR that records the approval of this manifest. The Operator cites that DR ID in its RUNLOG and stops if it is absent (stop m). The approvals line format is unchanged. |
| FND-1, FND-6 | — | deferred per DR-0091 | FND-1 (the 123RF route) goes into the M-0004 revision after T-0021. FND-6 (the FACTS source cells) is register housekeeping for the Orchestrator. |

Nothing else changed in M-0002. The only other edits are the header, refs and status lines, which now name r3.


## 0 Response to A1 r1 (P-EXEC§5.1; fix directions DR-0089)

| FND | Sev. | Answer | What changed (all three manifests unless named) |
|---|---|---|---|
| FND-1 | Major | FIXED | Every navigation step now names an exact URL taken from a FACTS source, and the Operator never searches. **M-0002 action 1:** https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html (canonical source of F-0011 T6-01), then that page's link to the Contributor Portal. **M-0003 action 1:** https://www.dreamstime.com/upload (canonical source of F-0016 T6-21), then its "Start uploading" button. **M-0004 action 1:** https://blog.123rf.com/how-to-upload-photos-or-illustrations (source of F-0021), then its link to the web upload form. None of the three portal or form URLs is itself a VERIFIED statement, so each manifest adds a stop: the page is not reachable at the named URL, redirects to an unrelated page, or has no such link or button. The Operator records the URL actually reached. M-0002's CSV-rules page is gone (see FND-6). |
| FND-2 | Minor | FIXED | Every "DR-0088 agreed handling" citation is replaced by DR-0089: rollback, IRREVERSIBLE submit steps, the 123RF web form, Dreamstime T6-21. |
| FND-3 | Minor | FIXED | The size-only fallback is removed. New precondition E3: an Orchestrator sha256 record of the 10 source files from the Principal's connected 03-final folder, dated within the manifest's approval validity, with all 10 matching. At upload the Operator checks file name and byte size. Any mismatch stops the run (stops f, g). |
| FND-4 | Minor | FIXED | M-0002 submit steps (6, 11) cite F-0011 T6-07. M-0003 and M-0004 submit steps stop if no explicit submit-for-review control is shown (stop n). |
| FND-5 | Minor | FIXED | Before each submit, the pre-submit checks (actions 5 and 10) compare the full keyword list and its order with A-0016 r2, keyword by keyword. |
| FND-6 | Minor | FIXED | M-0002 uses Route W (web form) only. Route C, the CSV-rules check and the CSV source reference are removed. The note "CSV deferred to the full batch (DR-0086 fallback; DR-0089)" is added. |
| FND-7 | Minor | FIXED | M-0004 cites F-0076 (#1 over 18; #4 approval once a valid ID is uploaded and the initial 10 images pass). It adds read-only preflight action 2b and precondition E8: stop if the portal says an ID is pending or required. The risk basis now states that these 10 may be the account-approval set. |
| FND-8 | Minor | FIXED | DL-PS-1@1.1.0 is added to every stamp, including this file's. |
| FND-9 | Minor | FIXED | M-0002 precondition E7: the Principal confirms at approval that the existing Adobe portfolio holds no near-duplicates of these 10 (DL-PS-1§5.2). Stop (m) applies if that confirmation is missing. Listed as a known limitation. |
| FND-10 | Note | FIXED | M-0002 adds one line on the 'Photos' type, citing the DR-0089 reconciliation (F-0008 #13, DL-PS-2§4.1). |
| FND-11 | Note | FIXED | Keyword range is now 29–32. The Dreamstime category is spelled exactly "Illustrations and Clip Art/AI-generated" (F-0013 #4). |
| FND-12 | Note | FIXED | Each manifest has a "credentials:" line: none handled; the Principal's existing signed-in Chrome session. |
| FND-13 | Note | — | No change needed. The out-of-scope items are for the Orchestrator. |

## 1 Package

- **Images:** the 10 canary files of DR-0087, in curation-rank order. All are KEEP files, copied byte-identical from the M-0001 originals. They carry no embedded colour profile, and their Google C2PA manifest is intact (DR-0084; A-0015 r1).
- **Source path (the Principal, who uploads the files himself into each agency's upload area before the run; E9 in M-0002 r7, M-0003 r5 and M-0004 r5; DR-0106, DR-0110, DR-0113; the Operator uploads nothing):** `/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>` (Drive 03-final, folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze). Precondition E3 in all three manifests: an Orchestrator sha256 record of the 10 source files, taken after the last manifest change and no more than 72 h before the run; all must match (DR-0091; adopted by M-0003/M-0004 since r3, DR-0100(3)).
- **Agencies:** the three ready accounts (DR-0076). Out of scope: Vecteezy; the 6 deferred FIX files; A-1012, A-1017 and A-1025 (KEEPs outside the canary; at Adobe they sit in Uploaded Files and are left untouched as U1–U3 of M-0002 r7, DR-0113(1)).
- **Metadata:** from A-0016 r4 §3 (titles, descriptions and keywords unchanged from r2), entered by web form at all three agencies. Adobe takes title, keywords and Category (A-0016 r4 §3A name, selected in the portal drop-down; F-0125, F-0127 (a)). Dreamstime takes title, description, keywords and the AI category in the first category field under the 'RF commercial' tab (DR-0100(1), DR-0102, DR-0103(2)). 123RF takes title (if a field is shown), description, keywords, category "AI Generated Images" and License Type 'Commercial' (DR-0100(2), DR-0102 Q-?3, F-0132). The Adobe CSV is deferred to the full batch.

## 2 PASS table (DL-PS-2§3.1, RS-PS-08§2.1)

How each PASS was established:
- **Curation PASS:** A-0014 r1 KEEP, audited by T-0016 A1 (PASS-WITH-MINORS), with the Principal's review as A2 (AM-0015), in DR-0083.
- **Technical PASS:** A-0015 r1 §3, audited by T-0018 A1 (PASS), with the Principal as A2 (AM-0016), in DR-0087.
- **Metadata PASS:** A-0016 r2 §3 (titles and keywords), audited by T-0019 A1 (PASS-WITH-MINORS, fixed in r2), with the Principal as A2 (AM-0016), in DR-0087. Category values (Adobe): A-0016 r4 §3A, audited by T-0023 A1 (PASS-WITH-MINORS), on the Principal's category decisions in DR-0098; T-0023 ACCEPTED on A-0016 r4 in DR-0101 (L4§8.1; A1 r1 + Principal review as A2, AM-0016).

The sha256 and byte values come from the M-0001 provenance CSV. They equal A-0015 r1 §4. In r6 a script checked all 10 rows of M-0002 r5, M-0003 r4, M-0004 r4 and this table against the provenance CSV; in r7 the same script checked M-0002 r6 and this table against projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv (asset ID, file name, bytes, sha256): 10/10 match in each. In r8 the same check was run on M-0002 r6, M-0003 r5, M-0004 r5 and this table: 10/10 match in each. In r9 it was run on M-0002 r7 and this table: 10/10 match in each.

| # | asset | file | bytes | sha256 | curation (A-0014 row · rank) | tech (A-0015 row) | metadata (A-0016 row · kw) | stage | in M-0002 / M-0003 / M-0004 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1014 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | 8732894 | b7617fd6601070953257b629cc9131502fe05c8378c87bf73450b89a064bcd75 | #9 KEEP · 1 | #6 ✓✓✓ | #6 · 31 | canary | ✓ / ✓ / ✓ |
| 2 | PS-MAIN-A-1020 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | 8025762 | 90c6912ba532e2d0d0e7e21df7e9f5e241405430857da5b9ea97dcfdea19a680 | #15 KEEP · 2 | #10 ✓✓✓ | #10 · 30 | canary | ✓ / ✓ / ✓ |
| 3 | PS-MAIN-A-1011 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | 7932147 | e6795b29f1cdecfb9c39dca1a8d1896d9fd2b82ec68a5ede73fcdeb9efca9500 | #6 KEEP · 3 | #3 ✓✓✓ | #3 · 32 | remainder | ✓ / ✓ / ✓ |
| 4 | PS-MAIN-A-1016 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | 7956474 | d9b0f2987a445cc9e9ccdf3e298eb0e131f94a956c5fd00d05e3cb49bd5999c7 | #11 KEEP · 4 | #7 ✓✓✓ | #7 · 31 | remainder | ✓ / ✓ / ✓ |
| 5 | PS-MAIN-A-1019 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | 9215991 | 82fe761b449eb83af2f93b5da77e3766c42084523f757a1005ef187452750a42 | #14 KEEP · 6 | #9 ✓✓✓ | #9 · 30 | remainder | ✓ / ✓ / ✓ |
| 6 | PS-MAIN-A-1009 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | 8126083 | b47c4814d40ff046b790fb1d53b07ce91269686a8f1bced6e917cb6338166a07 | #4 KEEP · 10 | #2 ✓✓✓ | #2 · 32 | remainder | ✓ / ✓ / ✓ |
| 7 | PS-MAIN-A-1022 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | 8249700 | 4ced95b13e000ec57a963cd9cbec73b2106b6f25b8893b03f361580f0924c922 | #17 KEEP · 11 | #11 ✓✓✓ | #11 · 29 | remainder | ✓ / ✓ / ✓ |
| 8 | PS-MAIN-A-1026 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | 7961028 | b0940f671221c1ae49af6e8a338ce2c635aaa3ba9fdf67d1598c862262decb1a | #21 KEEP · 13 | #13 ✓✓✓ | #13 · 30 | remainder | ✓ / ✓ / ✓ |
| 9 | PS-MAIN-A-1008 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | 11439426 | 956ff6981938ce87b0aeb3ace34875644b1779bb9b133109aa964980648a99cb | #3 KEEP · 14 | #1 ✓✓✓ | #1 · 29 | remainder | ✓ / ✓ / ✓ |
| 10 | PS-MAIN-A-1013 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | 8258482 | 646eb7144ba73ef00a76a138498eaf5a49cdda2061c4ce45b894d400d514ef71 | #8 KEEP · 16 | #5 ✓✓✓ | #5 · 29 | remainder | ✓ / ✓ / ✓ |

"✓✓✓" in the tech column = OK for Adobe / Dreamstime / 123RF in A-0015 r1 §3.

## 3 Manifests (M-0002 r7; M-0003 r5; M-0004 r5; earlier revisions superseded, not to be approved)

| Manifest | Agency | Entry route (source) | AI disclosure (fact) | Canary | Gate | Approvable now? | Checksum |
|---|---|---|---|---|---|---|---|
| PS-MAIN-M-0002 r7 | Adobe Stock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html → Contributor Portal link (F-0011 T6-01); every portal page then opened with the '/en/' locale segment (derived navigation step; Category names not exactly the F-0125 English names → STOP; DR-0113(2)). Files are put into Uploaded Files by the Principal before the run (E9; DR-0106); Uploaded Files must hold exactly the 10 plus the 3 named untouched files U1–U3 (DR-0113(1)); the Operator checks Uploaded Files read-only, then labels by web form only (Route W) and submits with a selection guard (DR-0107) | "Created using generative AI tools" ticked; type Photos; not editorial (F-0008 #2, #13, #11; DR-0089 FND-10); Category from A-0016 r4 §3A (F-0125, F-0127 (a)) | 2, then 8 | R3 · PRINCIPAL | **No.** r7 supersedes r6, whose approval (DR-0112) lapsed with this change (L5§3.4). Remaining, in order: (1) A1 and A2 delta audits r6→r7 (DR-0113; L4§2.1, R3); (2) a new Orchestrator E3 sha256 record taken after this change and within the window (the r3 record names the r6 checksum); (3) the approval DR records E7 and cites the E9 record (DR-0108; the 3 extra files per DR-0113(1)); (4) re-approval under AM-0017 with notice of ID + checksum | sha256:c373db3cb7e55899283a0ad6f5270faad53f131f4bcc4cfaa7d8f192647ee883 |
| PS-MAIN-M-0003 r5 | Dreamstime | https://www.dreamstime.com/upload → "Start uploading" (F-0016 T6-21, derived); tab 'RF commercial' (F-0130; DR-0102 Q-?1). Files are put into the upload area ("Unfinished" or the equivalent area where uploaded, not yet submitted files appear; F-0016 T6-14) by the Principal before the run (E9; DR-0110); the Operator checks the area read-only, then labels and submits with a selection guard (DR-0107) | description ends "AI-generated image." (F-0013 #3, #6); AI category exactly 'Illustrations and Clip Art/AI-generated' or 'Illustrations & Clipart/Generative AI', or a parent + child pair joining with '/' to one of them, in the first category field; fields 2–3 empty (F-0013 #4, F-0116, F-0130; DR-0100(1), DR-0102 Q-?2, DR-0103(2)) | 2, then 8 | R3 · PRINCIPAL | **No.** Remaining, in order: (1) A1 and A2 delta audits r4→r5 (DR-0110; L4§2.1, R3); (2) a new Orchestrator E3 sha256 record taken after this change and within the window; (3) E9 done by the Principal and recorded by the Orchestrator in a DR (the E9 record DR); (4) the approval DR records E7 (near-duplicate / empty-portfolio confirmation), confirms the 'RF commercial' licence choice (DR-0102 Q-?1) and cites the E9 record DR; (5) Principal approval by ID + checksum | sha256:0e5c4a0bf2414c51b476928ce8a2f38079e5d2fdee64f8bfa454a9cfd49a4e5e |
| PS-MAIN-M-0004 r5 | 123RF | https://www.123rf.com/ (signed in) → account menu via the username → 'Contributor Dashboard' or 'Contributor’s Dashboard' / "Contributor's Dashboard" (either apostrophe) → 'Upload Content' → select 'Photos / Illustrations'; anything else → STOP (F-0021 source page; DR-0103(1)). Files are put into that flow's upload area (uploaded, not yet submitted) by the Principal before the run (E9; DR-0110); the Operator checks the area read-only, then labels and submits with a selection guard (DR-0107) | category "AI Generated Images" (F-0018 #2); License Type 'Commercial' (F-0132) | 2, then 8; also the F-0076 #4 approval set | R3 · PRINCIPAL | **No.** Remaining, in order: (1) A1 and A2 delta audits r4→r5 (DR-0110; L4§2.1, R3); (2) a new Orchestrator E3 sha256 record within the window; (3) E9 done by the Principal and recorded in the E9 record DR; (4) the approval DR records E7 (near-duplicate / empty-portfolio confirmation) and cites the E9 record DR; (5) Principal approval by ID + checksum | sha256:1f5f894d81973e82b3f01dde3537e3f30428adeebb5187a2865c98d7adb83167 |

Only one agency runs at a time (E6 in each manifest).

Paths:
- `projects/PS-MAIN/manifests/PS-MAIN-M-0002__canary-upload-adobestock__r7.md`
- `projects/PS-MAIN/manifests/PS-MAIN-M-0003__canary-upload-dreamstime__r5.md`
- `projects/PS-MAIN/manifests/PS-MAIN-M-0004__canary-upload-123rf__r5.md`

Checksums were computed with `python3 tools/kit.py checksum <file>` after the final edits, written in, then recomputed; the values match. In r8 the M-0003 r5 and M-0004 r5 checksums are new. In r9 the M-0002 r7 checksum is new; the M-0003 r5 and M-0004 r5 values are unchanged.

## 4 OUTPUT

=== OUTPUT PS-MAIN-T-0020 r9 ===
from: EXEC (executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; AUDIT T-0020 A1 r1 (FAIL); DR-0089; AUDIT T-0020 A1 r2 (PASS-WITH-MINORS); DR-0091; AUDIT T-0020 A2 r3 (PASS-WITH-MINORS); DR-0093; DR-0096; DR-0097; DR-0099; AUDIT T-0020 A1 r4 (PASS-WITH-MINORS); DR-0098; DR-0094; DR-0100; DR-0101; DR-0102 (ANSWERS to the M-0003/M-0004 r3 QBATCH); AUDIT T-0020 A1 r5 (PASS-WITH-MINORS); AUDIT T-0020 A2 r5 (PASS); AUDIT T-0020 A1 M-0003/M-0004 r3 (PASS-WITH-MINORS); DR-0103; A-0016 r4; DR-0105; RUNLOG PS-MAIN-M-0002 run 1 (20261121T154913Z); DR-0106; DR-0107; AUDIT T-0020 A1 r6 (PASS-WITH-MINORS); AUDIT T-0020 A2 r6 (PASS); AUDIT T-0020 A2 M3M4-r4 (PASS); DR-0108; DR-0109; DR-0110; DR-0111; DR-0112; RUNLOG PS-MAIN-M-0002 run 2 (20261121T203133Z); DR-0113; AM-0017
deliverable:
 - projects/PS-MAIN/outputs/PS-MAIN-A-0017__canary-package__r9.md (this file)
 - projects/PS-MAIN/manifests/PS-MAIN-M-0002__canary-upload-adobestock__r7.md — sha256:c373db3cb7e55899283a0ad6f5270faad53f131f4bcc4cfaa7d8f192647ee883 (new; supersedes r6 sha256:17aabaf4906ea33750a6b43a92ccda8902e4141b0b5aa1e59b700c5e03d6962a, whose approval DR-0112 lapsed, L5§3.4)
 - projects/PS-MAIN/manifests/PS-MAIN-M-0003__canary-upload-dreamstime__r5.md — sha256:0e5c4a0bf2414c51b476928ce8a2f38079e5d2fdee64f8bfa454a9cfd49a4e5e (unchanged since r8)
 - projects/PS-MAIN/manifests/PS-MAIN-M-0004__canary-upload-123rf__r5.md — sha256:1f5f894d81973e82b3f01dde3537e3f30428adeebb5187a2865c98d7adb83167 (unchanged since r8)
 - approvals: M-0002 r7 "DRAFT — awaiting audits (AM-0017)"; M-0003 r5 and M-0004 r5 unchanged. Older revisions (M-0002 r1–r6, M-0003 r1–r4, M-0004 r1–r4, A-0017 r1–r8) are unchanged.
changes M-0002 r6 → r7 (DR-0113; details in §00000000):
 - E9 / action 3: exactly the 10 listed names plus exactly U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg, U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg, U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (13), nothing else, none submitted; U1–U3 never labelled, selected or submitted, and recorded; any other, missing, renamed or duplicate file → STOP. Selection guards and submit re-confirmations (actions 6, 7, 11, 12) exclude U1–U3 explicitly. Actions 8 and 13 check U1–U3; post-verify: Uploaded Files holds exactly U1–U3 (13 → 3). Size rule unchanged; "no size shown" recorded (run 2 found none). New stop (r); (e), (f), (j), (p) updated.
 - English locale: every Contributor Portal page opened with '/en/' (replacing '/ua/' or any other segment), a derived navigation step; Category names not exactly the F-0125 English names → STOP, no translation mapping (actions 1, 4, 9; new stop (q)).
 - Uploads banner on AI titles suggesting real newsworthy events: text recorded, not a stop (stop (b) exception); any AI message naming or following one of these files remains a STOP.
 - Risk basis: "first submissions of this project's AI content to the account (22 existing portfolio items, run 2)"; R3 / PRINCIPAL unchanged.
 - Header, refs, status: r7 supersedes r1–r6; DR-0112 approval lapsed (L5§3.4); re-approval under AM-0017 after A1 + A2; refs cite DR-0108–DR-0113, the run-2 RUNLOG, AM-0017; package → A-0017 r9; approvals "DRAFT — awaiting audits (AM-0017)".
 - Everything else is as in r6.
changes M-0003 / M-0004 r4 → r5 (DR-0110, applying DR-0106/DR-0107 as in M-0002 r6; details in §0000000):
 - Operator uploads removed (r4 actions 3 and 8), and so is the upload stop (r4 stop (j): file chooser / web form not operable, or the form refuses 8 and points to FTP). New "upload route" line; the Operator uploads nothing and selects no file.
 - New precondition E9: the Principal has uploaded exactly the 10 listed names into the upload area himself (Dreamstime: "Unfinished" or the equivalent area where uploaded, not yet submitted files appear, F-0016 T6-14; 123RF: the uploaded-not-submitted area of the Upload Content flow after the DR-0103(1) route). Record: the E9 record DR cited in the approval DR, which the Operator reads and cites; absent → STOP.
 - New read-only action 3, the E9 check: exactly these 10 names and nothing else, none submitted (Q-?1 B). Sizes and dimensions shown are recorded; a size matches only under the MB/MiB rounding rule; no size shown → recorded, E9 rests on names and state; otherwise → STOP (Q-?2 B).
 - Selection guards before each submit: actions 6 and 11, re-confirmed in submit actions 7 and 12. Exactly 2, then 8, with those names; cannot submit a selection, or another count or name → STOP; new stop (s) (Q-?3 A).
 - Action 2 explicitly checks E2–E9 including E3 (record exists, in window, 10/10) (A1 r6 FND-1 lesson); M-0003 says E8 is not used; M-0004 checks E8 via action 2b.
 - Consequential edits (Q-?4 A): E4 excludes the upload area (governed by E9); backup records the full upload-area contents; stop (e) counts; stop (f) restated for E9; slot (j) = E9 not met; stop (h) follows E4; canary verification checks that #3–10 are still unsubmitted; rollback before submit leaves the files in the upload area, not deleted (F-0118 / F-0124: no deletion route found for unsubmitted items); report; post-verify upload area −10.
 - M-0004: the F-0021 note on upload rounds under 10 rewritten (RF-4e is advice; the Principal's own upload is outside the manifest; E9 checks the result); pacing line updated accordingly.
 - Actions renumbered 1–13 (M-0004 keeps 2b), with cross-references updated. Header, refs and status updated for r5; package reference → A-0017 r8.
 - Everything else is as in r4: rows, facts, names, field rules, E1–E3, E5–E8, canary order, entry routes, pacing (except the M-0004 line), IRREVERSIBLE labels.
changes M-0002 r5 → r6 (DR-0106, DR-0107; details in §000000):
 - Operator uploads removed (r5 actions 3 and 8), and so is stop (j) (file picker). New precondition E9: the Principal has uploaded exactly the 10 listed names into Uploaded Files himself, by drag-and-drop from Drive 03-final.
 - New read-only action 3, the E9 check: exactly these 10 names and nothing else, none submitted (Q-?1 B). Sizes and dimensions shown are recorded; a size matches only under the MB/MiB rounding rule; otherwise → STOP (Q-?2 B).
 - Selection guards before each submit: actions 6 and 11, re-confirmed in submit actions 7 and 12. Exactly 2, then 8, with those names; otherwise → STOP; new stop (p) (Q-?3 A).
 - Consequential edits (Q-?4 A): E4 covers only the submitted list and the portfolio; backup records the full Uploaded Files contents; stop (e) counts; stop (f) restated for E9; slot (j) = E9 not met; rollback before submit leaves files in Uploaded Files (deletion possible per F-0111, not done; report); post-verify Uploaded Files −10.
 - Actions renumbered 1–13, with cross-references updated. Header, refs and status updated for r6.
 - Everything else is as in r5: rows, facts, field rules, Route W, canary order, pacing.
changes M-0003 / M-0004 r2 → r3 (Output Report not filed at r3; A1 M3M4-r3 FND-9):
 - E0 removed: the quota facts (F-0113, F-0114; F-0120, F-0121) and metadata-limit facts (F-0129, F-0130; F-0131, F-0132) are VERIFIED (DR-0096, DR-0099); the "facts relied on" lists and the pacing lines cite them; withdrawal facts F-0118, F-0119 (Dreamstime) and F-0124 (123RF) added to rollback.
 - E3 adopts the DR-0091 window (after the last manifest change, ≤ 72 h before the run) (DR-0100(3)).
 - E7 added: near-duplicate / empty-portfolio confirmation recorded in the approval DR (DR-0102 Q-?4).
 - Metadata source A-0016 r2 → A-0016 r4 §3 (titles, descriptions, keywords unchanged; A-0016 r4 accepted, DR-0101); pre-submit checks name the first and last keyword and counts per file.
 - M-0003: tab 'RF commercial' (DR-0102 Q-?1); the AI category as either of two exact strings (DR-0102 Q-?2, amending DR-0100(1)); fields 2–3 left empty, pre-filled suggestions cleared only if nothing else is required (DR-0100(1)); new stops (l)–(n), (q).
 - M-0004: entry route changed from the blog page to https://www.123rf.com/ → Contributor's Dashboard → 'Upload Content' (DR-0100(2)); License Type 'Commercial' (F-0132); description required and ≥ 7 keywords (F-0131); title only if a title field is shown (DR-0102 Q-?3); new stops (m), (n), (q).
 - Both adopt the M-0002 r4/r5 fixes that apply (DR-0100(3)): full keyword check in order, exact case-sensitive names, post-submit check of every filled field ("not displayed" recorded; a differing value → STOP).
 - r3 checksums: M-0003 r3 sha256:2e7d4f4f1e6ddb644d16109cf20ee52043a5fa4681571786c66763b26f5e4fbf; M-0004 r3 sha256:d45750747350f1f19307dd136d09d8d6e7fccc5e490c39e4b3a3812bc3677ca3 (audited by A1 M3M4-r3).
changes M-0003 / M-0004 r3 → r4 (DR-0103): as in §00000 — M-0004 route per DR-0103(1); M-0003 parent + child category rule per DR-0103(2); FND-2 derived F-0113 wording; FND-3 F-0119 quoted as registered; FND-6 clear-then-check order for fields 2–3; FND-7 "only" dropped; FND-10 refs; header, status and package references updated to r4 / A-0017 r6. Nothing else.
criteria:
 1 ✓ RS-PS-08§4.1 and §2.2 (endpoint):
   - Package complete: 10 of 10 files, each with three PASSes.
   - Entry route named per agency, from FACTS sources and DR-0103(1), with an unreachable-page or wrong-label stop; the Operator never searches.
   - Quotas: 10 files per agency per day. Adobe: F-0011, F-0105, F-0106. Dreamstime: F-0113 (hedged; derived reading marked), F-0114. 123RF: F-0120, F-0121. Any limit message → STOP in each.
   - Canary: 2 files, then 8, in each manifest.
   - AI-disclosure step present in each manifest.
   - Risk and gate: R3 / PRINCIPAL under K§6.2 and K§6.1. M-0004 adds the F-0076 account-approval basis.
 2 ✓ All 10 files appear in M-0002 r7, M-0003 r5 and M-0004 r5 with PASS references, bytes and sha256. A script compared each table with the M-0001 provenance CSV (asset ID, file name, bytes, sha256): 10/10 match per manifest and in §2 (in r7: M-0002 r6 and §2 re-checked, 10/10 each; in r8: M-0002 r6, M-0003 r5, M-0004 r5 and §2 re-checked, 10/10 each; in r9: M-0002 r7 and §2 re-checked, 10/10 each; the 3 untouched file names U1–U3 also match their provenance rows by asset ID and file name).
 3 ✓ Every form, navigation and submit step cites a fact or decision (F-0008/0010/0011 incl. T6-07, F-0105/0106/0111, F-0125/0127; F-0013/0014/0015/0016/0113/0114/0116/0118/0119/0129/0130; F-0018/0019/0020/0021/0076/0120/0121/0123/0124/0131/0132; DR-0089, DR-0100, DR-0102, DR-0103). Steps with no VERIFIED basis are stops: no explicit submit control, unreachable page or wrong label, uncovered fields, ID pending, category not offered exactly.
decisions taken (with citations): as in r1–r8 (§0–§0000000), plus:
 - r6: DR-0103(1) and (2) applied in the exact words of the DR; the parent + child examples in M-0003 r4 are the two DR-0102 Q-?2 strings split at their single '/', nothing more.
 - r6: FND-6 order is clear first, then check (DR-0103(3)); the r3 condition "provided the portal requires nothing in those fields" is kept as a stop in step 1 (DR-0100(1)).
 - r6: the stale package references in M-0003/M-0004 ("A-0017 r5 still lists r2; outside this task") were replaced by a pointer to A-0017 r6, since this task issues r6 (DR-0103(4)); listed as consequential, not new content.
 - r7: the selection-guard stop is a new letter (p), so that (a)–(o) keep their meanings; "(o) any doubt" is unchanged (DR-0107 Q-?3 A; slot (j) reused only for "E9 not met", Q-?4 A).
 - r7: E9 dimensions are recorded, not matched. DR-0107 Q-?2 B sets a match rule for size only, and the file table has no dimension column ("everything else identical").
 - r7: the E9 reference values (MB / MiB at 1 and 2 decimals) are derived from the table bytes as an aid. The rule itself governs any other precision. A size shown in any other unit (e.g. KB) fails the rule, because Q-?2 B accepts only MB or MiB.
 - r7: "E8 is not used in this manifest" is stated so that E9 is not read as missing E8 (the brief names the precondition E9).
 - r7: M-0003 r4 and M-0004 r4 are not revised. DR-0106 and DR-0107 concern M-0002 only. (Superseded in r8 by DR-0110.)
 - r8: M-0003 r5 and M-0004 r5 apply only the M-0002 r6 pattern (DR-0110). The selection-guard stop is the new letter (s), so that (a)–(r) keep their meanings; slot (j) is reused for "E9 not met", as in M-0002 r6.
 - r8: the Dreamstime upload area is named with the manifest's existing wording and fact ("Unfinished" or the equivalent area, F-0016 T6-14). The 123RF upload area is described as the uploaded-not-submitted area of the Upload Content flow after the DR-0103(1) route; no VERIFIED fact names that area, and E9 stops on any doubt.
 - r8: rollback before submit says the files stay in the upload area and are not deleted. For Dreamstime, F-0118 found no manual deletion from Unfinished; for 123RF, F-0124 found no Pending/Draft deletion. The r4 "delete with the portal's control if one is shown" branch is therefore removed, as in M-0002 r6 (DR-0107 Q-?4).
 - r8: E9 and stop (j) name "the E9 record DR cited in the approval DR" (A1 r6 FND-2; DR-0109 pattern). Action 2 names E3 explicitly (A1 r6 FND-1). "No size shown → recorded; E9 rests on names/state" is written into E9 and action 3 (A1 r6 FND-5; DR-0107 Q-?2 B as briefed).
 - r8: M-0004 F-0021 note: r4 said each upload round (2, then 8) stays under 10. With the Principal uploading, that is no longer a manifest step. The sentence now says the split is his own action and E9 checks the result (consequential; RF-4e is advice, not a limit).
 - r9: the 3 extra files are named U1–U3 once in a new "untouched files" line and referred to by full name in E9, action 3, the selection guards (actions 6, 11) and post-verify, so that each check is literal (DR-0113(1)). New stops (q) English locale and (r) U1–U3 are new letters so that (a)–(p) keep their meanings; (b), (e), (f), (j), (p) are amended in place.
 - r9: "never selected" means never selected for submission. Reading a file name read-only by viewing its detail panel, as run 2 did (the submit control stayed at "0 files", run-2 RUNLOG), is not selecting; if reading a name needs any field change or tick → STOP. The selection guards catch any residual selection of U1–U3 (fail-safe).
 - r9: sizes or dimensions shown for U1–U3 are recorded only; the DR-0107 Q-?2 B size rule applies to the 10 listed files, which have table bytes ("size rule unchanged", DR-0113(1)).
 - r9: '/en/' rule (DR-0113(2)): the action 1 help-page link is followed as written (run 2: https://contributor.stock.adobe.com/ redirected to /ua/portfolio), and the page it lands on is re-opened with '/en/'. Example URLs are the run-2 '/ua/' URLs with the segment replaced. A portal URL with no identifiable locale segment after that, a failed '/en/' load or a redirect to another locale → STOP. This is marked as a derived navigation step; no VERIFIED fact gives the portal URLs.
 - r9: the banner exception in stop (b) covers only the site-wide uploads banner described in DR-0113(3). Run 2 did not record its exact text, so r7 asks the Operator to record its full text. Any AI message that names or follows one of these files stays a STOP.
 - r9: the stamp is unchanged (the load-set stamp for this task). AM-0017 is cited in refs, status and approvals, as DR-0113 directs.
facts used: F-0008, F-0009, F-0010, F-0011, F-0105, F-0106, F-0111, F-0125, F-0127, F-0013, F-0014, F-0015, F-0016, F-0113, F-0114, F-0116, F-0118, F-0119, F-0129, F-0130, F-0018, F-0019, F-0020, F-0021, F-0076, F-0120, F-0121, F-0123, F-0124, F-0131, F-0132 (all VERIFIED, unexpired on 2026-11-21 per registers/FACTS.md); F-0042 (123RF generator-rights condition). F-0104 not relied on.   new facts found: none
self-check: rule set ✓ · L6 ✓ · scope ✓ (r9: only M-0002 r7 and this file written; r8: only M-0003 r5, M-0004 r5 and this file written; r7: only M-0002 r6 and this file written; older revisions untouched; nothing executed; no network; no commits; governance and registers untouched)
known limitations:
 - M-0002 r7 is not yet audited: it needs the A1 and A2 delta audits r6→r7 (DR-0113), then a new E3 record (the r3 record names the r6 checksum) and re-approval under AM-0017. M-0003 r5 and M-0004 r5 are not yet audited either: they need the A1 and A2 delta audits r4→r5 (DR-0110).
 - M-0002 r7 '/en/': whether the Adobe portal serves '/en/' pages for this account, and whether the Category drop-down then shows the F-0125 English names, is not in the VERIFIED facts. If not, the run stops at action 1 or action 4, before any submission.
 - M-0002 r7 relies on U1–U3 staying in Uploaded Files as the Principal left them. If he removes or adds any file before the run, E9 fails and the run stops. Leaving U1–U3 in the upload area is outside this manifest's scope.
 - M-0003 r5 and M-0004 r5 depend on the Principal's own upload (E9). The Operator cannot check the bytes of the uploaded files, only the names, the state and any size shown. The sha256 check (E3) covers the Drive source, not the portal copies.
 - Whether Dreamstime or 123RF can submit a selected subset of uploaded files is not in the VERIFIED facts. If a portal submits only per file or only all items, the run stops at action 6 before any submission (DR-0107 Q-?3 A, applied literally). This is a possible predictable stop; flag it in the approval request.
 - The Principal's upload into Dreamstime "Unfinished" or the 123RF upload area has no deletion route in VERIFIED facts (F-0118, F-0124). If a run stops before submission, the files stay there unsubmitted and not public; removing them is outside these manifests.
 - Possible false stop if a portal truncates sizes rather than rounding them (as A1 r6 FND-4 noted for M-0002); the fail-safe is STOP.
 - M-0002 r7 depends on the Principal's own upload (E9). The Operator cannot check the bytes of the uploaded files, only the names, the state and any size shown. The sha256 check (E3) covers the Drive source, not the portal copies.
 - Whether the Adobe portal can submit a selected subset of Uploaded Files is not in the VERIFIED facts. If it cannot, the run stops at action 6 before any submission (DR-0107 Q-?3 A).
 - If Adobe shows no size, E9 rests on names and state only. A size shown in a unit other than MB/MiB stops the run.
 - The 123RF route and labels rest on A1's live read of the F-0021 source page (DR-0103(1)); the FACTS source cell for F-0021 still names the blog page only (FND-8, deferred, DR-0103(5)). Any label other than those in DR-0103(1) stops the run at action 1.
 - Dreamstime: the parent + child rule covers only a two-selector display whose joined value equals an accepted string exactly; any other layout stops the run (DR-0103(2)). F-0130 is a 2020 source; the UI may differ.
 - Dreamstime quota: F-0113 is hedged in the source ("may be") and gives no base number (F-0114); the reading that 10 files are unaffected by approval-rate scaling is derived. Any limit message stops the run.
 - Deletion and withdrawal, per agency: Adobe Stock — deletion is possible only before submission (permanent delete in Uploaded Files); there is no withdraw-from-review path (F-0111); post-approval removal is a separate R3 action (F-0112). Dreamstime — pending files can be edited or deleted until allocated to a reviewer, untimed and not relied on (F-0118); disabling approved files per F-0119. 123RF — deletion of Pending/Draft items was not found; portfolio removal via the F-0124 routes (path disputed). Every post-submission removal is R3 and needs its own manifest (DC-PS§5.1).
 - M-0002 action 8 (action 7 in r5): if the in-review view does not display Category, the run stops after files #1–2 are submitted (A1 r5 FND-5). Flag this in the approval request.
 - None of the portal or form URLs (Adobe Contributor Portal, Dreamstime upload, 123RF upload form) is a VERIFIED statement; the Operator reaches them through a sourced page and stops on anything unexpected. Dreamstime's website-upload route rests on a derived statement (F-0016 T6-21).
 - Near-duplicates against existing portfolios (DL-PS-1§5.2) were never compared by an agent; each run depends on the Principal's confirmation in the approval DR (E7).
 - M-0002's submit step applies T6-07, a Bridge-route statement, to browser uploads. That is derived; if no explicit Submit control is shown, the run stops.
 - The 123RF canary may double as the account-approval set (F-0076 #4); a poor result could affect the account, not only the files.
 - Untagged sRGB and C2PA acceptance are untested. Uncovered required or pre-set fields stop the run, possibly at the first file. The M-0002 run 1 RUNLOG reports a 3.8 MB per-call limit on the connector's file_upload tool. That limit is derived from the tool description, not tested. M-0002 r7, M-0003 r5 and M-0004 r5 avoid it through E9.
 - Adobe eligibility is UNCLEAR (F-0054) and the 123RF agreement terms are UNVERIFIED (F-0056, F-0060, F-0064). Both were noted, not re-decided (DR-0076).
suggestions (out of scope):
 - Copy the files to Drive 04-submitted after each run, under a separate manifest (DR-0089).
 - Register pass: F-0016/F-0021 source cells (FND-8); provenance, expiry and scope notes for F-0105/F-0106/F-0111 (A1 r5 FND-3); optionally cite F-0112 for post-approval Adobe removal in a later M-0002 revision (A1 r5 FND-6).
 - Rule-set feedback from the A1: define "endpoint" for browser uploads in RS-PS-08§2.2, and add a "credentials:" field to RS-CORE-08§4.
amendment proposals: none
=== END OUTPUT ===
