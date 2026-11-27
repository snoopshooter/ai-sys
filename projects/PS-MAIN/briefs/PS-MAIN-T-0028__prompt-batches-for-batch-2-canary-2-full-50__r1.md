=== BRIEF PS-MAIN-T-0028 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-03@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0
model: Claude Opus (executor subagent)   audit plan: self-check + A1 (A2: first task per rule-set version, then 1 in 10 — L4§2.1)
tools allowed: Read, Write (repository files only); Bash for read-only CSV validation   deadline / budget: this session
GOAL (why): The Principal asked to start batch-2 generation as soon as everything is ready (DR-0159). Prompt batches are the runner's input (RS-PS-04, DR-0052); the 2-image canary goes first.
DELIVERABLE (what, one sentence): Two prompt-batch CSVs in the runner's format — a canary batch (the 2 canary shots) and a full batch (all 50 shots, one image each) — plus a notes/Output Report file.
INPUTS:
 - Accepted batch-2 shot list: projects/PS-MAIN/outputs/PS-MAIN-A-0023__batch-2-shot-lists__r2.md (50 shots; canaries MOM-B2-S07 and GRAD-B2-S02; QC column; nameable subjects) and its A1 audit(s) in projects/PS-MAIN/audits/PS-MAIN-T-0027__A1-audit__*.md (apply any Minors/Notes that affect prompts; DR-0160: GRAD-B2-S01 tubing continuity and GRAD-B2-S05 crayon/sleeve text as named risks in their negative prompts; GRAD-B2-S10 hanging on a hook, partial view, clearly not a cap resting beside a prop).
 - Runner format: tools/samples/PS-MAIN-sample-prompt-batch__r1.csv and the pilot CSVs projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r2.csv / PS-MAIN-A-0013__prompt-batch-full__r2.csv as style references (header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`; variant V1; parameters empty or `seed=<int>`; image count 1; pilot flag yes/no).
 - Generator facts (VERIFIED): F-0043 (Gemini 3.1 Flash Image ratios), F-0045 (SynthID). No negative-prompt field — the runner appends "Avoid: …".
 - Lessons: DR-0156 (Adobe similar-content rejection — keep each prompt's subject and composition specific and distinct); AM-0018 (metadata must be specific — prompts should render the named subject recognisably).
CONSTRAINTS: RS-PS-03 in full; one prompt per shot (V1 only); photographic terms (subject, setting, lens, light, composition, mood); no artist, brand or work names (DL-PS-1§2.1); copy-space position and a no-text instruction inside every prompt; every negative prompt includes text, letters, numbers, logos, watermark, signature, people, hands, faces, body parts, plus the row's QC risks; self-contained prompts, 40–110 words, English; shot IDs as in A-0023 (e.g. MOM-B2-S07); rows ordered MOM, GRAD, SUR, FATH, POD, FARM.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-03): one row per variant; zero forbidden names; parameters valid; aspect ratios match the shot list.
 2. Canary CSV = 2 rows (MOM-B2-S07, GRAD-B2-S02; pilot flag yes); full CSV = 50 rows (pilot flag yes for the 2 canary rows, no otherwise); both validated with `python3 tools/ps_generate.py --dry-run` against a scratch manifest under /tmp or an equivalent CSV check (report the result).
 3. Every prompt has copy-space wording and a no-text instruction; every negative prompt has the base avoid list plus row QC risks.
 4. Prompt-relevant audit Minors/Notes from the A-0023 audits are reflected.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-T-0028__notes-and-output-report__r1.md (RS-CORE-02 OUTPUT with counts, validation result, decisions). Clause references in lint-safe form ("RS-PS-03 clause 2.1").
OUT OF SCOPE: manifests, running the generator, metadata, changing shots.
RELEVANT DECISIONS / FACTS: DR-0052, DR-0054, DR-0156, DR-0159; AM-0018; F-0043, F-0045.
=== END BRIEF ===
