=== BRIEF PS-MAIN-T-0020 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R3   rule set: RS-PS-08@1.0.0
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016
model: Claude Opus (executor)   audit plan: self-check + A1 + A2 (R3) + Principal approval of each manifest (quoting ID and checksum, CLAUDE.md)
tools allowed: Read, Write (repo only); Bash read-only (kit.py checksum, lint); no network, no commits, no external actions   deadline / budget: this session
GOAL (why): First test submissions of the pilot to the three ready agencies (DR-0076): 10 images each, to learn acceptance, review time and whether untagged-sRGB and C2PA files pass, before the full batch.
DELIVERABLE (what, one sentence): A package listing and one Action Manifest per agency (Adobe Stock, Dreamstime, 123RF) for the 10 canary images, ready for the Principal's approval.
INPUTS:
 - Canary set (DR-0087): A-1014, A-1020, A-1011, A-1016, A-1019, A-1009, A-1022, A-1026, A-1008, A-1013 — final files in the Principal's synced Drive: "/Users/denys/Library/CloudStorage/GoogleDrive-khokdp@gmail.com/My Drive/AI Agents System/PS-MAIN/media/03-final/<file>" (same bytes as the originals; sha256 in projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv). Drive 03-final folder ID 1J8XGN1twLZ3rWx2pG9E2rZCfdlZYWxze.
 - PASS records: curation projects/PS-MAIN/outputs/PS-MAIN-A-0014__curation-M-0001__r1.md + audit; file prep A-0015 + audit; metadata A-0016 r2 (+ adobestock r2 CSV) + audit; acceptances DR-0083, DR-0087.
 - Agency facts (VERIFIED): upload method and AI labelling — F-0008/F-0010/F-0011 (Adobe), F-0013/F-0015/F-0016 (Dreamstime), F-0018/F-0019/F-0021 (123RF); read their statements in projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md (and corrections A-0005 r2, A-0006 r2). Decisions DR-0084 (untagged sRGB, C2PA), DR-0085, DR-0086 (Adobe: Operator checks live CSV rules; web-form fallback; no renaming).
 - Operator environment: the Principal's own Chrome with his signed-in agency accounts (Chrome connector on his Mac) — the Operator never handles passwords (L5§6) and stops for any sign-in, 2FA or CAPTCHA.
CONSTRAINTS:
 - RS-PS-08§2.1–2.3, DL-PS-2§3 (three PASSes per file, canary, pacing), RS-CORE-08§4 template (fields: project/target/environment, risk, gate, objective, source artifacts, backup, expected before, actions with reversible flag, canary, expected after/verification, rollback, extra stop conditions, checksum, approvals).
 - Risk R3, gate PRINCIPAL (DC-PS§5.1 submissions; RS-PS-08§2.3). Approvals line left as "DRAFT — awaiting Principal" (format when approved: `approvals: APPROVED Principal <YYYY-MM-DDTHH:MMZ>`).
 - Actions per agency: open the contributor upload page in Chrome; upload the 10 files from the 03-final path; enter or import metadata (Adobe: check the live CSV rules — Filename limit and keyword delimiter — then CSV import or web-form entry; Dreamstime and 123RF: web-form entry from A-0016 r2 table); set the AI disclosure exactly as the facts require (Adobe "Created using generative AI tools" + asset type Photos; Dreamstime AI statement in description + category "Illustrations and Clip Art / AI-generated"; 123RF category "AI Generated Images"); people/property = none; editorial = no; submit for review.
 - Canary inside each manifest: upload and fully label the first 2 files, stop, verify they display correctly with metadata and AI flag, then continue (DL-PS-2§3.2).
 - Stop conditions: any error, warning about AI/IP/quota, sign-in/2FA/CAPTCHA, a form field the facts don't cover, or a mismatch of file count — stop and report.
 - Rollback: delete unsubmitted uploads from the agency's upload area; submitted files can be withdrawn per agency (state "not reversible after review starts" where true).
 - Compute each manifest's checksum with `python3 tools/kit.py checksum <file>` and write it in.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-PS-08): Package complete; manifest within quotas; canary defined; AI-disclosure step present; risk class and gate correct.
 2. Each of the 10 files appears in all three manifests with its PASS references and sha256.
 3. Every form step cites the fact it rests on; anything not covered by a VERIFIED fact is a stop condition, not a guess.
OUTPUT FORMAT: projects/PS-MAIN/outputs/PS-MAIN-A-0017__canary-package__r1.md (package listing + PASS table + OUTPUT) and manifests projects/PS-MAIN/manifests/PS-MAIN-M-0002__canary-upload-adobestock__r1.md, PS-MAIN-M-0003__canary-upload-dreamstime__r1.md, PS-MAIN-M-0004__canary-upload-123rf__r1.md.
OUT OF SCOPE: executing anything; Vecteezy; the 6 deferred FIX files.
RELEVANT DECISIONS / FACTS: DR-0076, DR-0083–DR-0087; F-0008–F-0021, F-0104.
=== END BRIEF ===
