=== BRIEF PS-MAIN-T-0001 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
model: Claude Opus with web research   audit plan: A1 + cross-provider check of P1 facts (P-RES§5)
tools allowed: web search, web fetch   deadline / budget: one session

GOAL (why): Submissions to any agency are blocked until its policy facts are VERIFIED (DC-PS§3.3). This research unblocks the pilot.

DELIVERABLE (what, one sentence): A RESEARCH report establishing, for each target agency, the facts behind FACTS keys PS-AGENCY-AI, PS-AGENCY-SPEC, PS-AGENCY-META and PS-AGENCY-UPLOAD, plus PS-TOOL-LIC for each generation tool.

INPUTS:
- Target agencies: <fill from profile, e.g. 3–5 agencies>
- Generation tools and plans: <fill from profile>
- FACTS research backlog rows for PS (registers/FACTS.md)

CONSTRAINTS:
- Primary sources only for policy statements: the agency's own contributor terms, help centre or official blog (P-RES§3.1).
- Record the published/updated date and access date of every source (P-RES§3.2).
- If an agency's policy is unclear or contradictory across its own pages, report the contradiction; do not resolve it (P-RES§3.3).
- No recommendations on which agencies to use — options and implications only (P-RES§1.1).

ACCEPTANCE CRITERIA:
 1. Every agency × key cell answered or explicitly marked "not found" with the pages checked.
 2. Every statement has a source URL, published date (or "undated") and access date.
 3. Contradictions and gaps listed separately.
 4. "Facts for register" section has one row per statement, with proposed TTL per L6§5.2.
 5. Each tool licence answer quotes at most one short phrase and otherwise paraphrases.

OUTPUT FORMAT: RESEARCH packet per P-RES§4.
OUT OF SCOPE: earnings estimates, niche advice, account creation.
RELEVANT DECISIONS / FACTS: none yet.
=== END BRIEF ===
