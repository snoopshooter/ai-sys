=== BRIEF PS-MAIN-T-0001 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
model: Claude Opus with web research   audit plan: self-check + A1; P1 facts cross-checked by OpenAI before VERIFIED (P-RES§5)
tools allowed: web search, web fetch   deadline / budget: one session

GOAL (why): The Principal asked for research before choosing agencies (DR-0003). No submission may happen until the chosen agencies' facts are VERIFIED (DC-PS§3.3). This report gives the Principal the options and the facts to choose.

DELIVERABLE (what, one sentence): A RESEARCH report that (a) identifies which major stock agencies currently accept AI-generated images from contributors, and (b) for each accepting agency establishes the facts behind FACTS keys PS-AGENCY-AI, PS-AGENCY-SPEC, PS-AGENCY-META and PS-AGENCY-UPLOAD, plus its contributor royalty model, in a comparison the Principal can choose from.

INPUTS:
- Generator the Principal uses: ChatGPT Plus image generation (OpenAI). Its licence is researched separately in PS-MAIN-T-0002 — do not duplicate, but DO record any agency rule about which generation tools or tool licences are acceptable.
- FACTS research backlog, PS rows (registers/FACTS.md).
- Profile: projects/PS-MAIN/profile.md (niches: any; budget USD 100/month).

SCOPE:
- Candidates: the stock agencies and marketplaces with the largest contributor programmes. Screen up to 10; give full facts for every one that accepts AI-generated images (cap 6; if more than 6 accept, take the 6 with the largest buyer reach and list the rest).
- For agencies that do NOT accept AI-generated images: one line each with the source, so the Principal sees why they are excluded.

CONSTRAINTS:
- Primary sources only for policy statements: the agency's own contributor terms, help centre or official announcements (P-RES§3.1).
- Record published/updated date (or "undated") and access date for every source (P-RES§3.2).
- If an agency's own pages contradict each other, report the contradiction; do not resolve it (P-RES§3.3).
- Options and implications only — no recommendation of which agencies to choose (P-RES§1.1). A neutral comparison table is required.
- Out of scope for now: contributor eligibility by country, payout methods and tax forms (pending Principal question Q-0001; follow-up task).
- Paraphrase; quote at most one short phrase per source.

ACCEPTANCE CRITERIA:
 1. Screening list covers at least 8 agencies, each marked ACCEPTS / DOES NOT ACCEPT / UNCLEAR, with a source.
 2. For each accepting agency, every key (AI policy & labelling, technical specs, metadata limits & format, upload methods & quotas, royalty model) is answered or explicitly "not found" with the pages checked.
 3. Every statement has source URL, published date (or "undated") and access date.
 4. Contradictions and gaps listed separately.
 5. A neutral comparison table across accepting agencies.
 6. "Facts for register" section: one row per statement, key per FACTS backlog naming (e.g. PS-AGENCY-AI-<agency>), proposed TTL per L6§5.2.
 7. Open questions listed, including anything that depends on the generator's licence (T-0002) or the Principal's country (Q-0001).

OUTPUT FORMAT: RESEARCH packet per P-RES§4, saved by the orchestrator to projects/PS-MAIN/research/.
OUT OF SCOPE: niche advice, earnings estimates beyond the published royalty model, account creation, country eligibility.
RELEVANT DECISIONS / FACTS: DR-0003. FACTS register is empty (all keys unverified).
=== END BRIEF ===
