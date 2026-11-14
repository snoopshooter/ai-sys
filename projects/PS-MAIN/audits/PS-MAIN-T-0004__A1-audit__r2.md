<!-- audit of PS-MAIN-A-0003 r2 (task PS-MAIN-T-0004) · tier A1 re-audit (cycle 2) · auditor: Claude Fable 5.2 (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0004 r2 A1 ===
from: A1 auditor (re-audit)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: BRIEF PS-MAIN-T-0004 · PS-MAIN-A-0003 r2 · AUDIT PS-MAIN-T-0004 r1 A1 · DR-0010..DR-0014
auditor model: Claude Fable 5.2   independent: yes (did not produce or brief A-0003; not the r1 auditor; no producer transcript)

scope / sample: all ten r1 responses; rows L3, L9, L12, S9, S13, S15-S17, native-resolution table, answer item 6, C-6, C-7, C-8; every derived figure in the comparison table; 14 of 16 facts rows against at least one cited URL (not PRICE-gemini at its cited URL, not PROV-stability). About 30 page reads through a summarising fetch tool: "confirmed" means the summary and its quoted fragments match the claim, not a full legal read.

source re-check (mandatory FND-1 set): Stability Ultra / Core / SD3.5 formats, sizes and credits confirmed; BFL FLUX 3 Image (no output_format; G-6 holds on 3 of 7 pages), Klein, FLUX.2 [pro], FLUX 1.1 [pro] confirmed; Google interactions-api (image/jpeg only), generate-content (no format field), image-generation guide (C-7 png/jpeg inconsistency) confirmed.
other rows confirmed: L3 (six exclusions), L9, L10-L14, L12 (§2(b) full scope), S2-S4, S6, S8, S10, S15-S17, P1, P2, P6-P8, V1-V3, A1. P3, P4 confirmed only at https://ai.google.dev/pricing?authuser=4, not at the cited URL (FND-11).
not verified by A1: Gemini API terms (L7, L8) and the cited pricing URL (redirect to aistudio.google.com, unreachable); P5; C-8 Markdown half; S11, S14, S18, V4, A2-A6, OSA PDF (L1, L2, L6) not re-opened.

arithmetic: every N and batch N recomputed with floor(100 ÷ p) — all correct (incl. 823 × 30 ÷ 10⁶ = 0.02469 → 4,050; FLUX.2 4 MP 0.075 → 1,333; upscalers 1,000 and 2,222). Answer item 6 consistent. Native MP figures correct. Batch fit correct.

r1 findings: FND-1 [Major] FIXED · FND-2 FIXED · FND-3 FIXED · FND-4 FIXED · FND-5 FIXED · FND-6 FIXED (residual FND-14) · FND-7 FIXED (residual FND-15) · FND-8 FIXED in part (FND-11) · FND-9 FIXED · FND-10 FIXED. None contested.

criteria: 1 MET (FND-12) · 2 MET (FND-13, FND-14) · 3 MET (FND-11) · 4 MET · 5 MET · 6 MET · 7 MET (FND-15) · 8 MET. Criteria/self-check block (DR-0012) present; extended stamp (DR-0014). Method: P-RES§3.1-§3.3 satisfied; L6 and K§13 no issue.

findings:
FND-11 [Minor] P4, C-1, comparison row "Google 2.5 Flash Image (legacy)", PS-TOOL-PRICE-gemini, PS-TOOL-SPEC-gemini · DR-0011 Q-2, P-RES§3.3, K§2.2 · The pricing page as read by A1 (https://ai.google.dev/pricing?authuser=4, "Last updated 2026-10-27 UTC") says Gemini 2.5 Flash Image is deprecated and "will be shut down on October 2, 2026" — a date already past. r2 prices it as "legacy" with N = 2,564 and no shutdown flag, dates the page 2026-06-02, and C-1 reports a "Preview" note. Prices match. Different URL read, so two page versions may exist. · Fix: re-open, record date and 2.5 Flash status, flag or drop the row, restate C-1.
FND-12 [Minor] implication 3, L14, PS-TOOL-LIC-stability · AC1, AC6 · r2 says "Stability indemnity not read either way", but §11 of the cited terms has the user indemnify Stability, expressly including Inputs and Outputs; BFL and Google rows report the equivalent clause. · Fix: add the clause to L14, the facts row and implication 3.
FND-13 [Minor] comparison row "OpenAI gpt-image-2.5 … (no svg/gif)" · K§2.2 · neither guide nor model page says 2.5 lacks SVG/GIF; a negative stated as fact. · Fix: "not stated for 2.5".
FND-14 [Minor] native-resolution table, answer item 3, BFL rows · RS-CORE-02§5.1 · BFL lower bound uses the smallest preset, OpenAI the custom minimum; basis mixed and unstated. · Fix: state basis per row or use one basis.
FND-15 [Note] PS-TOOL-PRICE-stability · L6§5.1 · source cell says "endpoint pages above" instead of URLs. · Fix: list URLs.
FND-16 [Note] C-7, G-5, S8 · further png/jpeg example inconsistencies; 3 Pro 4K non-square sizes are in the guide (G-5 can partly close); heading "3.1 Pro Image" vs model id gemini-3-pro-image. · Fix: update at next refresh.
FND-17 [Note] L7, L8, P5, C-8 and rows not verified by A1 · RS-CORE-03§3.5 · Fix: the OpenAI cross-check opens these pages itself, Google pricing and terms first.

verdict: PASS-WITH-MINORS — no Critical or Major. Four Minors and three Notes logged; FND-11 and FND-12 change what register rows say and should be reflected before the facts are relied on.

rule-set feedback: AC2 still lacks a "where published" qualifier (AM-0003, now ratified); P-RES§4 has no slot for a revision's finding-by-finding response (L3§2.3).
=== END AUDIT ===
