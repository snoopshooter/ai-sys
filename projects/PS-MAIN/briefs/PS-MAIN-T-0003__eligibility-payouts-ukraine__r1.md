=== BRIEF PS-MAIN-T-0003 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: — (Deep Research per P-RES)
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
model: Claude Opus with web research   audit plan: self-check + A1; P1 facts cross-checked by OpenAI before VERIFIED (P-RES§5)
tools allowed: web search, web fetch   deadline / budget: one session
status: DRAFT — starts when PS-MAIN-T-0001 is accepted (its ACCEPTS list is this task's input)

GOAL (why): The Principal is a tax resident of Ukraine (DR-0006). Whether an agency is a real option depends on whether a Ukraine-resident contributor can register, get verified, receive payouts and complete the required tax forms. This completes the facts the Principal needs to choose agencies.

DELIVERABLE (what, one sentence): A RESEARCH report establishing, for every agency marked ACCEPTS in PS-MAIN-T-0001, whether a Ukraine-resident contributor can open and verify an account, which payout methods and minimum thresholds apply to Ukraine, and which tax forms or tax-information steps the agency requires from a non-US contributor resident in Ukraine — plus, for the four image-generation APIs in PS-MAIN-T-0004 (OpenAI, Google Gemini, Black Forest Labs, Stability AI), whether a Ukraine-resident customer can sign up and pay (DR-0011).

INPUTS:
- ACCEPTS list and agency facts from PS-MAIN-T-0001 (projects/PS-MAIN/research/PS-MAIN-A-0001…): Adobe Stock, Dreamstime, 123RF, Magnific (formerly Freepik), Vecteezy.
- API list from PS-MAIN-T-0004 (projects/PS-MAIN/research/PS-MAIN-A-0003…).
- DR-0006 (Ukraine), profile projects/PS-MAIN/profile.md.

CONSTRAINTS:
- Primary sources: each agency's own contributor terms, help centre and payout pages; payout providers' own country-availability pages (e.g. PayPal, Payoneer, Skrill) for Ukraine; tax-authority or agency pages for tax forms (P-RES§3.1).
- Record published/updated and access dates (P-RES§3.2). Report contradictions, don't resolve them (P-RES§3.3).
- Explain tax steps only as the agencies and official sources describe them (e.g. which form an agency asks for, whether a treaty rate field exists). Mark any tax interpretation as interpretation and note that the Principal should confirm with a tax adviser. No personal tax advice.
- No recommendation of which agencies to choose (P-RES§1.1).

ACCEPTANCE CRITERIA:
 1. For each ACCEPTS agency: registration/verification availability for Ukraine — YES / NO / UNCLEAR with source.
 2. Payout methods available to Ukraine residents, minimum payout and fees where published, each with source.
 3. Tax-information requirements for a non-US contributor resident in Ukraine (form names, treaty-rate fields if present), each with source.
 4. Any sanctions-, restriction- or region-related notes found on official pages, with source.
 5. Updated neutral comparison table: T-0001 columns + eligibility + payout + tax columns.
 6. "Facts for register" rows (keys PS-AGENCY-ELIG-<agency>-UA, PS-AGENCY-PAYOUT-<agency>-UA, PS-AGENCY-TAX-<agency>-UA) with proposed TTL per L6§5.2.
 7. For each of the four APIs: availability for Ukraine (OpenAI's unnamed "exceptions" investigated), account/payment requirements where published, each with source; keys PS-TOOL-AVAIL-<api>-UA.
 8. Contradictions, gaps and open questions listed.

OUTPUT FORMAT: RESEARCH packet per P-RES§4, saved by the orchestrator to projects/PS-MAIN/research/.
OUT OF SCOPE: Ukrainian domestic tax obligations of the Principal (adviser topic); niche or earnings advice.
RELEVANT DECISIONS / FACTS: DR-0006, DR-0003, DR-0011.
=== END BRIEF ===
