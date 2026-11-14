<!-- audit of PS-MAIN-A-0006 r1 (task PS-MAIN-T-0003) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL (cycle 1) · filed by ORCH-PS-MAIN 2026-11-14 -->

=== RECEIPT PS-MAIN-T-0003 r1 A1 ===
type: execution (A1 audit)   rule set: RS-CORE-03@1.0.0   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 (+ AM-0001..AM-0009)
independence: did not produce or brief PS-MAIN-A-0006; saw no producer transcript (L4§3.1, §3.3)
inputs received: /tmp/audit_PS-MAIN-T-0003_r1.md (brief, output r1, governing documents, profile)
inputs missing: PS-MAIN-A-0001 r2, PS-MAIN-A-0003 r2, DR-0027 text (not in packet; not opened)
questions: none blocking
=== END RECEIPT ===

=== AUDIT PS-MAIN-T-0003 r1 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: as RECEIPT
refs: BRIEF PS-MAIN-T-0003 · PS-MAIN-A-0006 r1 · DR-0018 · DR-0027 · AM-0001 · AM-0002
auditor model: claude-fable-5-2   independent: yes

scope / sample: not a batch. 33 of about 75 finding rows re-opened 2026-11-14. The auditor's fetch tool also summarises (with quoted fragments), so AM-0002 confirmation against the original page is only partly met and falls to the P-RES§5 cross-check.
- Confirmed as stated: UAD-1, -2, -3, -4, -5, -7 · UDT-1, -4 · URF-2, -4 · UVZ-3, -4, -5 · UPP-7 · UTX-1, -2 · USN-1, -2 · UOA-1, -2, -3 · UGG-1, -3 · UBF-3 · UST-1
- Confirmed in substance with a gap: UVZ-9 (date 2021-06-11 not shown) · UOA-5 (help article names no models; image guide not opened) · UBF-1 (tax line does not match, FND-7)
- Re-opened and defective: UVZ-7 (FND-1) · UTX-4 (FND-2) · UPP-4 (FND-5) · UPP-2 (FND-6)
- Re-opened but not readable: UDT-3 · URF-1 (FND-4)
- Not re-opened: UAD-6, -8, -9 · UDT-2, -5 · URF-3 · UVZ-1, -2, -6, -8, -10 · UPP-1, -3, -5, -6 · UTX-3, -5 · UOA-4, -6 · UGG-2, -4, -5 · UBF-2 · UST-2
- Not verifiable from the packet: the 15 "carried" comparison rows (A-0001 r2 absent) and their F-ID statuses.

criteria:
1 NOT MET — verdicts and sources exist for all four agencies; Magnific's omission correct (DR-0018). 123RF UNCLEAR and Dreamstime YES (derived, 2022) supported. The Vecteezy YES is not supported by its source, and the Adobe YES leans partly on the same invalid inference (FND-3).
2 MET — Adobe ($25; PayPal, Payoneer, Skrill; 45 days), Dreamstime ($100; four methods), Vecteezy ($25; settable to $2,000) confirmed. 123RF methods confirmed by its FAQ; minimums only by the 2014 blog (agreement unreadable, FND-4). Fee gaps honestly reported (AM-0003).
3 NOT MET — Adobe confirmed (W-8BEN, no TIN, Ukraine 10%/10%, art. 12(2)). Vecteezy's TIN rule misreported (FND-1). IRS line 10 rule misreported (FND-2). Dreamstime tax claims unverified (FND-4).
4 MET — Adobe RU/BY-only limits, OFAC, Skrill §11.3, Google restricted regions, OpenAI §16.11, BFL §2(a), Stability §12(j) confirmed. Payoneer staleness in FND-5.
5 MET with reservations — table has T-0001 rows plus eligibility, payout and tax rows; neutral. Carried rows unverified. Two cells wrong through FND-1 and FND-3.
6 MET with a defect — all three key families present for all four agencies; TTLs follow L6§5.2 and DR-0027's split. One row carries the FND-2 error.
7 MET — all four APIs have a verdict, sources and PS-TOOL-AVAIL rows; OpenAI's exceptions investigated, reading labelled interpretation.
8 MET with a defect — UX-3, -4, -5, -8 confirmed real. UX-1 partly a product of FND-1 and FND-2. Payoneer staleness not listed (FND-5).

rule set / protocol: P-RES§4.1 with AM-0001 complied; AM-0002 complied; P-RES§1.1 and brief constraints complied; L6 and K§13 no violation; implication 5 correctly marks a test purchase as R3.

