=== BRIEF PS-MAIN-T-0032 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-03@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0
model: Claude Sonnet (executor subagent, DR-0166)   audit plan: self-check + one Codex audit (AM-0019)
tools allowed: Read, Write (repository files only); Bash for read-only CSV validation   deadline / budget: this session
GOAL (why): Batch 3 (DR-0176) shot list A-0028 r3 is accepted (DR-0179). Prompt batches are the runner's input (RS-PS-04, DR-0052). New themes need pilot prompts generated and reviewed before the full batch (RS-PS-03 clause 2.4, DR-0161), so the 9 canary rows go first and are not paid for twice.
DELIVERABLE (what, one sentence): Two prompt-batch CSVs in the runner's format — a canary batch (the 9 canary shots) and a remainder batch (the other 41 shots), one image each — plus a notes/Output Report file.
INPUTS:
 - Accepted batch-3 shot list: projects/PS-MAIN/outputs/PS-MAIN-A-0028__batch-3-shot-lists__r3.md (50 shots; canaries SUMR-B3-S01, S07, S10; SKIN-B3-S02, S06, S09; BTS-B3-S01, S06, S10; QC column; nameable subjects).
 - Its acceptance DR in registers/DECISIONS.md (grep "A-0028") and the Codex audits projects/PS-MAIN/audits/a2/PS-MAIN-T-0031__A2-audit__r1.md, __r2.md, __r3.md (r1 rows were later replaced; use r3 content): apply every Minor/Note that affects prompts (re-specified shots, extra negative-prompt risks).
 - Runner format: tools/samples/PS-MAIN-sample-prompt-batch__r1.csv and batch-2 CSVs projects/PS-MAIN/outputs/PS-MAIN-A-0024__prompt-batch-b2-canary__r1.csv / PS-MAIN-A-0025__prompt-batch-b2-full__r1.csv as style references (header `shot ID,variant,prompt,negative prompt,parameters,aspect ratio,image count,pilot flag`; variant V1; parameters empty or `seed=<int>`; image count 1; pilot flag yes/no).
 - Generator facts (VERIFIED): F-0043 (Gemini 3.1 Flash Image ratios), F-0045 (SynthID). No negative-prompt field — the runner appends "Avoid: …".
 - Lessons: DR-0156 (Adobe similar-content rejection — keep each prompt's subject and composition specific and distinct); AM-0018 (prompts must render the named subject recognisably so metadata can be specific). Batch-2 prompts in this style produced 50/50 usable images (DR-0167, DR-0169).
CONSTRAINTS: RS-PS-03 in full; one prompt per shot (V1 only); begin each prompt "Photorealistic stock photograph:"; photographic terms (subject, setting, lens, light, composition, mood); no artist, brand or work names (DL-PS-1 clause 2.1); copy-space position and a no-text instruction inside every prompt; every negative prompt includes text, letters, numbers, logos, watermark, signature, people, hands, faces, body parts, plus the row's QC risks (SKIN rows add: labels, printed packaging, pseudo-text, brand marks; BTS rows add: printed notebook covers, letters or numbers on supplies, brand marks; HOME rows add: readable displays, digits, manufacturer logos, house numbers); self-contained prompts, 40–110 words, English; shot IDs exactly as in A-0028; rows in A-0028 order (SUMR, SKIN, BTS, SUR, HOME).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-03): one row per variant; zero forbidden names; parameters valid; aspect ratios match the shot list.
 2. Canary CSV = 9 rows (the 9 canaries, pilot flag yes); remainder CSV = 41 rows (pilot flag no); union = the 50 A-0028 shots, no overlap; both validated with `python3 tools/ps_generate.py --dry-run` against a scratch manifest under the system temp directory, or an equivalent CSV check (report the result).
 3. Every prompt has copy-space wording and a no-text instruction; every negative prompt has the base avoid list plus row QC risks and the theme additions above.
 4. Prompt-relevant audit Minors/Notes are reflected (list them in the notes file).
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0029__prompt-batch-b3-canary__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-A-0030__prompt-batch-b3-remainder__r1.csv, projects/PS-MAIN/outputs/PS-MAIN-T-0032__notes-and-output-report__r1.md (RS-CORE-02 OUTPUT with counts, validation result, decisions). Clause references in lint-safe form ("RS-PS-03 clause 2.1").
OUT OF SCOPE: manifests, running the generator, metadata, changing shots beyond what the audit requires.
RELEVANT DECISIONS / FACTS: DR-0052, DR-0054, DR-0156, DR-0161, DR-0176, DR-0177, DR-0178, DR-0179; AM-0018; F-0043, F-0045.
=== END BRIEF ===
