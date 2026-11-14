<!-- audit of PS-MAIN-A-0005 r1 + r2 change packet (task PS-MAIN-T-0006) · tier A1 re-audit (cycle 2) · auditor: Claude Fable 5.2 (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

RECEIPT: auditor neither produced nor briefed PS-MAIN-A-0005; read only the audit pack, the r1 A1 audit, RR, and the two inputs the brief names. No QBATCH.

=== AUDIT PS-MAIN-T-0006 r2 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: BRIEF PS-MAIN-T-0006; PS-MAIN-A-0005 r1 + r2 (change packet); PS-MAIN-T-0006__A1-audit__r1; RR (DR-0030); PS-MAIN-A-0001 r2; PS-MAIN-T-0001__A2-audit__r2
auditor model: claude-fable-5-2   independent: yes

scope / sample: cycle 2 of 2 (L4§7); not a batch; no sampling.
- Re-opened 2026-11-14 (summarising fetch tool): sources behind T6-01, T6-07, T6-14, T6-21, T6-38..T6-42, all four T6-C4 pages, the Dreamstime CSV tutorial.
- Spot-checked: Adobe vectors page (T6-02, T6-04..T6-06), Adobe moderation page (T6-08, T6-09), Dreamstime ftp_instructions (T6-16..T6-20), Dreamstime /upload (T6-22..T6-24), Vecteezy AI page (T6-26, T6-27, T6-36), Vecteezy titles page (T6-28..T6-35).
- Not re-opened: Adobe videos page (T6-03), iStock policy, technical-requirement pages (r1 A1 confirmed their content).
- RR read in full and compared line by line with every r2 statement attributed to it.
- A-0001 r2 rows FR-023, FR-040..FR-045, FR-082..FR-090 read to check the carry-forward map.

r1 findings:
- FND-1 FIXED — T6-01: submit-photos.html covers photos only (Browse, drag-and-drop), Jun 11, 2026. T6-40: submit-illustrations.html has "Select Browse, then choose the illustration to Upload." and the drag-and-drop line (image caption), same date. T6-41: the old help URL resolves to the canonical content-upload-guidelines page, which says only that contributors upload directly through the Contributor Portal; the row claims no more. Findings-table URL corrected.
- FND-2 FIXED — the tutorial tells the contributor to convert the spreadsheet to .csv "and upload it in your FTP folder", and says FTP submissions are populated from the Image spreadsheet. T6-38, T6-39 match; T6-14 note, answer line 6 and Dreamstime cell agree; FR-041 maps fully to T6-14, T6-15, T6-38, T6-39.
- FND-3 FIXED; the producer's "contradiction kept" position is valid — submit-illustrations.html carries, in a Tip under "Illustration submission process": "Submit a maximum of 3 to 5 variations per subject, angle, or concept to avoid similar content flags." The r1 audit had looked on other pages. T6-C4 (a)–(d): all four quotes found on the named pages, each Jun 11, 2026. The DR-0028 basis stands.
- FND-4 FIXED — T6-21 marked derived; heading, "You`ll enjoy easy upload and fast review." and the "Start uploading" button returned by /upload, which names no browser route. "Upload Section" label not checked.
- FND-5 FIXED — RR gives the Editorial sentence verbatim under "Appropriately released:" and <time> values 2026-06-19, 2023-06-13, 2026-05-12, 2021-07-13 with consistent relative text; RR supports the VZ-3 redirect target, "45 comments" and "188 out of 204". The auditor's own read of the AI page again returned the old copy (same 8 labels, no "Editorial", no "AI-altered", about 14 comments, no date) — consistent with T6-C1 as resolved.
- FND-6 FIXED — the Bridge page says both "JPEG and raw images" and "Photos must be uploaded in JPEG format.", converts raw to JPEG via Camera Raw for supported formats, gives 4–65 MP, 30 MB, dated Aug 18, 2026; T6-07, T6-42, T6-C8 match.
- FND-7 n/a (Note, acknowledged).

criteria:
1 MET — six findings FIXED with URLs and dates; FND-A2-001/002 now rest on RR, a raw read of the original pages.
2 MET — all seven keys have corrected rows; inventory complete (42 rows); canonical URLs; each row dated or "not shown" with access date; every re-opened row matches its source. Reservations: FND-3, FND-4.
3 MET — every rule in RR's paraphrase of the current page is covered by FR-082..FR-090 or T6-25..T6-27, T6-36, T6-37; T6-37 honestly marked paraphrase-only.
4 MET — T6-C1, T6-C2 resolved with evidence; T6-C4 fully sourced; T6-C8 added; gaps updated. Reservation: FND-1.
5 MET — criteria and self-check block present.

findings:
FND-1 [Minor] r1 "Opinion, not fact" line, declared "unchanged from r1" in r2 · P-RES§3.3; K§2.2 · still says the Vecteezy AI page "carries 14 user comments"; r2's T6-C1 says 14 is the stale served copy and the original shows 45 (RR). · Fix: correct or qualify the count in the consolidated text.
FND-2 [Minor] r2 comparison row "AI labelling", Vecteezy cell; carry-forward map row F-0028 · P-RES§3.2, §3.3; K§2.2 · cell states the checkbox is "also required for AI-altered content" unflagged, while T6-37 is RR paraphrase only (medium confidence); the map lists FR-083 as carried unchanged while T6-37 "widens FR-083". · Fix: carry the paraphrase-only flag into the cell; note the FR-083/T6-37 relation in the map.
FND-3 [Minor] T6-42 (and T6-07) · AC2 "one fact per row" · T6-42 joins a format requirement with a conversion behaviour and its limit; T6-07 joins the Bridge route with the later metadata step. Minor: one rule each, every clause confirmed, r1 accepted rows of the same shape. · Fix: split if the register needs separately expirable statements.
FND-4 [Note] T6-27; Gaps "Vecteezy AI page" · P-RES§3.2 · RR covers "multiple similar files not accepted" but not "differ noticeably in composition, elements or style"; that clause rests on the pre-update served copy alone. · Fix: say which clause RR covers.
FND-5 [Note] r2 as a whole · L3§7.2; brief OUTPUT FORMAT · r2 is a change packet to be merged with r1; the r1 "Comparison, Adobe cells" bullet still reads "Bridge Publish panel for JPEG photos (T6-01..T6-07)" beside the r2 replacement. No clause forbids the form, but one consolidated text is preferable. · Fix: file a single merged r2; check the residue while merging.
FND-6 [Note] every row with Read = summary · AM-0002 (P-RES§3.2); P-RES§5 · the auditor's tool also summarises, so AM-0002 confirmation stays open for those rows and falls to the cross-check. T6-25 and the four Vecteezy dates are confirmed against the original by RR. Implication 6 means summary reads of Zendesk pages (T6-26..T6-36 content) may be stale. Whether RR plus the A2 quote satisfies P-RES§5 for T6-25 is for the orchestrator. · Fix: route the summary rows, T6-37 first, to the cross-check or a raw read.

could not verify: exact wording behind T6-37; current-page wording of T6-26, T6-27, T6-36 beyond RR's paraphrase; RR itself (another agent's record); the "Upload Section" label; r1 carry-overs (iStock modified_time, Adobe how-to 302, forum opinion, Getty corroborators, legacy AU chromeless page, AU-locale quote).

L6 / K§13: no violation. No agency recommended; Magnific and FND-A2-004 excluded; F-0008 untouched; fact/interpretation/derived labelled; no fabricated source found.

verdict: PASS-WITH-MINORS (no Critical or Major; L4§6.1)

rule-set feedback: P-EXEC§5.1 does not say whether a revision may be a change packet or must be a full restatement — for register-feeding research a full restatement removes the merge risk (FND-5). AM-0002 still assumes A1 can read originals. Briefs asking for "visible" dates should say "date as shown or in page markup" (Zendesk shows relative text; the absolute date only in <time>).
=== END AUDIT ===
