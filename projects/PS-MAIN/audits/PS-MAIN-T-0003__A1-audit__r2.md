<!-- audit of PS-MAIN-A-0006 r2 (task PS-MAIN-T-0003) · tier A1 re-audit (cycle 2) · auditor: Claude Fable 5.2 (independent; also wrote the r1 audit) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

=== RECEIPT PS-MAIN-T-0003 r2 A1 ===
type: execution (A1 re-audit, cycle 2 of 2)   rule set: RS-CORE-03@1.0.0   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 (+ AM-0001..AM-0009)
independence: did not produce or brief PS-MAIN-A-0006; saw no producer transcript (L4§3.1, §3.3); did write the r1 audit.
inputs received: /tmp/audit_PS-MAIN-T-0003_r2.md; the r1 audit. inputs missing: A-0001 r2, A-0003 r2, texts of DR-0027 and DR-0029 (relied on the orchestrator's summary). r1 artifact not opened.
questions: none blocking
=== END RECEIPT ===

=== AUDIT PS-MAIN-T-0003 r2 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
refs: BRIEF PS-MAIN-T-0003 · PS-MAIN-A-0006 r2 · AUDIT PS-MAIN-T-0003 r1 A1 · DR-0018 · DR-0027 · DR-0029 · AM-0001 · AM-0002 · AM-0003
auditor model: claude-fable-5-2   independent: yes

scope / sample: not a batch. 21 source pages re-opened 2026-11-14. The fetch tool summarises and caps quotes at about 125 characters, so "confirmed" = matching quoted fragments, not a full original-page read; AM-0002 confirmation still falls to the P-RES§5 cross-check.
- Changed rows confirmed: UVZ-7, UTX-4, UPP-2 (both URLs), UPP-4, USN-3, USN-4.
- Confirmed in substance only: UBF-1 (second sentence of §7(f) returned as paraphrase) and USN-5 (body summarised, heading verbatim).
- Eligibility basis confirmed: UAD-1, UAD-4, UDT-4. Spot-checks confirmed: UAD-3, UAD-5, UVZ-4, UPP-5, UPP-6, USN-1, UOA-1, UGG-1. Confirmed with a gap: UVZ-9 (date not shown).
- Not readable: UDT-3 (title only) and URF-1 (123RF homepage) — same as r1 and the producer's r2 re-read; two corroboration searches found nothing usable.
- Not re-opened: all other rows (r1-confirmed rows unchanged). Not verifiable from the packet: the 15 carried comparison rows and F-ID statuses; the TTL split and keys against the DR-0027 text.
- Negative claim (UG-16): the OFAC programme page shows no determination adding regions under EO 14065; Kherson and Zaporizhzhia do not appear; one web search surfaced none. Cannot prove the negative; stays with the cross-check.

r1 findings:
| FND | r1 sev. | Status | Evidence |
|---|---|---|---|
| FND-1 | Major | FIXED | Vecteezy article: "a U.S. ITIN number is not required on the W8-BEN form as long as you are the rights holder for all submitted content"; Line 6 US TIN limited to "those who are not the rights holder". UVZ-7, Vecteezy cell, UX-1 and register row carry the condition. Residual wording overreach = new FND-1. |
| FND-2 | Major | FIXED | IRS instructions contain the Line 5 sentence as quoted, the Line 10 "only if" condition, and "if the treaty contains different withholding rates for different types of royalties". PS-TAX-US-UA rows corrected; line 10 for Ukraine left to the adviser. |
| FND-3 | Major | FIXED | One evidence standard stated and applied to all four; withholding tables excluded; Vecteezy → UNCLEAR. Adobe YES (derived) only on UAD-1/UAD-4; Dreamstime YES on UDT-4, flagged aging; all re-confirmed. |
| FND-4 | Minor | FIXED as directed; claims stay unverified | Page access recorded; UDT-3 and URF-1 downgraded to L; UG-14 and SR marks added. Both pages again failed. Carried as new FND-2. |
| FND-5 | Minor | FIXED | UPP-4 dated ≈ March 2022, L, stale-flagged; "most" quoted; UX-11, UG-15 added. Re-read returned "You can continue receiving payments from marketplaces and clients as normal" — producer's wording confirmed. UPP-6 titled "How to withdraw money from Payoneer to Ukraine", names UAH, USD, EUR. |
| FND-6 | Minor | FIXED | Both URLs return "PayPal Consumer Fees \| PayPal UA", "Last Updated: 28, October 2026"; South East Europe row includes Ukraine at 4.0% and 3.0%. |
| FND-7 | Note | FIXED; producer's note valid | §7(f) second sentence lets BFL charge the customer sales, use, excise and VAT on use of FLUX Services; r1 phrase supported; r1 evidence was incomplete. |
| FND-8 | Note | FIXED (aid) | "#" numbering per key present; merge/suffix is the orchestrator's filing decision. |
| FND-9 | Note | FIXED | EO 14065 §1(a)(i) and §8(e), and GL 18(a) in 87 FR 47621, confirmed as quoted; "such other regions" caveat carried; DR-0029 applied. |

criteria: 1 MET (four verdicts, one declared standard; "YES (derived)" labelled) · 2 MET (123RF minimums on 2014 blog + unreproduced read, flagged; fee gaps honest, AM-0003) · 3 MET with reservations (Dreamstime/123RF tax on single unreproduced reads, flagged L — FND-2; Vecteezy summary wording overreaches — FND-1) · 4 MET · 5 MET with reservations (carried rows unverifiable from the packet) · 6 MET (DR-0027 text not available to check the split) · 7 MET · 8 MET.

rule set / protocol: P-RES§4.1 with AM-0001 complied; AM-0002 complied; P-RES§3.3 complied; P-RES§1.1 and brief constraints complied; L4§7.1 and P-EXEC§5.1 complied; L6 and K§13 no violation; implication 5 correctly treats a test purchase as R3.

findings (new numbering for r2):
FND-1 [Minor] answer item 4; comparison row "TIN for treaty claim" (Vecteezy cell); implication 3; third interpretation bullet; response row FND-1 · K§2.2; P-RES§3.3 · Vecteezy says only "a U.S. ITIN number is not required" for rights holders and is silent on a foreign TIN; Adobe says "a US or foreign TIN is not required". The summaries say a rights holder "needs no TIN" at both and "the two agree". UVZ-7, UX-1 ("no ITIN") and register row PS-AGENCY-TAX-vecteezy-UA #2 are worded correctly. Minor because source and register rows are accurate and OQ7 routes line 5/6 to the adviser (Major if summary accuracy is read as part of AC3). · Fix: say "no US ITIN" for Vecteezy wherever "no TIN" appears; note Vecteezy is silent on a foreign TIN.
FND-2 [Minor, carried from r1 FND-4] UDT-3; URF-1; all SR rows; answer item 4 · RS-CORE-03§3.5; AM-0002; P-RES§3.2 · both pages unreadable in r1, the producer's r2 re-read and this audit. Unconfirmed: Dreamstime's ITIN/Line 6 rule, US-buyers scope, 2010 date; all 123RF clause content. Answer item 4 ("all four use US withholding, 30% by default") lacks the SR flag for 123RF. Otherwise honestly flagged; no sign of fabrication. · Fix: the cross-check reads both original pages before any SR row leaves UNVERIFIED; no SR row may support R2/R3 work (L6§5.3).
FND-3 [Note] facts row PS-AGENCY-TAX-vecteezy-UA #3 (Published 2021-06-11); UVZ-9 · P-RES§3.2 · date not shown to the auditor in either cycle; UVZ-9 has the "producer read" caveat, the register row does not. · Fix: carry the caveat or mark n/s until cross-checked.
FND-4 [Note] UTX-4; PS-TAX-US-UA #3; UX-1 · P-RES§3.3 · the 10/2021 form has lines 6a (foreign TIN) and 6b (box where no foreign TIN is legally required); "What's New": "New lines 6a and 6b". Output says "line 6" (the IRS sentence quoted also does), but the 6b route is not mentioned. · Fix: mention 6a/6b alongside the quote; application for the adviser.
FND-5 [Note] UBF-1 ("§7(f) in full"); USN-5 · RS-CORE-03§3.5; AM-0002 · second sentence of §7(f) and the body of 31 CFR 589.306 returned only as paraphrase; substance matches, verbatim unconfirmed. · Fix: the cross-check confirms the verbatim text.

verdict: PASS-WITH-MINORS (no Critical or Major; L4§6.1). The three r1 Majors are fixed. Every register row stays UNVERIFIED until the P-RES§5 cross-check (AM-0006).

rule-set feedback: AM-0002 — A1 tooling summarises and caps quote length; say whether an independent second fetch with matching fragments counts. RS-CORE-01§3.4 — a brief asking for YES/NO/UNCLEAR should define the evidence each value needs. P-RES§3.2 — no rule for a source read once and not reproducible; the "SR, confidence L, cross-check before leaving UNVERIFIED" handling used here could be made the rule.
=== END AUDIT ===
