---
id: PS-MAIN-A-0017
title: Canary submission package — 10 images × Adobe Stock, Dreamstime, 123RF
task: PS-MAIN-T-0020
revision: r5
rule set: RS-PS-08@1.0.0
risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; A1 audit PS-MAIN-T-0020 r1 (FAIL) → DR-0089; A1 audit PS-MAIN-T-0020 r2 (PASS-WITH-MINORS) → DR-0091; A2 audit PS-MAIN-T-0020 r3 (PASS-WITH-MINORS) → DR-0093; DR-0097 (F-0125, F-0127 VERIFIED); A1 audit PS-MAIN-T-0020 r4 (PASS-WITH-MINORS); DR-0098 (Principal category decisions; A-0016 r4); DR-0094; DR-0076, DR-0083–DR-0087; A-0014 r1, A-0015 r1, A-0016 r2 (PASS, DR-0087) and A-0016 r4 (§3 unchanged; §3A Category, accepted per DR-0098); M-0002 r5 (supersedes r1–r4); M-0003 r2, M-0004 r2 (supersede r1)
status: SUBMITTED (not accepted; the executor does not accept its own work, K§2.4)
---

# PS-MAIN-A-0017 r5 — Canary submission package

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
- **Source path (Operator):** `/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>` (Drive 03-final, folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze). Precondition E3: an Orchestrator sha256 record of the 10 source files, taken after the last manifest change and no more than 72 h before the run; all must match (DR-0091). M-0003 and M-0004 take up this wording at their next revision.
- **Agencies:** the three ready accounts (DR-0076). Out of scope: Vecteezy; the 6 deferred FIX files; A-1012, A-1017 and A-1025 (KEEPs outside the canary).
- **Metadata:** from A-0016 r4 §3 (titles and keywords unchanged from r2), entered by web form at all three agencies. Adobe takes title, keywords and Category (A-0016 r4 §3A name, selected in the portal drop-down; F-0125, F-0127 (a)); M-0003 r2 and M-0004 r2 still cite A-0016 r2 until their revision after T-0021. Dreamstime and 123RF take title, description and keywords. The Adobe CSV is deferred to the full batch.

## 2 PASS table (DL-PS-2§3.1, RS-PS-08§2.1)

