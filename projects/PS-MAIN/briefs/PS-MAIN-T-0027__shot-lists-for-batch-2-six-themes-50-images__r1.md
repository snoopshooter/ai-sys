=== BRIEF PS-MAIN-T-0027 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-02@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0
model: Claude Opus (executor subagent)   audit plan: self-check + A1 (A2: first task per rule-set version, then 1 in 10 — L4§2.1)
tools allowed: Read, Write (repository files only); no web   deadline / budget: this session
GOAL (why): The next batch is chosen (A-0021 r2 accepted, DR-0157; themes per DR-0155). Shot lists are the next pipeline stage and feed RS-PS-03 prompt batches. Mother's Day and Graduation are deadline-bound (files live by ~9 Feb and ~1 Feb 2027 on Adobe), so they go first.
DELIVERABLE (what, one sentence): One shot-list document for batch 2 — six themes, exactly 50 shots (one image per shot), in the RS-PS-02§3.1 format, people-free, ready for RS-PS-03.
INPUTS:
 - projects/PS-MAIN/research/PS-MAIN-A-0021__next-batch-themes__r2.md §C (rows 1–6), §E, §F and §G (concept tables G1–G6 with allocation MOM 10 · GRAD 10 · SUR 9 · FATHER 8 · PODIUM 6 · FARM 7, cuts and reserves).
 - Existing portfolio to avoid duplicating: the 10 canary subjects (A-0017 r17 §2; A-0011 r3 rows SUR-S02, SUR-S09, HOME-S06, HOME-S13, GRAD-S04, GRAD-S11, FARM-S14, MOM-S15, MOM-S08, BG-S13) and A-0011 r3 shot rows generally (do not repeat a pilot shot).
 - DR-0156: Adobe rejected MOM-S15 (pink peonies in a pitcher) for similar content. Replace A-0021 G1 #4 (peony border) and G5 #4 (peony-framed podium) with reserve concepts or re-specify them with a different named species; every Mother's Day floral shot names a distinct species and composition; none is peony-dominant.
 - AM-0018 (RATIFIED, registers/AMENDMENTS_PENDING.md): metadata will be checked per agency for specificity, so each shot should have a nameable subject (species, variety, material, use) where the concept allows.
 - Profile: batch 20–50; max 3 variants per concept; canary on; English metadata. Generator Gemini 3.1 Flash Image ratios (F-0043): use only 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9.
 - Agency facts: Adobe ≤ 3 similar (F-0008); 123RF bars names, brands, dates, trademarked designs (F-0018).
CONSTRAINTS: RS-PS-02§2.1–2.4 in full (use cases, per-shot fields, variation by composition and use, QC-risk flags); no people, body parts or hands (DR-0054); no readable text, numbers, logos, brand marks, trade dress, crests, flags with countable geometry, legible diplomas (DL-PS-1§3.1); no artist styles (L6§2.3); generic unidentifiable backgrounds (no landmarks or skylines that identify a place). One image per shot (variants listed as axes for later, ≤ 3, but the batch generates one per shot).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-02): covers ≥ 4 use cases per theme; no IP elements; variants within limits; no duplicates of existing portfolio concepts.
 2. Exactly 50 shots with the A-0021 r2 allocation; shot IDs `<code>-B2-S<nn>` with codes MOM, GRAD, SUR, FATH, POD, FARM.
 3. Zero shots with people, body parts, readable text, brands or protected designs; allowed ratios only; copy-space position for every shot.
 4. DR-0156 applied: no peony-dominant shot; distinct named species per Mother's Day floral shot; each shot checked against the 10 canary subjects and A-0011 r3 (state the check).
 5. Each shot has a QC-risk flag (low/medium/high + reason), a canary flag (2 canary shots for the whole batch, lowest risk, one MOM and one GRAD), and a nameable-subject note for metadata (AM-0018).
 6. Order: MOM, GRAD first, then SUR, FATH, POD, FARM, with the live-by notes.
OUTPUT FORMAT: one markdown document written to projects/PS-MAIN/outputs/PS-MAIN-A-0023__batch-2-shot-lists__r1.md: header (task, revision, date, inputs), per theme a 2–3 line summary and a table (shot ID · use case · description (subject; setting; composition; lighting; mood) · orientation · copy space · variant axes · QC risk · canary · nameable subject). End with the RS-CORE-02 Output Report (criteria ticks, self-check, limitations). Write proposed or quoted clause references in lint-safe form (e.g. "RS-PS-02 clause 3.1").
OUT OF SCOPE: prompts (RS-PS-03), metadata (RS-PS-07), themes beyond the six, web research, any other file.
RELEVANT DECISIONS / FACTS: DR-0054, DR-0155, DR-0156, DR-0157; AM-0018; F-0008, F-0018, F-0043.
=== END BRIEF ===
