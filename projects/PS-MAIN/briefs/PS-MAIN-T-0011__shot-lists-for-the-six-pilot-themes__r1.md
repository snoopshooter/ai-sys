=== BRIEF PS-MAIN-T-0011 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-02@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0
model: Claude Opus (executor)   audit plan: self-check + A1 (A2: first task under RS-PS-02@1.0.0 — L4§2.1)
tools allowed: Read, Write (repository files only); no web   deadline / budget: this session
GOAL (why): The Principal chose six pilot themes (DR-0054). Shot lists are the next pipeline stage (DC-PS§2.1) and feed the prompt batches for the Gemini generator (DR-0052). Mother's Day 2027 and Graduation 2027 are deadline-bound, so they go first.
DELIVERABLE (what, one sentence): One shot list per pilot theme (six in one document), in the RS-PS-02§3.1 format, people-free, ready for prompt-batch engineering under RS-PS-03.
INPUTS:
 - Themes, buyer use cases, evidence and guardrails: PS-MAIN-A-0009 r4, table C rows 1, 2, 3, 5, 10, 13 and section F — projects/PS-MAIN/research/PS-MAIN-A-0009__pilot-niche-research__r4.md (read only these rows, section F and the "Contradictions and gaps" items they cite).
 - Existing portfolio concepts: none (new portfolio).
 - Profile values (projects/PS-MAIN/profile.md): batch size 20–50 images; max 3 variants per concept; canary on; metadata language English.
 - Generator capabilities (F-0043, VERIFIED): Gemini 3.1 Flash Image — 14 aspect ratios from 1:8 to 8:1 at 1K/2K/4K. Use only these orientations: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9.
 - Agency facts that shape shots (VERIFIED): Adobe allows at most 3 similar images per concept on one page and 3–5 on others — use the stricter 3 (F-0008); Vecteezy excludes AI files from Editorial, so every shot is commercial (F-0075); 123RF bars company/product names, brands, dates and trademarked designs in images (F-0018).
CONSTRAINTS:
 - RS-PS-02§2.1–2.4 in full: use cases from advertising, blog header, presentation, packaging, social media, web banner; per shot: subject, setting, composition, orientation, copy-space position, lighting, mood, axes of variation; vary by composition and use, not trivial changes (DL-PS-1§5); flag QC risk (hands, text, complex machinery, crowds).
 - No people, body parts or hands in any shot (DR-0054: people-free pilot). Hands are a QC risk and are excluded, not just flagged.
 - No readable text, lettering, numbers, logos, brand marks, product trade dress, school crests, named installers, or diplomas with legible text (DL-PS-1§3.1; A-0009 r4 row guardrails). Blank labels and blank cards only.
 - No artist styles, famous works or compositions (L6§2.3, DL-PS-1§2.1).
 - Theme-specific guardrails from A-0009 r4: vertical farming — plausible rack geometry, avoid repetition artifacts (DL-PS-1§4.2–4.3); home energy — plausible heat-pump/solar geometry, no unit trade dress; gradients — strong variety inside the 3-variant limit (similar-content rejection risk, K14); Mother's Day — US date 9 May 2027, no generated lettering, no branded packaging; Graduation — caps, gowns, tassels and diplomas as still life only, no crests or readable text.
 - Size the pilot: 20 shots per theme (≥ 4 use cases each), up to 3 variants per shot. Mark 3–5 shots per theme as canary candidates (simplest, lowest QC risk) — RS-PS-03§2.4 will use them as the pilot prompts.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-02): Covers at least 4 use cases and 20 shots unless the brief says otherwise; no IP elements; variants within limits; no duplicates of existing portfolio concepts.
 2. Each of the six themes has its own shot list of 20 shots covering ≥ 4 use cases; shot IDs unique across the document (`<theme-code>-S<nn>`, theme codes SUR, MOM, FARM, HOME, GRAD, BG).
 3. Zero shots with people, body parts, readable text, brands or protected designs; every shot's orientation is one of the eight allowed ratios; copy-space position stated for every shot.
 4. No two shots in a theme differ only trivially (same subject, setting and composition); variant axes are named per shot and stay ≤ 3.
 5. Each shot carries a QC-risk flag (low / medium / high with reason) and a canary flag; 3–5 canary shots per theme.
 6. Ordering and timing: MOM and GRAD first, with a note that MOM files should be live by about early February 2027 (DR-0049) and GRAD before the season from about 1 May 2027.
OUTPUT FORMAT: One markdown document with a short header (task, revision, date, inputs used), then per theme: a 2–3 line summary (theme, use cases covered, guardrails applied) and a table with columns: shot ID · use case · description (subject; setting; composition; lighting; mood) · orientation · copy space · variants (axes, ≤ 3) · QC risk · canary. End with the RS-CORE-02 self-check block (criteria 1–6 with evidence). Write it to projects/PS-MAIN/concepts/PS-MAIN-A-0011__pilot-shot-lists__r1.md.
OUT OF SCOPE: prompts (RS-PS-03), metadata/keywords (RS-PS-07), themes other than the six, people themes, any web research, editing any file other than the output.
RELEVANT DECISIONS / FACTS: DR-0049 (Mother's Day files live by early Feb 2027); DR-0052 (Gemini); DR-0053 (four agencies); DR-0054 (six themes, people-free); F-0008 (Adobe ≤ 3 similar), F-0018 (123RF image-content rule), F-0043 (Gemini ratios), F-0075 (Vecteezy no AI editorial).
=== END BRIEF ===
