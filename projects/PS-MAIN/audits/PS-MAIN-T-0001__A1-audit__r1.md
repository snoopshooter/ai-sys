<!-- audit of PS-MAIN-A-0001 r1 (task PS-MAIN-T-0001) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0001 r1 A1 ===
from: A1 auditor (Execution chat)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: PS-MAIN-A-0001 r1, DR-0003, DR-0009
auditor model: Claude Fable 5.2   independent: yes

scope / sample: 100% of findings rows (screening 1–10, AD-1..14, DT-1..7, RF-1..6, MG-1..9, VZ-1..6), L4§4.1. 43 of 44 cited URLs loaded; DT-5 (dreamstime.com/upload-csv-tutorial) failed twice. Fetch tool returns small-model extraction; verbatim quotes requested for every number and policy sentence; A2 should still open pages directly.

criteria:
1 MET — all ten statuses confirmed at source (5 ACCEPTS, 5 DOES NOT ACCEPT).
2 MET with defects (FND-2, FND-5).
3 NOT MET — headline statement unsourced for two agencies (FND-1); C11 and G8 lack URLs (FND-4).
4 MET — C1–C10 confirmed at source; C11 not confirmable (FND-4).
5 MET — neutral, traceable, alphabetical.
6 MET with Minor (FND-6).
7 MET.

method (P-RES§3): §3.1 met (agency domains; staff forum posts disclosed); §3.2 met; §3.3 met; §1.1 met.

factual check: apart from FND-1, FND-2 and Minors, every re-opened number matches its source (Adobe royalties/minimums, specs, CSV limits, 49 keywords, 65 MP/30 MB CC uploads; Dreamstime 25–50%/60%, 3 MP, admin replies; 123RF all eight levels, 6 MP/30 MB; Magnific spec conflict, CC vs CS6, 150–200 test, 200/month, 500 for FTP, 25 days, 50% with weights 1/3/12, 25 USD/50 EUR; Vecteezy 4–50 MP/50 MB, two-batch block, 20 days, 50% Pro, $5/$10 per 1,000).

findings:
FND-1 [Major] answer line 4; implication 2 · AC3, K§2.2, P-RES§3.2 · "All five make the contributor responsible for the generator's licence" is sourced for Adobe, Dreamstime and 123RF only; no MG or VZ row states it and neither AI guidelines page gave the auditor a licence statement. · Fix: source it for Magnific and Vecteezy or narrow to three and mark the others not found.
FND-2 [Major] RF-4; table "Metadata limits" 123RF; facts row PS-AGENCY-META-123rf · RS-CORE-03§3.5, AC2, AC6, K§2.2 · Source applies company/product names, brands and dates to what the PHOTO shows; for description/keywords it bars only copyrighted keywords and camera brand. · Fix: separate the image-content rule from the metadata rule.
FND-3 [Minor] rows 6, 8; DT-2, DT-4, DT-7 · Alamy: AI material "may also lead to immediate termination" (no "repeated breaches"); Shutterstock Contributor Fund only a related-article title; DT-2 same-royalties reply dated 2023-06-22 (outside stated range); DT-4 English required for title and description, keywords not mentioned; DT-7 Danish page doesn't mention FTP, CSV only via link. · Fix: align wording/dates.
FND-4 [Minor] C11, G8 · AC3 · no URLs. · Fix: add URLs or drop.
FND-5 [Minor] G3, G5, "not found" cells (Dreamstime quotas, 123RF metadata) · AC2 · pages checked not listed. · Fix: list pages checked.
FND-6 [Minor] facts for register · AC6, AC3 · bundled rows (UPLOAD-magnific, UPLOAD-vecteezy); MG-9 (all content Premium) missing; some rows lack published dates; royalty keys still "(proposed)". · Fix: one statement per row, add row/dates, drop "proposed".
FND-7 [Minor] packet structure · L3§2.2, P-RES§4.1, L2§2.1, L2§8.1 · no packet header; answer ~17 lines vs ≤10; QBATCH inside output without L2§2.2 fields (content answered). · Fix: header, shorten answer, separate QBATCH.
FND-8 [Note] DT-5 · page didn't load for auditor; A2 to confirm before PS-AGENCY-META-dreamstime leaves UNVERIFIED.
FND-9 [Note] MG-8 · minimum invoice is payout detail at the edge of scope; figure confirmed; page still says "Freepik's subscribers". · Orchestrator decides placement.
FND-10 [Note] implication 4 · canary 10 / R3 50 per day match the profile; already escalated (DR-0009).

verdict: FAIL — two Majors (L4§6.1). Narrow wording/sourcing fixes; screening result and all re-opened numbers stand. Audit was already 100%, so L4§4.2 expansion is moot.

rule-set feedback: P-RES doesn't say whether a Research chat owes an RS-CORE-02§4 Output Report, which L4§8.1 requires for acceptance.

QBATCH (A1): Q-?1 [impact I] Does a Deep Research output need an RS-CORE-02§4 Output Report for acceptance? A) yes, Major on revision; B) no, P-RES packet stands in; C) a criteria + self-check block appended to the RESEARCH packet. Recommended C. Source: L4§8.1 vs RS-CORE-02§1.1 vs P-RES§4.1. → answered in DR-0012.
=== END AUDIT ===
