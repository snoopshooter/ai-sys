<!-- re-audit of PS-MAIN-A-0002 r2 (task PS-MAIN-T-0002) · tier A1 · auditor: Claude Fable 5.2 (fresh, not the r1 auditor) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0002 r2 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: BRIEF PS-MAIN-T-0002 · PS-MAIN-A-0002 r2 · AUDIT PS-MAIN-T-0002 r1 A1 · DR-0010 · DR-0011 · DR-0012 · DR-0013
auditor model: Claude Fable 5.2   independent: yes (fresh chat; not the r1 auditor)

scope: 100% of changed rows (#7, #8, #9, #10, #17, #20, #22, #24, #26, #27, answer, implications 4 and 6, register rows 1, 3, 6, 7), response table, criteria + self-check block, QBATCH. Pages re-opened 2026-11-14 (Service Terms ×2 incl. §6, Europe Terms ×2, Usage Policies, Plus plan page, Images 2.5 card, API credits guide, pricing, image guide, 2.5/2.6 flare and chatgpt-image-latest model pages, changelog, deprecations, #15 thread). Same summarising fetch tool as producer (fragment-level confirmation).

r1 findings: FND-1 FIXED holds (Service Terms §6 confirmed; input-side likeness limits; nothing on output ownership/commercial use) · FND-2 holds · FND-3 holds · FND-4 holds · FND-5 holds (arithmetic 474 / 20,000 / 4,050 checked) · FND-6 holds · FND-7 holds · FND-8 holds · FND-9 CONTESTED point UPHELD for the producer ("such as" Plus, Go, Free; Enterprise separately ineligible) · FND-10 holds · FND-11 note holds.

criteria 1–7: MET. Criteria + self-check block (DR-0012): MET. Method (P-RES§3): met.

new findings:
FND-12 [Minor] row #27, register row 7, implication 4 · "live range USD 0.005–0.211" rests on models scheduled for shutdown (gpt-image-1.5, -1-mini, chatgpt-image-latest 2026-12-01; gpt-image-2 2027-02-10) without dates; range changes inside the 30-day TTL. · Fix: flag shutdown dates; say the range is for deprecated models.
FND-13 [Minor] register row 7 · gpt-image-2.6 "Batch 2.50 / 4 / 15" stated flat though the table is only "read as Batch"; only 2.5 Batch image-out 15 is on a page. · Fix: mark 2.6 Batch figures as derived.
FND-14 [Note] row #10 · clauses sit under three headings (Respect privacy / Protect people / Empower people). · Fix: name headings.
FND-15 [Note] rows #7, #8 · one read returned the addendum heading as "Business use of the Services addendum"; #8 omits reverse engineering and reporting-process misuse (not stock-relevant). · Fix: DR-0013 cross-check to quote the heading.
FND-16 [Note] row #24 · guide also requires subscription ≥ 7 days, excludes trials, USD 6,000 annual cap. · Optional.

verdict: PASS-WITH-MINORS (L4§6.1). All eleven r1 findings closed; no new error of substance. FND-12/FND-13 to be reflected when rows enter FACTS (UNVERIFIED pending P-RES§5 / DR-0013 cross-check). PS-TOOL-LIC-chatgpt stays UNVERIFIED (DR-0010). Cycle 2 of 2 ended without FAIL.

rule-set feedback: P-RES§3.3/§4 no slot requiring shutdown dates for deprecated products relied on (FND-12); RS-CORE-03§3.5 — an A1 using the same summarising tool cannot independently confirm wording; DR-0013 / AM-0002 covers this at A2 only.
=== END AUDIT ===
