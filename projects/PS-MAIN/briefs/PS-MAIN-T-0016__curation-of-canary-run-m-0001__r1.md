=== BRIEF PS-MAIN-T-0016 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R2   rule set: RS-PS-05@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-05@1.0.0
model: Claude Opus (vision-capable executor, RS-PS-05§5.1)   audit plan: self-check + A1 100% (first batch of the project, L4§4.1) + A2 (R2, first 3 tasks per rule-set version) — channel decided by the orchestrator
tools allowed: Read (images and repository files), Write (output only); Bash for read-only image inspection (Pillow: crops, zoom, histogram) under /tmp   deadline / budget: this session
GOAL (why): Decide which of the 21 canary images (manifest M-0001, DR-0075) go forward to file prep and test submissions, and whether the prompts work well enough to run the full pilot batch. The Principal pre-screened them as good (DR-0077); this is the formal curation.
DELIVERABLE (what, one sentence): A curation table for all 21 images (KEEP / FIX / DISCARD with DL-PS-1§7 reason codes, exact fix instructions, commercial rank) plus a short prompt-feedback section for the full batch.
INPUTS:
 - Originals (verified against provenance sha256): /mnt/user-data/uploads/AI Agents System/PS-MAIN/media/01-generated/PS-MAIN-M-0001-run1-20261116T130618Z/ (21 JPEGs, ~17 MP).
 - Review copies: /tmp/curation/M-0001/<stem>__view.jpg (whole image, 1600 px) and <stem>__q1..q4.jpg (four quadrants at near 100%). Inspect the originals further with Pillow crops where needed (hands/text/edges).
 - Provenance (prompt sent per image, aspect ratio, pixel size): projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv.
 - Shot lists (intended subject, copy space, QC risk per shot): projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md.
 - Portfolio near-duplicate reference: empty for the generated set; the Principal's old Adobe Stock portfolio is not available — note as a limitation.
CONSTRAINTS:
 - RS-PS-05§2.1–2.4 and DL-PS-1§3 (discard rules: text/pseudo-text, logos, watermarks visible, people/body parts, IP, sensitive), §4 (artifacts: anatomy, physics, repetition, edges, copy space), §5 (similarity), §7 (reason codes ANAT, PHYS, ART, TEXT, IP, DUP, WEAK, SENS).
 - Inspect every image at full resolution (all four quadrants at least); a KEEP must have no DL-PS-1§3 violation anywhere in the frame.
 - FIX only for defects RS-PS-06 can repair without regenerating (crop, clone small artifact, straighten, colour/levels); give the exact instruction (region, operation). Anything else is DISCARD.
 - Check the copy space stated in the shot list is actually clean.
 - Rank keepers 1..n by commercial usefulness (stock buyers' use cases in the shot list).
 - Do not move, rename or edit any image; output is the table only.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-05): 100% of files decided; every discard coded; no kept image violates DL-PS-1§3; similarity limits met.
 2. Each row cites what was inspected (view + quadrants; extra crops if any) and the specific location of any defect.
 3. Prompt feedback: per theme, what worked/failed and concrete prompt changes for the full batch (A-0013 r2).
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0014__curation-M-0001__r1.md — header, curation table (file · asset ID · shot · decision · reason codes · location/notes · fix instruction · rank), summary counts, prompt feedback, limitations, RS-CORE-02 OUTPUT block.
OUT OF SCOPE: post-processing, metadata, moving files to 02-curated (the orchestrator does that after acceptance), regenerating images.
RELEVANT DECISIONS / FACTS: DR-0054 (people-free), DR-0057 (similarity), DR-0075, DR-0077; F-0008 (Adobe ≤ 3 similar), F-0009 (Adobe 4–100 MP, JPEG, sRGB), F-0018 (123RF no brands/dates), F-0045 (SynthID).
=== END BRIEF ===
