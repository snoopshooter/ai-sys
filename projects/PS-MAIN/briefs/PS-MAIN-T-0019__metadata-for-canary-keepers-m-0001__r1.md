=== BRIEF PS-MAIN-T-0019 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R2   rule set: RS-PS-07@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0 + AM-0015
model: Claude Opus (vision-capable executor)   audit plan: self-check + A1 + A2 (R2, first tasks per rule-set version; the Principal's review counts as A2 if no A2 provider can view the files — AM-0015 by analogy for image-bound metadata, confirmed by the orchestrator at acceptance)
tools allowed: Read (images, repo), Write; Bash read-only (Pillow) under /tmp; no network, no commits   deadline / budget: this session
GOAL (why): The 13 accepted final images (T-0018, byte-identical originals, DR-0084) need titles, descriptions, keywords, categories and AI flags per agency before the canary uploads to Adobe Stock, Dreamstime and 123RF.
DELIVERABLE (what, one sentence): A metadata table for the 13 images plus one upload CSV per agency in that agency's verified format.
INPUTS:
 - Final files: /tmp/final/M-0001/*.jpg (13). View each yourself (the executor must see them, RS-PS-07§1.1); review copies also in /tmp/curation/M-0001/<stem>__view.jpg.
 - Shot lists (subject, use cases): projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r3.md; curation notes: projects/PS-MAIN/outputs/PS-MAIN-A-0014__curation-M-0001__r1.md.
 - Agency metadata and AI facts (VERIFIED): F-0008/F-0010 (Adobe), F-0013/F-0015 (Dreamstime), F-0018/F-0019 (123RF) — the statements are in projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md 'facts for register' (keys PS-AGENCY-AI-*, PS-AGENCY-META-* for adobestock, dreamstime, 123rf) and the T-0006/T-0003 corrections (A-0005 r2, A-0006 r2). Use only VERIFIED statements; where a format detail is UNVERIFIED or missing, say so instead of guessing.
CONSTRAINTS:
 - RS-PS-07§2.1–2.3, DL-PS-2§2 and §4: describe only what is visible; no places, events, identities, brands, trademarks, artist names; English.
 - Adobe: title ≤ 70 characters, omit "generative AI" and prompt parameters in titles; keywords ≤ 49, first 10 most important; "Created using generative AI tools" is set at upload (not in the CSV — note it for the manifest); category per Adobe's list if verified; photorealistic AI as Photos.
 - Dreamstime: description must state the image is AI-generated; category "Illustrations and Clip Art / AI-generated" mandatory.
 - 123RF: follow its verified metadata statements (F-0019) and AI labelling (F-0018).
 - Mother's Day and Graduation images: do not name a specific year or date in titles/keywords (123RF bars dates in images; keep metadata generic and evergreen-safe; season words like "Mother's Day" are allowed).
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-07): Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format.
 2. A table of the limits applied per agency with the fact/statement each comes from, and any format column that could not be verified marked as such.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r1.md (table + limits + OUTPUT) and CSVs projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001-adobestock__r1.csv, …-dreamstime__r1.csv, …-123rf__r1.csv.
OUT OF SCOPE: uploading; editing images; Vecteezy (account pending).
RELEVANT DECISIONS / FACTS: DR-0053, DR-0054, DR-0076, DR-0083, DR-0084; F-0008, F-0010, F-0013, F-0015, F-0018, F-0019, F-0104.
=== END BRIEF ===
