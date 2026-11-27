=== BRIEF PS-MAIN-T-0025 ===
from: ORCH-PS-MAIN   to: RES
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-01@1.1.0
model: <per L7§1, e.g. Claude Opus | Sonnet>   audit plan: self-check + A1 (A2: first task per rule-set version, then 1 in 10 — L4§2.1)
tools allowed: <none | web search | …>   deadline / budget: <…>
GOAL (why): The canary is done (DR-0148): 123RF 10/10 approved; Adobe Stock submitted, result pending; Dreamstime 0/12 refused on metadata ("info issues"). The Principal wants the next submission batch chosen on evidence: which images to generate next, so the batch sells and passes review on all three agencies.

DELIVERABLE (what, one sentence): One RESEARCH artifact recommending the themes and concepts for the next batch (about 40–60 images across 4–6 themes), each with demand, competition, seasonal timing and acceptance-risk evidence, plus a concrete concept list per theme.

INPUTS: projects/PS-MAIN/research/PS-MAIN-A-0009__pilot-niche-research__r3.md (pilot ranking and method); projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md (what the pilot made); projects/PS-MAIN/runs/PS-MAIN-canary-outcome-review-20261127__r1.md (canary outcome); the canary assets (10 files, themes surreal still life, Mother's Day, vertical farming, home energy, abstract backgrounds, graduation; list in projects/PS-MAIN/outputs/PS-MAIN-A-0017__canary-package__r17.md §2); profile pilot themes (projects/PS-MAIN/profile.md); registers/FACTS.md agency rows (AI policy, categories, limits: F-0008…F-0013, F-0105…F-0132).

SCOPE:
 1. Seasonal calendar from today (2026-11-27) with agency lead times: which events still fit (e.g. Valentine's Day, Easter 2027, spring, Mother's Day 2027, graduation 2027, summer) and which are too late; state the lead-time assumption per agency.
 2. Demand signals (dated 2026 sources first: agency trend reports such as Adobe Stock Creative Trends, Shutterstock/123RF/Dreamstime trend posts, search-trend data) and competition (Adobe Stock live result counts, en-US, logged out, asset type All, per DR-0026 method; Dreamstime counts indicative only).
 3. Keep or drop each pilot theme: say whether more images in it are worthwhile (portfolio depth vs saturation), using the canary result where it says anything (123RF approval says little about demand; say so).
 4. Acceptance risk per theme for AI content on each agency (no people per the people-free pilot rule unless you show strong evidence and flag it; no IP, logos, landmarks with restrictions, news-like content; Dreamstime's AI rules and the "too general" refusal pattern: themes that allow specific, describable subjects score better).
 5. Recommend 4–6 themes with a ranked concept list (8–12 concepts each: subject, composition, copy-space use, why it sells), tagged by agency fit.

FLOW: check in; if anything is unclear return a RECEIPT + QBATCH and stop; otherwise research and write the artifact.
CONSTRAINTS: RS-PS-01; DR-0026 count method; primary sources first (P-RES§3.1); at most one short quoted phrase per source; mark summary-only reads "read via summary" (AM-0002); every claim dated and sourced; estimates labelled; no shot lists or prompts (those come in the next task); questions in a QBATCH.
ACCEPTANCE CRITERIA:
 1. RS-PS-01§4.1 criteria (≥15 candidate themes scored with labels, ≥ one third evergreen, method stated).
 2. Seasonal fit computed from today with stated lead times.
 3. Each recommended theme has demand, competition, timing and acceptance-risk evidence, and 8–12 concepts.
 4. Facts for the register listed separately.
OUTPUT FORMAT: one RESEARCH packet written to projects/PS-MAIN/research/PS-MAIN-A-0021__next-batch-themes__r1.md (RS-PS-01§4 / P-RES§4).
OUT OF SCOPE: metadata rules, Dreamstime resubmission, upload process (task T-0026), prompts.
RELEVANT DECISIONS / FACTS: DR-0026, DR-0054 (pilot themes), DR-0087 (canary), DR-0148 (outcome and plan); F-0013 (Dreamstime AI rules), F-0113 (Dreamstime quota scaling).
=== END BRIEF ===
