=== BRIEF PS-MAIN-T-0005 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 P-RES@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 RS-PS-01@1.0.0
model: Claude Opus with web research   audit plan: self-check + A1 + A2 (first task under RS-PS-01@1.0.0 — L4§2.1)
tools allowed: web search, web fetch   deadline / budget: one session

GOAL (why): The pilot needs its first concept clusters. Niches are open ("any", DR-0003), so demand data decides (RS-PS-01). This work does not depend on which agencies or which image API the Principal picks, so it can run before those choices.

DELIVERABLE (what, one sentence): A ranked table of at least 15 candidate stock-image themes with buyer use cases, demand and competition evidence, scores, lead times and risks, and the top 5 recommended concept clusters for the pilot, per RS-PS-01.

INPUTS:
- Profile projects/PS-MAIN/profile.md: niches any; avoid nothing beyond L6§9 and agency rules; batch size 20–50.
- Candidate agencies (from PS-MAIN-A-0001, facts UNVERIFIED): Adobe Stock, Dreamstime, 123RF, Magnific (formerly Freepik), Vecteezy. Public search-result counts on these agencies may be used as competition signals.
- No portfolio exists yet (no RS-PS-10 output) — skip own-sales signals.
- Today is 2026-11-14. Seasonal themes need at least 3 months' lead time (RS-PS-01§2.1): earliest seasonal target is mid-February 2027.

CONSTRAINTS:
- RS-PS-01§2.3: exclude themes that inherently need IP, real people, brands or editorial context (DL-PS-1§3).
- Agencies differ on AI-generated people (PS-MAIN-A-0001: Dreamstime may reject all AI people). Mark each theme "people needed: yes/no" so the Principal can filter; do not exclude people themes for that reason alone.
- Label every demand or competition figure as measured (with source and date) or estimate (with method) — K§2.2.
- Generation quality fit: judge against what current image models handle well or poorly in general (hands, text, crowds, fine machinery); the specific API is not chosen yet.
- Paraphrase sources; quote at most one short phrase per source.

ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-01§4.1): ≥15 candidates and ≥5 recommendations; every score backed by evidence or marked as an estimate; no IP-dependent themes; seasonal themes dated.
 2. Each theme shows: buyer use cases, demand evidence, competition evidence, scores (demand, competition-inverse, generation fit, lead time, IP-risk-inverse), "people needed" flag, risks.
 3. At least one third of candidates are evergreen (not seasonal).
 4. The method for each signal is stated so the work can be repeated next cycle.

OUTPUT FORMAT: RESEARCH packet (P-RES§4) whose findings section contains the RS-PS-01§3 ranked table and the top-5 list.
OUT OF SCOPE: shot lists (RS-PS-02), prompts, agency selection, earnings forecasts.
RELEVANT DECISIONS / FACTS: DR-0003, DR-0008. FACTS: none verified yet.
=== END BRIEF ===
