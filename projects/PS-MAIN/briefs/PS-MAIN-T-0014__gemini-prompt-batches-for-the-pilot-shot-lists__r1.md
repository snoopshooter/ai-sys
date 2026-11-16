=== BRIEF PS-MAIN-T-0014 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-03@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
model: Claude Opus (executor)   audit plan: self-check + A1 + A2 (first task under RS-PS-03@1.0.0 — L4§2.1)
tools allowed: Read, Write (repository files only); Bash for read-only CSV validation   deadline / budget: this session
GOAL (why): The pilot shot lists are accepted (A-0011 r3, DR-0069). Prompt batches are the input the Gemini runner needs (DR-0052, RS-PS-04); the canary batch goes first to check size, quality and Drive saving before the full batch.
DELIVERABLE (what, one sentence): Two prompt-batch CSVs in the runner's format — a canary batch (one prompt per canary shot, its V1) and a full batch (one prompt per enumerated variant of all 120 shots) — plus a short notes file.
INPUTS:
 - Accepted shot lists: projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md (120 shots, 245 variants, 21 canary shots marked "yes (V1)").
 - A1 r3 audit Minors/Notes to apply in the prompts: projects/PS-MAIN/audits/PS-MAIN-T-0013__A1-audit__r1.md (SUR-S10 V2 visible hover cue + avoid balloons covering the strawberry; HOME-S09 light patches kept off the copy wall, "window" as an avoid term; SUR-S15 V2 slightly raised camera; keep explicit distinctions for MOM-S03, HOME-S12, GRAD-S17 vs GRAD-S06).
 - Runner format (tools/samples/PS-MAIN-sample-prompt-batch__r1.csv): header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`; variant as V1/V2/V3; parameters empty or `seed=<int>` only; aspect ratio from the shot's orientation; image count 1; pilot flag yes/no.
 - Generator facts (VERIFIED): F-0043 (Gemini 3.1 Flash Image; ratios incl. 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9), F-0045 (SynthID). Gemini has no negative-prompt field — the runner appends the negative prompt as "Avoid: …".
CONSTRAINTS:
 - RS-PS-03§2.1–2.4: one prompt per variant; photographic terms (subject, setting, lens, light, composition, mood); never artist, brand or work names (DL-PS-1§2.1); avoidance terms for failure modes (text, letters, numbers, logos, watermark, signature, people, hands, plus row-specific risks named in the shot list QC column).
 - Each prompt states the copy-space position for that variant in plain words (e.g. "empty plain background on the left half for text") and the "no text" constraint inside the prompt text as well.
 - People-free (DR-0054): every negative prompt includes people, hands, faces, body parts.
 - Prompts are self-contained (no "same as V1"); 40–110 words each; English.
 - Canary batch = exactly the 21 canary shots, V1 only, pilot flag yes. Full batch = all 245 variants, pilot flag yes for the 21 canary V1 rows, no otherwise; rows ordered MOM, GRAD, SUR, FARM, HOME, BG.
 - Shot IDs in the CSV keep the A-0011 form (e.g. MOM-S01).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-03): One row per variant; zero forbidden names (checked against DL-PS-1§2.1); parameters valid for the tool; aspect ratios match the shot list.
 2. Canary CSV has 21 rows; full CSV has 245 rows; both parse with the runner's validator (`python3 tools/ps_generate.py --dry-run` against a scratch manifest under /tmp is allowed, or an equivalent CSV check — report the result).
 3. Every prompt includes copy-space wording and a no-text instruction; every negative prompt includes text, logos, watermark, people, hands.
 4. The A1 r3 Minors listed in INPUTS are reflected in the named rows.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0012__prompt-batch-canary__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-A-0013__prompt-batch-full__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-T-0014__notes-and-output-report__r1.md (RS-CORE-02 OUTPUT with counts, validation result, decisions).
OUT OF SCOPE: manifests, running the generator, metadata/keywords, changing shots.
RELEVANT DECISIONS / FACTS: DR-0052, DR-0054, DR-0057, DR-0060, DR-0069; F-0043, F-0044, F-0045.
=== END BRIEF ===
