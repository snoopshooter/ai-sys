=== BRIEF PS-MAIN-T-0009 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 · ratified amendments in force: AM-0001..AM-0009 (DR-0020)
model: Claude Opus (general-purpose agent; writes its own packet)   audit plan: self-check + A1 + A2
tools allowed: web search, web fetch, built-in browser (read-only) for source reads; competition counts are collected by the separate browser data-collection job (DR-0026)   deadline / budget: one session
status: BRIEFED 2026-11-14 — re-brief of PS-MAIN-T-0005 after its second FAIL cycle (L4§7.2, DR-0037)

GOAL (why): The Principal will adopt the pilot's five concept clusters for shot lists (RS-PS-02, DR-0003). The T-0005 ranking (PS-MAIN-A-0004 r1 + r2-interim + r2 change packet + Addendum 1) passed the Claude audit but failed the OpenAI cross-check (projects/PS-MAIN/audits/PS-MAIN-T-0005__A2-audit__r2.md): two top-5 rows were scored on search queries much narrower than their themes, and one row's demand score did not follow the stated rubric. This task fixes those points and produces one consolidated artifact.

DELIVERABLE (what, one sentence): One consolidated RESEARCH artifact (r3) of the full 25-row ranking and top-5 recommendation, with theme-wide competition counts for the rows that lacked them, written as a single complete document (no change packets).

INPUTS: projects/PS-MAIN/research/PS-MAIN-A-0004__pilot-niche-research__r1.md, …__r2-interim.md, …__r2.md (change packet + Addendum 1); projects/PS-MAIN/runs/PS-MAIN-T-0005__adobe-stock-counts__2026-11-14.md and …__adobe-stock-count-row25__2026-11-14.md; audits PS-MAIN-T-0005__A1-audit__r2.md and PS-MAIN-T-0005__A2-audit__r2.md; DR-0015, DR-0026, DR-0033, DR-0037.

SCOPE:
 1. A2 FND-2 (Major) + A1 r2 FND-1/FND-6: for every row whose competition query is narrower than its theme — at least rows 1 (surreal still life), 7 (unbranded skincare/cosmetic scenes), 8 (multigenerational family) and 10 (home energy transition) — define theme-wide Adobe Stock queries in advance: one query that covers the whole theme, or up to three named queries scored from the highest count. Stop at the RECEIPT with the query list so the orchestrator can run the browser data job (step 2 of the flow below). Then rescore C from the new counts with the unchanged bands, and say which rows are within 10% of a band edge.
 2. A2 FND-1 (Major): rescore row 15 (practical AI at work) under the stated demand rubric (D5 needs a theme-specific signal dated 2026), or cite a verifiably dated 2026 theme-specific primary source.
 3. A2 FND-3/FND-4 (Minor): K18 date 2026-05-28; replace K20 with Gartner's current 2026 forecast (February 2026) if confirmed.
 4. A1 r2 FND-3/FND-4/FND-5/FND-7: label rows 17/18 lead times as estimates with the assumption; one quoted phrase per source; cite K1a for the family-demand sentence; fix row 16's basis label.
 5. Re-rank with AM-0007 tie-breaks and restate the top 5; list any recommendation that still depends on a disclosed weakness.

FLOW: (1) check in; return a RECEIPT with the theme-wide query list (row · theme · queries · aggregation) and stop. (2) The orchestrator runs the browser data job with the run-file protocol and sends you the counts. (3) Write the consolidated r3.

CONSTRAINTS: RS-PS-01 and DR-0026 as applied in A-0004 (event-date lead time; Adobe Stock live counts, en-US, logged out, asset type All; Dreamstime indicative only); primary sources first (P-RES§3.1); quote at most one short phrase per source; mark summary-only reads `read via summary` (AM-0002); no IP-dependent themes; no people themes in the top 5 unless the scores put them there; criteria and self-check block; questions in a separate QBATCH; stop at the receipt if anything here is unclear (AM-0001, K§7.2). No shot lists, prompts or agency choice.

ACCEPTANCE CRITERIA: RS-PS-01§4.1 criteria as in T-0005 (≥15 candidates, all scored with labels, ≥ one third evergreen, method stated), plus: every competition query covers its whole theme or names its aggregation; the top 5 follows the scores; one consolidated document.

OUTPUT FORMAT: one complete RESEARCH packet (RS-PS-01§4 / P-RES§4), written by the producer with the Write tool to projects/PS-MAIN/research/PS-MAIN-A-0009__pilot-niche-research__r3.md; facts for register included.
OUT OF SCOPE: new themes beyond the 25; other agencies' counts; changing the bands or rubrics.
RELEVANT DECISIONS: DR-0015, DR-0026, DR-0033, DR-0037; AM-0007 (ratified).
=== END BRIEF ===