findings:
FND-1 [Major] UVZ-7; comparison row "TIN for treaty claim" (Vecteezy cell); UX-1; answer item 4; implication 3; OQ7 · AC3; P-RES§3.3; K§2.2 · The Vecteezy tax article limits the Line 6 US TIN rule to contributors "who are not the rights holder", and says: "To receive the treaty rate, a U.S. ITIN number is not required on the W8-BEN form as long as you are the rights holder for all submitted content." The output omits that sentence; the cell reads "US TIN, 'line 6'" and UX-1 sets Vecteezy against Adobe, although for a rights holder the two agree. · Fix: restate Vecteezy's TIN rule with the rights-holder condition and re-scope UX-1.
FND-2 [Major] UTX-4; UX-1 (last sentence); facts row PS-TAX-US-UA (W-8BEN) · AC3; AC6; P-RES§3.2; K§2.2 · Output says "line 10 required for royalty treaty claims". The IRS instructions say royalty claimants complete line 10 only "if the treaty contains different" withholding rates for different types of royalties; the output's own UTX-2 shows one 10% rate for Ukraine. · Fix: quote the line 10 condition exactly and correct the fact row; leave whether it applies to Ukraine as adviser-flagged interpretation.
FND-3 [Major] answer item 1; comparison row "Registration / verification for Ukraine" (Vecteezy and Adobe cells); criteria line 1 · AC1; K§2.2; P-RES§3.3 · Both YES verdicts rest on a Ukraine row in a withholding table. Adobe's page says the table shows treaty rates "based on your country of residence" and says nothing about who may register; it also lists Belarus, where Adobe's region page restricts payouts. Vecteezy's YES has no other support (table from 2021; contributor agreement unread, UG-3). 123RF got UNCLEAR on the same "no bar, no positive signal" evidence. Adobe has independent support in UAD-1 and UAD-4. · Fix: base each verdict only on evidence about registration or service availability; one standard across the four agencies.
FND-4 [Minor] UDT-3 and Dreamstime tax cells / PS-AGENCY-TAX-dreamstime-UA rows; URF-1 and the 123RF ELIG, PAYOUT and TAX rows · RS-CORE-03§3.5; AM-0002 · https://www.dreamstime.com/faqs-detail-6 returned only the page title (2 attempts); https://www.123rf.com/submit/agreement.php returned the 123RF homepage (3 attempts). Unconfirmed: Dreamstime's ITIN and Line 6 rule, US-buyers-only scope and 2010 date; 123RF's clause numbers, 18+ and ID rule, 30% withholding, "relevant country(ies)", fee clause, forfeiture clause and Hong Kong law. No sign of fabrication: URF-2 and URF-4 corroborate methods and minimums. · Fix: producer states how each page was reached (final URL); the cross-check confirms both pages before any row leaves UNVERIFIED.
FND-5 [Minor] UPP-4; answer item 3; implication 2; facts row PS-PAYPROV-payoneer-UA · P-RES§3.3; AC8 · The page says "We will cease services to the impacted Donetsk and Luhansk regions" by "the OFAC deadline of March 21st, 2022" — future tense and blank date placeholders date it to about March 2022. Output marks it "n/s", confidence M, rewrites it as "ceased", and uses it as the only basis for "Payoneer YES" without a staleness flag. The page says "most" customers can keep receiving payments; "marketplaces" not shown to the auditor. · Fix: flag stale, lower confidence, list under contradictions and gaps.
FND-6 [Minor] UPP-2 · P-RES§3.2 · consumer-fees and paypal-fees URLs both returned the same page, "Last Updated: 28, October 2026" (output dates one 2026-09-28). The 3.0–4.0% conversion figure is the Ukraine-region value (4.0% sending, 3.0% converting); page-wide range 2.5–4.5%. · Fix: correct the date; say the percentages are Ukraine-region values.
FND-7 [Note] UBF-1 · RS-CORE-03§3.5 · output says "sales tax/VAT on the customer"; §7(f) as shown reads "Each party will be responsible for any taxes based on its income and receipts." · Fix: quote §7(f) or drop the phrase.
FND-8 [Note] facts for register · AC6; L6§5.1 · several rows share one key. · Fix: orchestrator decides at filing whether to merge or suffix.
FND-9 [Note] "Derived" paragraph after section F; Q-?3 · P-RES§3.3 · the OFAC programme page names only Crimea and refers to "certain regions of Ukraine" in General Licenses 18 and 25; DNR and LNR come from FAQ 1008 alone. The derivation and Q-?3 assume those three regions are the full set. · Fix: the cross-check should confirm the current geographic scope.

verdict: FAIL (three Major: FND-1, FND-2, FND-3; L4§6.1). First FAIL cycle (L4§7).

rule-set feedback: AM-0002 asks A1 to confirm summary-read claims "against the original page", but A1 tooling also summarises — say whether quoted fragments from a second independent fetch count. A research brief asking for YES/NO/UNCLEAR should say what evidence a YES needs (AC1; RS-CORE-01§3.4).
=== END AUDIT ===
