=== BRIEF PS-MAIN-T-0023 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R2   rule set: RS-PS-07@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.1.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 RS-PS-07@1.0.0 + AM-0015, AM-0016
model: Claude (executor, vision)   audit plan: self-check + A1 + A2 (AM-0016: Principal's recorded review counts as A2 for image-bound work)
tools allowed: Read, Write (repo files only); view review copies of the 13 KEEP images if available in /tmp/curation/M-0001/ or the staged 03-final copies under /mnt/user-data/uploads/   deadline: this session
GOAL (why): DR-0093 — Adobe's portal requires a Category; A-0016 r2 left it blank. M-0002 (Route W, by name, DR-0094) needs one category per image.
INPUTS: A-0016 r2 (projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r2.md and its adobestock r2 CSV); category list in projects/PS-MAIN/research/PS-MAIN-A-0019__adobe-categories__r1.md (names only; codes UNVERIFIED and must not be used); Adobe guidance F8 there (core subject or message; States of mind = abstract concepts; Graphic resources = backgrounds, textures).
TASK: for each of the 13 KEEP images in A-0016 r2, choose exactly one category NAME from the 21-name list, with a one-line reason tied to the image's core subject; nothing else in the metadata changes.
CRITERIA: 1 every KEEP image has one category name spelled exactly as in the list; 2 each choice cites the image and the guidance; 3 titles/keywords byte-identical to A-0016 r2; 4 no numeric codes anywhere.
DELIVERABLE: projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r3.md (A-0016 r2 content + Category column/table + §0 change note) and projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001-adobestock__r3.csv (Category column holds the NAME, marked 'portal drop-down name; not for CSV upload').
=== END BRIEF ===
