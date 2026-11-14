<!-- audit of PS-MAIN-A-0005 r1 (task PS-MAIN-T-0006) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL · filed by ORCH-PS-MAIN 2026-11-14 -->

RECEIPT: auditor neither produced nor briefed PS-MAIN-A-0005; read only the audit pack and the two inputs the brief names. All 35 rows re-opened 2026-11-14, read via summary (the auditor's fetch tool also summarises), so AM-0002's confirmation against the original page stays open. No questions block the verdict; one point is in the QBATCH after the audit.

=== AUDIT PS-MAIN-T-0006 r1 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: BRIEF PS-MAIN-T-0006; PS-MAIN-A-0005 r1; PS-MAIN-A-0001 r2; PS-MAIN-T-0001__A2-audit__r2; DR-0028

auditor model: claude-fable-5-2   independent: yes
scope / sample: 100% — T6-01..T6-35, T6-C1..T6-C7, date-only table, carry-forward map, findings table. Every cited primary URL re-opened 2026-11-14, read via summary. Not a batch under L4§4.

criteria:
1 MET — six findings each answered FIXED with URLs and dates. Reservation: the Vecteezy dates and the Editorial sentence are relayed from the A2 report, not observed (FND-5, Q-?1).
2 NOT MET — T6-01 cites a non-canonical URL that does not carry the claim (FND-1); T6-14 drops a fact on a basis the page contradicts (FND-2). The other 33 rows match their sources in content.
3 MET for the copy served — 8 headings; T6-26 and T6-27 confirmed. Whether that copy is the current page cannot be judged (Q-?1).
4 MET — T6-C1..T6-C7 and gaps listed. T6-C4 listed but defective (FND-3).
5 MET — criteria and self-check block present; question in a separate QBATCH.

findings:
FND-1 [Major] T6-01 (and findings table "upload-guidelines pages") · AC2; P-RES§3.2 · The second source, helpx.adobe.com/stock/contributor/help/uploading-content.html, resolves to .../content-policies-guidelines/content-policies/content-upload-guidelines.html, which says only that contributors upload through the Contributor Portal; no Browse or drag-and-drop wording. The first source (submit-photos) supports Browse/drag-and-drop for photos only. "Illustrations" rests on neither cited page. · Fix: cite the canonical URL for what it actually says; source the illustrations part from an illustration page or drop it.
FND-2 [Major] T6-14 "Replaces" note; answer line 6; Dreamstime comparison cell · AC2; brief scope item 5; P-RES§3.3 · The row says "by FTP" was dropped because the channel is not stated. Two reads of dreamstime.com/upload-csv-tutorial returned that the Image CSV is uploaded "in your FTP folder" and that FTP submissions are then populated from the spreadsheet. The report also says all six statements were re-confirmed and the cell is "content unchanged", contradicting the drop. · Fix: re-read the tutorial for the CSV channel and restore or separately row the FTP statement; align the summary lines.
FND-3 [Major] T6-C4; answer line 7; QBATCH Q-?1 (basis of DR-0028) · P-RES§3.2, §4.1; K§2.2; RS-CORE-03§3.5 · The quoted "maximum of 3 to 5 variations per subject, angle, or concept" has no source URL ("the illustration page"). Not found on the illustration technical-requirements page, on illustration-editing-best-practices ("three to five illustrations per series"), or on distinct-vector-and-illustration-submission-best-practices ("no more than three variations of the same design"). The FAQ side (three iterations, blocking or termination, 2026-06-11) is confirmed. · Fix: give the exact URL and wording or withdraw the contradiction; orchestrator to check DR-0028's note against the result.
FND-4 [Minor] T6-21 · P-RES§3.2 · "Upload via the website" is not stated in so many words on dreamstime.com/upload; nearest text is a "share your work" line. · Fix: quote the supporting wording or mark the row derived.
FND-5 [Minor] T6-25..T6-35 date column; date-only table; FND-A2-001/002 answers · P-RES§3.1, §3.2; AM-0002 · The four Vecteezy dates and the Editorial sentence come from the A2 report alone. Auditor's reads agree with the producer: AI page shows 8 headings, ends on the trademark sentence, no "Editorial", no date; VZ-3, VZ-5, VZ-7 show no date. Labelling honest, but "FIXED" overstates what was established. · Fix: keep the values flagged second-hand until a raw read confirms them (Q-?1).
FND-6 [Note] T6-07 · The Bridge page says the Publish panel uploads "JPEG and raw images" while also requiring JPEG; the row states JPEG only. · Fix: record the page's internal inconsistency.
FND-7 [Note] Confirmed as claimed: T6-02..T6-06, T6-08..T6-13, T6-15..T6-20, T6-22..T6-24, T6-26..T6-35 (content); Adobe dates 2026-06-11 and 2026-08-18; Dreamstime pages undated; iStock no visible date and ban wording; AU-locale "as many files as you want" quote; photokeyworder sentence dated 2026-06-26 with no source; 14 comments on the Vecteezy AI page; Editorial FAQ silent on AI.

could not verify: the Vecteezy Editorial sentence; all four Vecteezy update dates; the iStock metadata value 2026-09-14; the 302 redirect of the Adobe how-to page; the Adobe forum opinion; the Vecteezy editorial-vs-commercial blog; the Getty corroborator failures; the legacy AU chromeless page.

L6 / K§13: no violation found. No agency recommendation; scope respected; Magnific excluded.

verdict: FAIL (three Major; L4§6.1)

rule-set feedback: AM-0002 assumes the A1 auditor can read the original page. Where A1's only tool also summarises, the confirmation falls entirely on the cross-check; P-RES could say so.
=== END AUDIT ===

=== QBATCH PS-MAIN-T-0006 (A1) ===
Q-?1 [impact: S | blocks: judgment of AC3 currency, T6-25, and the Vecteezy date values; does not block the verdict]
Context: The A2 quotes an Editorial exclusion and four update dates on Vecteezy Zendesk pages. The producer (3 reads) and the auditor (2 reads of the AI page, 1 each of the others) saw neither, through summarising tools. AM-0002 requires confirmation against the original page.
Question: How is the original page to be confirmed?
A) A raw browser read of the four Zendesk articles by the Principal, with the visible date and the Editorial sentence captured.   B) Leave it to the next OpenAI cross-check alone.   C) Accept the A2's reading as it stands.
Recommended: A — two independent Claude-side reads disagree with the A2, and a second A2 read would not be independent of the first.
Source: AM-0002 (P-RES§3.2); P-RES§3.3; T6-C1, T6-C2; L4§6.2
=== END QBATCH ===