How each PASS was established:
- **Curation PASS:** A-0014 r1 KEEP, audited by T-0016 A1 (PASS-WITH-MINORS), with the Principal's review as A2 (AM-0015), in DR-0083.
- **Technical PASS:** A-0015 r1 §3, audited by T-0018 A1 (PASS), with the Principal as A2 (AM-0016), in DR-0087.
- **Metadata PASS:** A-0016 r2 §3 (titles and keywords), audited by T-0019 A1 (PASS-WITH-MINORS, fixed in r2), with the Principal as A2 (AM-0016), in DR-0087. Category values (Adobe): A-0016 r4 §3A, audited by T-0023 A1 (PASS-WITH-MINORS), accepted per DR-0098 (the Principal's recorded review as A2, AM-0015/AM-0016).

The sha256 and byte values come from the M-0001 provenance CSV. They equal A-0015 r1 §4; a script checked all 10, and the A1 confirmed them.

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

## 3 Manifests (M-0002 r5; M-0003 and M-0004 r2; earlier revisions superseded, not to be approved)

| Manifest | Agency | Entry URL (source) | AI disclosure (fact) | Canary | Gate | Approvable now? | Checksum |
|---|---|---|---|---|---|---|---|
| PS-MAIN-M-0002 r5 | Adobe Stock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html → Contributor Portal link (F-0011 T6-01); web form only | "Created using generative AI tools" ticked; type Photos; not editorial (F-0008 #2, #13, #11; DR-0089 FND-10); Category from A-0016 r4 §3A (F-0125, F-0127 (a)) | 2, then 8 | R3 · PRINCIPAL | A-0016 r4 acceptance (DR-0098): satisfied. Then after the Orchestrator's review of the r5 delta, subject to E3 (a new Orchestrator sha256 record within the window, DR-0093) and E7 (the Principal's near-duplicate confirmation, recorded in the approval DR) | sha256:650b22447df00557078842b5939ab065fffee071d29b5320dbf2c8874e88e839 |
| PS-MAIN-M-0003 r2 | Dreamstime | https://www.dreamstime.com/upload → "Start uploading" (F-0016 T6-21, derived) | description ends "AI-generated image."; category "Illustrations and Clip Art/AI-generated" (F-0013 #3, #4, #6) | 2, then 8 | R3 · PRINCIPAL | **no**: blocked until PS-MAIN-T-0021 verifies the quota and metadata-limit facts (DC-PS§3.3) | sha256:619a136ae3d57116971805faac37f889963f573d6c2cc2d222b5383d66b29760 |
| PS-MAIN-M-0004 r2 | 123RF | https://blog.123rf.com/how-to-upload-photos-or-illustrations → web-form link (F-0021) | category "AI Generated Images" (F-0018 #2) | 2, then 8; also the F-0076 #4 approval set | R3 · PRINCIPAL | **no**: blocked until PS-MAIN-T-0021 verifies the quota and metadata-limit facts (DC-PS§3.3) | sha256:b95d1ef5b7ba862a56d95d85902a4801520b4576f50070ac2107a823ef89030e |

Paths:
- `projects/PS-MAIN/manifests/PS-MAIN-M-0002__canary-upload-adobestock__r5.md`
- `…/PS-MAIN-M-0003__canary-upload-dreamstime__r2.md`
- `…/PS-MAIN-M-0004__canary-upload-123rf__r2.md`

Checksums were computed with `python3 tools/kit.py checksum <file>` after the final edits, then recomputed after being written in; the values match.

## 4 OUTPUT

=== OUTPUT PS-MAIN-T-0020 r5 ===
from: EXEC (executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R3
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0020; ANSWERS DR-0088; AUDIT T-0020 A1 r1 (FAIL); DR-0089; AUDIT T-0020 A1 r2 (PASS-WITH-MINORS); DR-0091; AUDIT T-0020 A2 r3 (PASS-WITH-MINORS); DR-0093; DR-0097; AUDIT T-0020 A1 r4 (PASS-WITH-MINORS); DR-0098; DR-0094; QBATCH/ANSWER Q-?1 (ORCH-PS-MAIN, DR-0098); A-0016 r4
deliverable:
 - projects/PS-MAIN/outputs/PS-MAIN-A-0017__canary-package__r5.md (this file)
 - projects/PS-MAIN/manifests/PS-MAIN-M-0002__canary-upload-adobestock__r5.md — sha256:650b22447df00557078842b5939ab065fffee071d29b5320dbf2c8874e88e839
 - projects/PS-MAIN/manifests/PS-MAIN-M-0003__canary-upload-dreamstime__r2.md — sha256:619a136ae3d57116971805faac37f889963f573d6c2cc2d222b5383d66b29760 (unchanged; waits for T-0021)
 - projects/PS-MAIN/manifests/PS-MAIN-M-0004__canary-upload-123rf__r2.md — sha256:b95d1ef5b7ba862a56d95d85902a4801520b4576f50070ac2107a823ef89030e (unchanged; waits for T-0021)
 - approvals in all three: "DRAFT — awaiting Principal". The r1–r4 files are unchanged.
criteria:
 1 ✓ RS-PS-08§4.1 and §2.2 (endpoint):
   - Package complete: 10 of 10 files, each with three PASSes.
   - Upload endpoint named per agency, from FACTS sources, with an unreachable-page stop (FND-1).
   - Quotas: 10 files per agency per day. Adobe rests on F-0011 FR-025/T6-09 plus a stop on any warning. Dreamstime and 123RF are blocked until T-0021 (DR-0088).
   - Canary: 2 files, then 8.
   - AI-disclosure step present in each manifest.
   - Risk and gate: R3 / PRINCIPAL under K§6.2 and K§6.1. M-0004 adds the F-0076 account-approval basis.
 2 ✓ All 10 files appear in M-0002 r5 and in M-0003/M-0004 r2 with PASS references, bytes and sha256. A script compared them with the provenance CSV: 10/10 match per manifest.
 3 ✓ Every form, navigation and submit step cites a fact or decision: F-0008/0010/0011 incl. T6-07; F-0125/F-0127 (Adobe Category, r4–r5); F-0105/F-0106 (quotas) and F-0111 (delete/withdraw) (r5); F-0013/0015/0016; F-0018/0019/0021/0076; DR-0089. Steps with no VERIFIED basis are stops: no explicit submit control, unreachable page, uncovered fields, ID pending.
decisions taken (with citations): as in r1, plus the fixes required by DR-0089 (§0), DR-0091 (§00) and DR-0093 (§000).
 - r5: Category values follow A-0016 r4 (DR-0098); a script checked all 10 M-0002 r5 categories against A-0016 r4 §3A, the r4 CSV and the F-0125 names: 10/10 exact match. File #10 changed under the ORCH answer to Q-?1 (DR-0098).
 - r4: the A-0016 §3A Category name (r4 since r5) overrides any Sensei pre-suggestion; it is selected by name in the portal drop-down (Route W, DR-0094; F-0127 (a)); a name absent from the drop-down is a STOP, not a guess. Numeric codes (F-0126, UNVERIFIED) are not used.
 - Navigation starts from the agency's own help page named in FACTS. From there the Operator follows only the page's own link or button, and records the URL reached (DR-0089 FND-1).
 - M-0004 adds the contributor agreement as a stop topic, because those terms are UNVERIFIED (F-0056/0060/0064). In r1 they were only noted in the package.
facts used: F-0008, F-0009, F-0010, F-0011, F-0105, F-0106, F-0111, F-0125, F-0127, F-0013, F-0014, F-0015, F-0016, F-0018, F-0019, F-0020, F-0021, F-0076 (all VERIFIED, unexpired); F-0042 (123RF generator-rights condition). F-0104 not relied on.   new facts found: none
self-check: rule set ✓ · L6 ✓ · scope ✓ (r5: only M-0002 r5 and this file written; r1–r4 untouched; nothing executed; no network; no commits; governance and registers untouched)
known limitations:
 - r5: DR-0098 records the acceptance of A-0016 r4 (category values) as taking effect once the Orchestrator confirms the r4 delta (L4§8.1). M-0002 r5 cites that acceptance; the confirmation itself is the Orchestrator's step.
 - r5: action 7 and "expected after" now re-check Category after submission (A1 r4 FND-2). Whether the in-review view shows Category is not in VERIFIED facts; if it is not shown, the check cannot pass and the run stops at action 7.
 - M-0003 and M-0004 cannot be approved until T-0021 is done. Each will then need another revision and a new checksum.
 - None of the portal or form URLs (Adobe Contributor Portal, Dreamstime upload, 123RF web form) is a VERIFIED statement. The Operator reaches them through a link on a sourced page, and an unreachable or redirected page stops the run.
 - Dreamstime's website-upload route rests on a derived statement (F-0016 T6-21).
 - Adobe portfolio near-duplicates (DL-PS-1§5.2): the existing Adobe portfolio was never compared (A-0014 r1 §6). The run depends on the Principal's confirmation, recorded in the approval DR (E7).
 - M-0002's submit step applies T6-07, a Bridge-route statement, to browser uploads. That is derived; if no explicit Submit control is shown, the run stops.
 - M-0003 and M-0004 r2 still carry the r2 E3 wording until their revision after T-0021.
 - The 123RF canary may double as the account-approval set (F-0076 #4). A poor result could affect the account, not only the files.
 - No VERIFIED path exists to delete or withdraw uploads. Untagged sRGB and C2PA acceptance are untested. Uncovered required or pre-set fields stop the run, possibly at the first file. Whether the Chrome connector can operate the file picker is unknown.
 - Adobe eligibility is UNCLEAR (F-0054) and the 123RF agreement terms are UNVERIFIED (F-0056, F-0060, F-0064). Both were noted, not re-decided (DR-0076).
suggestions (out of scope):
 - Copy the files to Drive 04-submitted after each run, under a separate manifest (DR-0089).
 - A P-RES task to put each agency's upload-page URL, the Adobe CSV rules, and the delete/withdraw rules into FACTS.
 - Rule-set feedback from the A1: define "endpoint" for browser uploads in RS-PS-08§2.2, and add a "credentials:" field to RS-CORE-08§4.
amendment proposals: none
=== END OUTPUT ===
