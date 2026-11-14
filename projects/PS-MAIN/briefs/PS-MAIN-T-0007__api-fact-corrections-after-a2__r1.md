=== BRIEF PS-MAIN-T-0007 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified amendments in force: AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
model: Claude Opus (general-purpose agent with the built-in browser for raw reads, DR-0026 precedent)   audit plan: self-check + A1; every corrected or new fact cross-checked by OpenAI before VERIFIED (P-RES§5, AM-0006)
tools allowed: web search, web fetch, built-in browser (read-only; no sign-in, no purchases)   deadline / budget: one session
status: BRIEFED 2026-11-14 — re-brief after the OpenAI cross-check of A-0003 r2 failed (L4§7.2, DR-0032)

GOAL (why): The Principal will choose the image-generation API (DR-0008) from OpenAI, Google Gemini, Black Forest Labs and Stability AI. The OpenAI cross-check (projects/PS-MAIN/audits/PS-MAIN-T-0004__A2-audit__r2.md) confirmed 13 of 16 fact keys; three keys and two dates need correcting before the comparison is reliable.

DELIVERABLE (what, one sentence): A RESEARCH report that answers each listed finding as FIXED or CONTESTED (with source), with corrected "facts for register" rows for the affected keys only and a corrected Google row for the comparison table.

INPUTS:
- A-0003 r2: projects/PS-MAIN/research/PS-MAIN-A-0003__generation-api-options-research__r2.md
- The OpenAI cross-check: projects/PS-MAIN/audits/PS-MAIN-T-0004__A2-audit__r2.md
- The A1 re-audit: projects/PS-MAIN/audits/PS-MAIN-T-0004__A1-audit__r2.md
- registers/FACTS.md (F-0038..F-0053), DR-0032.

SCOPE — findings to answer:
 1. A2 FND-1 (Major) Google pricing: the official pricing page (https://ai.google.dev/gemini-api/docs/pricing) lists Nano Banana 2.1 and Gemini 3.1 Flash Lite Image. Record their standard and batch per-image prices by resolution, recompute images per USD 100 (floor(100 ÷ p)), correct P5, C-1, G-5, the Google comparison rows and PS-TOOL-PRICE-gemini (F-0044).
 2. A2 FND-4 (Minor) + A1 FND-11 (Minor) Google pricing date and Gemini 2.5 Flash Image status: record the page's visible update date or "n/s"; establish from the official pricing, models and deprecation pages whether Gemini 2.5 Flash Image is legacy, deprecated or shut down (the A1 read "will be shut down on October 2, 2026"; the A2 read it listed as legacy), quoting each page. Key PS-TOOL-SPEC-gemini (F-0043).
 3. A2 FND-3 (Minor) Gemini authentication: record the authorization-key / service-account-bound key rules and the rejection of unrestricted standard keys from https://ai.google.dev/gemini-api/docs/api-key. Key F-0043.
 4. A2 FND-2 (Minor) OpenAI Service Terms date: record the currently displayed update date and state whether the API indemnity wording (six exclusions) changed in that revision. Key PS-TOOL-LIC-openai (F-0038; VERIFIED — report, don't rewrite, unless the wording changed).
 5. A2 FND-5 (Note) + A1 FND-12 (Minor) Stability licence: find an accessible official page with the commercial-use wording (the cited https://docs.stability.ai/faq.md was unreachable), and add the Terms §11 user indemnity (including Inputs and Outputs). Key PS-TOOL-LIC-stability (F-0050).
 6. A1 FND-13 and FND-14 (Minor): state "not stated for 2.5" for GPT-Image-2.5 SVG/GIF; state the native-resolution basis (preset vs custom minimum) per provider row.

CONSTRAINTS:
- Primary sources only: providers' own pages (P-RES§3.1). For every price, licence and date claim, read the original page in the built-in browser (raw read) and quote the operative wording with the page's visible date or "n/s" and the access time; mark any claim read only through a summarising tool as `read via summary` (AM-0002). Record published/updated and access dates (P-RES§3.2). Report contradictions, don't resolve them (P-RES§3.3).
- Browser: load the built-in browser tools with ToolSearch query "mcp__remote-devices__Claude_Browser__" (max_results 64); read with get_page_text; never sign in, never click purchase/upgrade/submit; if a site needs approval and request_access exists, request it with scope "site".
- One fact per row. End with the criteria and self-check block; questions in a separate QBATCH, and stop at the receipt if anything here is unclear (AM-0001, K§7.2).
- No recommendation of which provider to choose (P-RES§1.1).

ACCEPTANCE CRITERIA:
 1. Each of the six scope items answered FIXED or CONTESTED, with source URL, quoted wording, visible date (or "n/s") and access date.
 2. Corrected Google price rows and recomputed images-per-USD-100 figures (standard and batch) for every listed Google image model and resolution.
 3. Corrected rows for F-0043, F-0044 and F-0050, one fact per row, raw-read where possible.
 4. Contradictions and remaining gaps listed.
 5. Criteria and self-check block present (AM-0001).

OUTPUT FORMAT: RESEARCH packet per P-RES§4 as a CHANGE PACKET against A-0003 r2 (only the changed rows and sections, each complete; "unchanged from r2" for the rest), written by the producer to projects/PS-MAIN/research/PS-MAIN-A-0007__api-fact-corrections__r1.md.
OUT OF SCOPE: rows the cross-check confirmed; provider choice; any account sign-up or purchase.
RELEVANT DECISIONS / FACTS: DR-0008, DR-0017, DR-0024, DR-0026, DR-0032; F-0038, F-0043, F-0044, F-0050.
=== END BRIEF ===
