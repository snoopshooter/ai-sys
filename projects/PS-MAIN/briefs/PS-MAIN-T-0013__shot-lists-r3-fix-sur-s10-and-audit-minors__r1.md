=== BRIEF PS-MAIN-T-0013 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-02@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
model: Claude Sonnet (executor; Opus rate-limited, L7§1 allows Sonnet for execution)   audit plan: self-check + A1 (100% of changed rows) + A2 check of SUR-S10 and the changed rows (DR-0065)
tools allowed: Read, Write (repository files only); Bash only to count rows (read-only check script under /tmp)   deadline / budget: this session
GOAL (why): T-0011 closed after its second FAIL (L4§7.2, DR-0065). A-0011 r2 is sound except one Major (SUR-S10) and a set of Minors. Fixing them gives an accepted shot list so prompt engineering (RS-PS-03) can start for the Gemini pilot.
DELIVERABLE (what, one sentence): PS-MAIN-A-0011 r3 — A-0011 r2 with SUR-S10 fixed and the listed Minors resolved, everything else unchanged.
INPUTS:
 - Base: projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r2.md (copy it, then edit only the rows named below).
 - Audits: projects/PS-MAIN/audits/PS-MAIN-T-0011__A1-audit__r2.md (FND-1–FND-6) and projects/PS-MAIN/audits/PS-MAIN-T-0011__A2-audit__r2.md (FND-1–FND-7).
 - Decisions: DR-0056 (GRAD live by early Feb 2027), DR-0057 (trivial variants: rotation, mirror, small shift of the same image — inside a shot too; canary = one variant per canary shot), DR-0065.
CONSTRAINTS:
 - SUR-S10 (A2 FND-1, Major): either cut it to one variant (V1 only) or replace V2 with a clearly different viewpoint, scale class, arrangement/count, structure or focal design; not a reposition of the same assembly.
 - HOME-S18 stays as is (A2 FND-6 accepts wide vs closer as a scale-class change).
 - Resolve: HOME-S12 V1 and HOME-S04 V2 geometry vs copy space (FND-2); subject placement + copy area on each variant line for MOM-S04 V2, GRAD-S03 V2, GRAD-S17 V2 (drop "bokeh behind" in top-down), SUR-S15 V2, FARM-S08 V2, FARM-S14 V2, HOME-S15 V2 (FND-3); name the missing QC risks on MOM-S04 (person in bed), GRAD-S14 (numerals/lettering on balloons), SUR-S07 (bulb base markings), FARM-S09 (vehicles, signage), HOME-S17 (signage, people, visible plug/cable) (FND-4); make HOME-S09 and BG-S15 ratings consistent with the §0 scale and keep HOME at ≥ 3 genuinely low-risk canaries — swap a canary if needed (FND-5); MOM-S03 V2 "close crop" wording (A1 FND-6).
 - Touch no other row. Keep IDs, counts per theme within ±2 images of r2, total ≤ 245, all r2 guardrails (no people, text, brands, famous works; allowed ratios; ≤ 3 variants).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-02): Covers at least 4 use cases and 20 shots unless the brief says otherwise; no IP elements; variants within limits; no duplicates of existing portfolio concepts.
 2. SUR-S10 has no variant pair that is a reposition/shift of the same image (DR-0057 (1)).
 3. Every finding listed above is resolved in the named row, and no other row changed (a diff list of changed rows is given).
 4. Canaries: 3–5 per theme, all rated low under the §0 scale.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md (full consolidated document, change log r2 → r3 at the top: finding → row → change) and projects/PS-MAIN/outputs/PS-MAIN-T-0013__output-report__r1.md (RS-CORE-02 OUTPUT with counts per theme and the changed-row list).
OUT OF SCOPE: any other row; prompts; new themes; editing other files.
RELEVANT DECISIONS / FACTS: DR-0049, DR-0054, DR-0056, DR-0057, DR-0065; F-0008, F-0018, F-0043, F-0075.
=== END BRIEF ===
