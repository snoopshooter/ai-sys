=== BRIEF PS-MAIN-T-0018 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-PS-06@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-06@1.1.0 + AM-0015
model: Claude Opus (vision-capable executor)   audit plan: self-check + A1 (first task under RS-PS-06@1.1.0 → A2 per L4§2.1; image work → Principal review counts as A2 if no A2 provider can view files, AM-0015)
tools allowed: Read (images, repo), Write; Bash with Python/Pillow/exiftool-equivalent locally; no network, no commits   deadline / budget: this session
GOAL (why): The 19 accepted canary images (DR-0083) must meet every target agency's spec before titles/keywords and the test uploads to Adobe Stock, Dreamstime and 123RF.
DELIVERABLE (what, one sentence): 19 final JPEGs in /tmp/final/M-0001/ with names unchanged, the 6 FIX files repaired exactly as instructed, plus a tech table.
INPUTS:
 - Originals (verified): /mnt/user-data/uploads/AI Agents System/PS-MAIN/media/01-generated/PS-MAIN-M-0001-run1-20261116T130618Z/ — never modify these.
 - Curation (accepted): projects/PS-MAIN/outputs/PS-MAIN-A-0014__curation-M-0001__r1.md — KEEP 13 (copy as is unless spec needs a change), FIX 6 with instructions; skip DISCARD A-1015, A-1023.
 - A1 audit of curation: projects/PS-MAIN/audits/PS-MAIN-T-0016__A1-audit__r1.md — FND-1: A-1021 crop must be exact 16:9: remove the left 420 px, then height 2860 at width 5084 (trim 212 px from the top, the floor stays) → 5084×2860; FND-4: for A-1018 prefer a global levels/curves white-point move over a masked lift, check roots for halos.
 - Specs (VERIFIED facts F-0009, F-0014, F-0020): Adobe JPEG sRGB 4–100 MP ≤45 MB; Dreamstime JPEG highest quality sRGB ≥3 MP; 123RF JPEG ≥80% quality ≥6 MP ≤30 MB. Strictest envelope: JPEG, sRGB, ≥6 MP, ≤30 MB.
CONSTRAINTS:
 - RS-PS-06§2.1–2.5, DL-PS-1§6: fixes limited strictly to the instruction; no upscaling needed (all ≥ 14 MP) — do not upscale; KEEP files that already meet spec are copied byte-identical (no re-encode); FIX files re-encoded once at JPEG quality 95, 4:4:4 if possible; keep/assign sRGB (embed the sRGB ICC profile if absent; for KEEP files add the profile without recompression if needed, otherwise record it); keep all existing metadata (EXIF/XMP/C2PA if present) — never strip provenance (DL-PS-1§6.2, K§13.1); record in the tech table whether provenance metadata was present before and after.
 - Before/after check at 100% for every FIX file (crops of the fixed regions saved under /tmp/final/M-0001/_checks/) — no new artifacts.
 - Names unchanged (DL-PS-1§6.3).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-06): Every file meets every target agency's spec; fixed files show no new artifacts (before/after check); names unchanged.
 2. 19 files present; originals untouched (sha256 unchanged).
 3. Tech table: file · dimensions · MP · format · ICC profile · quality · size MB · provenance metadata before/after · OK Adobe/Dreamstime/123RF · action taken.
OUTPUT FORMAT: /tmp/final/M-0001/*.jpg and _checks/; tech table + OUTPUT at projects/PS-MAIN/outputs/PS-MAIN-A-0015__file-prep-M-0001__r1.md.
OUT OF SCOPE: metadata/keywords, uploading, writing to Drive (the orchestrator copies files to 03-final after acceptance).
RELEVANT DECISIONS / FACTS: DR-0017, DR-0083; F-0009, F-0014, F-0020, F-0045 (SynthID).
=== END BRIEF ===
