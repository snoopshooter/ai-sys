=== BRIEF PS-MAIN-T-0006 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified amendments in force: AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
model: Claude Opus with web research   audit plan: self-check + A1; every corrected or new fact cross-checked by OpenAI before VERIFIED (P-RES§5, AM-0006)
tools allowed: web search, web fetch   deadline / budget: one session
status: BRIEFED 2026-11-14 — re-brief after the OpenAI cross-check of A-0001 r2 failed (L4§7.2, DR-0023)

GOAL (why): The OpenAI cross-check of the agency report (projects/PS-MAIN/audits/PS-MAIN-T-0001__A2-audit__r2.md) confirmed most facts but found one missed policy, one stale upload method, one overstated rule and several wrong dates. The Principal will choose agencies from 123RF, Adobe Stock, Dreamstime and Vecteezy (DR-0019; Magnific out, DR-0018), and their facts must be VERIFIED before any submission (DC-PS§3.3). This task corrects only what the cross-check did not confirm for those agencies.

DELIVERABLE (what, one sentence): A RESEARCH report that answers each cross-check finding listed below as FIXED or CONTESTED (with source), and gives corrected "facts for register" rows for the affected keys only.

INPUTS:
- A-0001 r2: projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md (facts list numbered FR-001..FR-109 in order of appearance).
- The OpenAI cross-check: projects/PS-MAIN/audits/PS-MAIN-T-0001__A2-audit__r2.md.
- registers/FACTS.md (F-0008..F-0037), DR-0017..DR-0023.

SCOPE — findings to answer:
 1. FND-A2-001 (Critical) Vecteezy: AI files excluded from the Editorial collection (AI guidelines page, updated 2026-06-19). Replace gap G7 and the comparison row; add a fact row. Re-read the whole current Vecteezy AI page for any other rule not in r2. Keys PS-AGENCY-AI-vecteezy (F-0028).
 2. FND-A2-003 (Major) Adobe: the cited AU upload page is unreachable; current guidance names SFTP for qualified accounts, not FTP. Replace AD-12 with current official pages; give browser upload, SFTP eligibility, Creative Cloud route and limits, and review time as separate, separately sourced rows (FR-016, FR-023, FR-024). Keys PS-AGENCY-SPEC-adobestock (F-0009), PS-AGENCY-UPLOAD-adobestock (F-0011).
 3. FND-A2-005 (Major) Vecteezy metadata: punctuation is discouraged, not banned (periods, commas, dashes, spaces, apostrophes allowed). Correct FR-094 and re-read FR-095..FR-097. Key PS-AGENCY-META-vecteezy (F-0030).
 4. FND-A2-002 (Major) Vecteezy dates: record the visible updated dates for VZ-1, VZ-3, VZ-5, VZ-7 (rows FR-082..FR-102 that cite them).
 5. FND-A2-006 (Minor) Dreamstime: replace the localized URLs (jp, ar, dk) in FR-040..FR-045 with the canonical official URLs and re-confirm each statement there. Keys F-0015, F-0016, F-0017.
 6. FND-A2-007 (Minor) Getty/iStock: record the publication date as "not visible on page" unless shown.

CONSTRAINTS:
- Primary sources only: each agency's own pages (P-RES§3.1). Record published/updated and access dates (P-RES§3.2). Report contradictions, don't resolve them (P-RES§3.3).
- One fact per row; mark any claim read only through a summarising tool as `read via summary` (AM-0002).
- End the report with the criteria and self-check block; put questions in a separate QBATCH, and stop at the receipt if anything in this brief is unclear (AM-0001, K§7.2).
- No recommendation of which agencies to choose (P-RES§1.1).

ACCEPTANCE CRITERIA:
 1. Each of the six findings answered FIXED or CONTESTED, with source URL and dates.
 2. Corrected rows for every affected key, one fact per row, with canonical official URLs, published/updated date (or "not shown") and access date.
 3. Vecteezy AI policy re-read in full; any further rule not in r2 added as a row.
 4. Contradictions and remaining gaps listed.
 5. Criteria and self-check block present (AM-0001).

OUTPUT FORMAT: RESEARCH packet per P-RES§4, saved by the orchestrator to projects/PS-MAIN/research/ as A-0005.
OUT OF SCOPE: Magnific (DR-0018), including FND-A2-004; agencies that do not accept AI content (already VERIFIED); facts the cross-check confirmed.
RELEVANT DECISIONS / FACTS: DR-0017, DR-0018, DR-0019, DR-0022, DR-0023; F-0009, F-0011, F-0015..F-0017, F-0028, F-0030.
=== END BRIEF ===
