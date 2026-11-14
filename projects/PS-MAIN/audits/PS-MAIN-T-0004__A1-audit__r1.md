<!-- audit of PS-MAIN-A-0003 r1 (task PS-MAIN-T-0004) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0004 r1 A1 ===
from: A1 auditor   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: BRIEF PS-MAIN-T-0004, PS-MAIN-A-0003 r1, DR-0011
auditor model: Claude Fable 5.2   independent: yes

scope / sample: 100% of rows (L1–L15, S1–S14, P1–P8, V1–V4, A1–A6), comparison table, facts rows, all derived figures. 33 of 35 cited URLs loaded; the Google pricing and image-generation pages redirect to a host the auditor's fetch tool cannot open. Fetch tool summarises; "confirmed" = summary and quoted fragments match, not a full legal read.

source re-check: confirmed — OpenAI Services Agreement PDF (§4.1–4.4, §3.3(e), §12.2, §16.1); Service Terms incl. modified-output exclusion (one exclusion missing, FND-3); Usage Policies dates; sharing policy; Gemini terms (indemnity: incorporated Google APIs Terms unexamined, FND-9); BFL Developer Terms; BFL Service Terms §2(b)/§3 (scope understated, FND-2); Stability terms/FAQ; OpenAI S1–S6 (IPM on 2.5-flare page only); S10; BFL S11/S12/A5; Stability S13/S14/A6; OpenAI P1/P2 (823-token example labelled 2.6, FND-5); BFL P6/P7; Stability P8; V1/V3/V4; A1/A2/A4. Not verified: S7 (models), S8, S9, V2, P3–P5 (Google pages unreachable, FND-8). A3 "batch up to 24 h" not on cited page (FND-4).

arithmetic: all 50 standard N and 12 batch N recomputed with floor(100 ÷ p) — all correct; 823 × 30 / 1e6 = 0.02469 correct; FLUX.2 4 MP 0.075 correct; batch-fit figures correct.

criteria:
1 MET (completeness defects FND-2, FND-3).
2 NOT MET (partly) — output formats missing for BFL and Stability, partial for Google (FND-1).
3 MET (Google prices unverified by A1, FND-8).
4 MET.
5 MET.
6 MET.
7 MET with Minor (FND-7).
8 MET.

method: P-RES§3.1, §3.2, §3.3, §1.1 satisfied; L6 and K§13 no issue.

findings:
FND-1 [Major] §2 SPEC, G-6, G-7, S9 · AC2, L4§5.1 · No formats for BFL or Stability, only "examples show png and jpeg" for Google; one reference page per provider consulted. Formats feed RS-PS-06. · Fix: check each provider's per-endpoint API reference for the output-format parameter; if none published, list the pages checked.
FND-2 [Minor] L11, answer item 2, PS-TOOL-LIC-bfl · AC1, P-RES§3.3 · §2(b) also grants BFL rights to sub-license, distribute, reproduce, modify, adapt, publicly perform and display, royalty-free, for operating/improving services and developing new products. · Fix: state full scope and purposes.
FND-3 [Minor] L3, PS-TOOL-LIC-openai · AC1 · sixth exclusion missing (Output from content of a Third Party Offering); exclusion (iv) also covers fine-tuning files. · Fix: list all six or mark partial.
FND-4 [Minor] A3 · K§2.2, RS-CORE-03§3.5 · "Batch turnaround up to 24 h" not on the cited api-key page. · Fix: cite the right page or remove.
FND-5 [Minor] §6 row 1, P1 · K§2.2 · example labelled GPT-Image-2.6; row says "2.6 / 2.5". · Fix: label 2.6 only; note no 2.5 example.
FND-6 [Minor] answer items 3 and 5; native-resolution table · RS-CORE-02§5.1 · "164 to 12,500" vs table max 20,000; OpenAI min 1.05 vs 0.66 MP in S2; Google "about 16.8" vs "about 17.1", and 512 px tier ignored. · Fix: reconcile or state exclusions.
FND-7 [Minor] facts rows; packet framing · L6§5.1, L3§2.2, L2§2.1, L2§8.1 · fact rows point to rows ("as P3/P4") and short labels, not URLs; no packet header; QBATCH in output without L2§2.2 fields. · Fix: self-contained rows with URLs; header; L2§2.2 in future.
FND-8 [Note] S7–S9, V2, P3–P5, C-1 · Google pages unreachable for A1; a forum thread title reports inconsistent 3.1 Flash Image pricing (not read). · Fix: OpenAI cross-check covers every Google claim first.
FND-9 [Note] L7 · incorporated Google APIs Terms not examined. · Fix: record as gap or check.
FND-10 [Note] C-2 · guide explains non-square sizes can use fewer tokens; reclassify as explained observation.

verdict: FAIL — one Major (FND-1). All reachable price, licence, provenance and availability claims confirmed; revision is narrow.

rule-set feedback: P-RES§4 doesn't say whether a Research task owes an RS-CORE-02§4 Output Report; AC2 lacks a "where published" qualifier (unlike AC4), so an honestly reported gap fails the criterion.

QBATCH (A1): Q-?1 [impact I] Does a Deep Research task owe an RS-CORE-02 Output Report? A) yes, further Major; B) no; C) no for this task, amend P-RES§4. Recommended C. → answered in DR-0012.
=== END AUDIT ===
