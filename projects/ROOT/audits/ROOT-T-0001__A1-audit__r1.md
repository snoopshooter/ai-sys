<!-- consistency audit (RS-CORE-06) of ROOT-T-0001 r1 (recompilation, branch amend/AM-0011 @ e41c721) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-ROOT 2026-11-15 (condensed; QBATCH answered in DR-0061) -->

=== AUDIT ROOT-T-0001 r1 A1 ===
from: A1 auditor (RS-CORE-06 / RS-CORE-03§4 format)   to: ORCH-ROOT   project: ROOT   risk: R3
stamp: K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 RS-CORE-06@1.0.0 + AM-0001..AM-0011
auditor model: Claude Fable 5.2   independent: yes
scope: 100% of the 11 changed files via the full diff; post-change text read for P-RES, RS-CORE-01, RS-CORE-03, RS-PS-01, RS-PS-04, RS-PS-06, L7, CHANGELOG, L6§5; cross-checks on main (K, L1–L6, P-EXEC, P-ORCH, P-WORK, P-ARB, RS-CORE-02/04/05/06/07/10, DC-*, DL-PS-1/2, RS-PS-05/10, kit.py). Not read: P-OPS, RS-CORE-08/09, WP/SH packs, RS-PS-02/03/07/08/09. No shell (lint not re-run — orchestrator re-ran: 0 errors).
per-AM: AM-0001, 0003, 0004, 0005, 0006, 0007, 0008, 0009, 0010 (RS-CORE-03), 0011 applied verbatim; AM-0002/AM-0010 in P-RES§3.2 merged — all five obligations preserved, AM-0010 sentence 2 compressed (disclosed); AM-0012 not applied (correct). AM order kept; no true conflict. AM-0007 appended (right reading); AM-0010 in RS-CORE-03§3.5 acceptable. MINOR 1.0.0 → 1.1.0 justified. CHANGELOG complete except L7§2.8 collateral. Nothing else changed. Budgets within limits (L4 4.2/7 KB largest; total 126.0 → 128.5 KB).
criteria: 1 MET (lint per orchestrator re-run) · 2 judged by orchestrator from the filed OUTPUT (DR-0061) · 3 MET in substance (L7§2.8 missing) · 4 MET (nothing outside governance/; stat in OUTPUT) · 5 MET (no sweep).
findings:
FND-1 [Minor] RS-PS-06 clause 2.5 (added on amend/AM-0011) vs DL-PS-1§6.2 · RS-CORE-06§3.2, K§4.2 · DL-PS-1§6.2 "strip unrelated metadata" read literally could strip C2PA; §2.5 forbids removing provenance marks the generator's terms protect; K§13.1 compels the narrow reading. · Fix: Lw amendment to DL-PS-1§6.2 excepting provenance metadata, before the first RS-PS-06 task.
FND-2 [Minor] L4§2.1 note vs RS-CORE-01§1.1, §3.1 and RS-PS-01 front matter · "Deep Research tasks have no rule set" vs research briefed under RS-PS-01. · Fix: say which audit plan governs research under a rule set.
FND-3 [Minor] L7§2.4/§2.8 vs tools/kit.py loadset() · research pack lacked L2+L3; L7§2.8 missing from collateral. · Fix: change the tool before AMs are COMPILED; add L7§2.8 to collateral.
FND-4 [Minor] RS-PS-01§2.2 vs §2.4 · two demand-source lists; "own sales" status unclear. · Fix: one list in §2.2, state if exhaustive.
FND-5 [Minor] RS-PS-01§2.2 · "score C" and "band edge" undefined in RS-PS-01. · Fix: define competition bands.
FND-6 [Note] RS-PS-06 §3.1 lacks a provenance column; P-RES§4.1 "open questions" vs QBATCH sentence; RS-CORE-03§3.5 omits dates; L4§2.1 note tighter than P-RES§5.1 (law prevails).
FND-7 [Note] tool/standard names in rule text (Google Trends, C2PA, SynthID, media/01-generated).
FND-8 [Note] P-RES§3.2: AM-0010 sentence 2 compiled, not quoted — Principal to be aware.
FND-9 [Note] P-RES 1.1.0 "never the sole basis" may bear on existing VERIFIED facts resting only on summary reads; no sweep triggered (MINOR).
verdict: PASS-WITH-MINORS (L4§6.1).
QBATCH: Q-?1 Output Report location; Q-?2 lint and diff stat → answered in DR-0061.
rule-set feedback: RS-CORE-05§2.3 cites-by-ID search misses subject-matter conflicts; AM rows need a clause ID per sentence (L1§2.3); RS-CORE-06§3.1 assumes the auditor can run lint; L4§5.1 severities unclear for contradictions inherited verbatim from ratified AMs.
=== END AUDIT ===
