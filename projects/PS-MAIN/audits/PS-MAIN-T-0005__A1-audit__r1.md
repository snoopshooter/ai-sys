<!-- audit of PS-MAIN-A-0004 r1 (task PS-MAIN-T-0005) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0005 r1 A1 ===
from: A1 auditor   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.0.0 L4@1.0.0 L6@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 RS-CORE-03@1.0.0
refs: BRIEF PS-MAIN-T-0005, PS-MAIN-A-0004 r1, DR-0015
auditor model: Claude Fable 5.2   independent: yes

scope / sample: all 24 candidate rows, the score table, the top-5 recommendation, the seasonal calendar and cited demand sources. Competition counts re-run live on Adobe Stock and Dreamstime for 22 of 24 rows. Filed by the Orchestrator from the auditor's returned report (no transcript on disk); findings are reproduced in full, prose context is condensed.

findings:
FND-1 [Major] score table, C column (Dreamstime) · AC2, P-RES§3.1 (reproducible) · Dreamstime counts in the output are search-index snapshots and do not reproduce live; 10 of 22 re-run counts fall outside ±10 %. Effect on ranking: #7 Skincare C 4 → 3, Σ 21 → 20, which drops it below #5 Abstract and #6 Easter. · Fix: re-measure C with a stated, repeatable method (exact query, filters, date/time), or score C from Adobe Stock alone and label Dreamstime as indicative.
FND-2 [Major] score table rows 5, 9, 11, 12, 13, 16, 17, 20, 23, 24 · AC2, RS-PS-01§3 · no query string recorded, so counts cannot be re-run; row 10 combines two queries without saying how; row 20 used an images-only filter not used elsewhere. · Fix: record the exact query and filters for every row; one method for all rows.
FND-3 [Major] D column rows #10 and #20; interpretation in #4, #5, #11, #16 · K§2.2, L6§3.1 · the cited sources for #10 and #20 do not support the demand claims; the D scores for #4, #5, #11 and #16 are interpretation but are not labelled as such. · Fix: replace or remove the two citations and rescore; label interpretation (E/derived) with method.
FND-4 [Minor] seasonal calendar, Holi 2027 · K§2.2 · output says 22 Mar; Drik Panchang gives 23 Mar (Holika Dahan 22 Mar). · Fix: correct and state which day is meant.
FND-5 [Minor] lead-time column · RS-PS-01§2.4 · timing rule applied inconsistently: Ramadan measured from start date, Lunar New Year and Valentine's from the event day. · Fix: one stated rule.
FND-6 [Minor] G column · RS-PS-01§2.4 · G = 5 given to greeting-card concepts that need legible text, which current generators render unreliably. · Fix: score G ≤ 4 or plan text overlay outside generation.
FND-7 [Note] packet framing · L3§2.2 · header formats inferred (producer noted L2/L3 not in load-set; AM-0008 proposed).
FND-8 [Note] scope · 123RF, Magnific and Vecteezy not measured; acceptable for R1 if stated (it is).
FND-9 [Note] process · producer ran past check-in under the overnight instruction; already recorded as DR-0016.

verdict: FAIL — three Majors (FND-1, FND-2, FND-3). Clusters 1–4 of the recommended top 5 survive on the auditor's re-run, subject to the demand reading for #4 (Mother's Day); recommendation #5 (Skincare) does not survive FND-1. Revision is narrow: re-measure C with recorded queries, fix two citations, label interpretation, rerank.
