=== BRIEF PS-MAIN-T-0008 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified amendments in force: AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
model: Claude Opus (general-purpose agent with the built-in browser for raw reads)   audit plan: self-check + A1; corrected facts cross-checked by OpenAI before VERIFIED (P-RES§5, AM-0006)
tools allowed: web search, web fetch, built-in browser (read-only; no sign-in, no account creation, no purchases)   deadline / budget: one session
status: BRIEFED 2026-11-14 — re-brief after the OpenAI cross-check of A-0006 r2 failed (L4§7.2, DR-0034)

GOAL (why): The Principal will choose agencies from 123RF, Adobe Stock, Dreamstime and Vecteezy (DR-0019). The cross-check (projects/PS-MAIN/audits/PS-MAIN-T-0003__A2-audit__r2.md) found that Adobe's "YES (derived)" for Ukraine-resident contributors rested on a page that is not an exhaustive restriction list, and that 123RF's agreement-based facts could not be read. This task looks for affirmative evidence and readable terms.

DELIVERABLE (what, one sentence): A RESEARCH change packet against A-0006 r2 giving, under r2's declared eligibility standard, a re-evidenced Adobe Stock verdict and readable 123RF contributor-agreement facts (or a documented failure to obtain them).

INPUTS: projects/PS-MAIN/research/PS-MAIN-A-0006__ukraine-eligibility-payouts-tax__r2.md (the eligibility standard and the comparison table); projects/PS-MAIN/audits/PS-MAIN-T-0003__A2-audit__r2.md; registers/FACTS.md F-0054, F-0056, F-0060, F-0064.

SCOPE:
 1. A2 FND-1 (Major) Adobe Stock: find official Adobe evidence that affirmatively establishes (or excludes) registration or payout for a Ukraine-resident contributor — e.g. an official list of supported contributor countries, the country list offered by the contributor sign-up or tax-form flow as documented by Adobe, or an official statement. Use r2's standard: (a) affirmative statement/record; (b) an exhaustive restriction list. Restate the verdict and the register rows for PS-AGENCY-ELIG-adobestock-UA.
 2. A2 FND-4 (Note) 123RF: read the current contributor agreement and tax-treaty page in the browser (https://www.123rf.com/submit/agreement.php redirected to the homepage for summarising tools; https://www.123rf.com/tax/taxtreaty.php was not reachable). Re-state URF-1-dependent rows, splitting statements confirmed by the FAQ/blog from agreement-only statements. Keys F-0056, F-0060, F-0064.
 3. A2 FND-2 (Minor) Gemini terms effective date 2026-03-23: correct UGG-2 and PS-TOOL-AVAIL-gemini-UA #2.
 4. A2 FND-3 (Note) Dreamstime: remove the "not reproduced" qualification for UDT-3 (the A2 read the original page), keeping the undated/aging warning.

CONSTRAINTS: primary sources only (P-RES§3.1); raw-read every claim in the browser where possible, quoting the operative wording with the visible date (or "n/s"; "date as shown or in page markup") and access time; mark summary-only reads `read via summary` (AM-0002); never sign in or create an account; report contradictions, don't resolve them (P-RES§3.3); one fact per row; no recommendation (P-RES§1.1). Browser: ToolSearch query "mcp__remote-devices__Claude_Browser__" (max_results 64); get_page_text; request_access scope "site" if asked. End with the criteria/self-check block; questions in a separate QBATCH; stop at the receipt if anything here is unclear (AM-0001, K§7.2).

ACCEPTANCE CRITERIA:
 1. Adobe verdict restated under r2's standard with the affirmative or exhaustive evidence quoted, or UNCLEAR with the pages checked.
 2. 123RF agreement and tax-treaty pages read (or the failure documented with final URLs), rows split by source.
 3. Items 3–4 corrected.
 4. Criteria and self-check block present (AM-0001).

OUTPUT FORMAT: RESEARCH change packet against A-0006 r2 (changed rows and sections only, each complete), written by the producer to projects/PS-MAIN/research/PS-MAIN-A-0008__adobe-eligibility-123rf-terms__r1.md.
OUT OF SCOPE: rows the cross-check confirmed; agency choice; Magnific.
RELEVANT DECISIONS / FACTS: DR-0019, DR-0027, DR-0029, DR-0034; F-0054, F-0056, F-0060, F-0064, F-0072.
=== END BRIEF ===
