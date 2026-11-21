=== AUDIT PS-MAIN-T-0020 r2 A1 ===
auditor: Claude Opus 5.5, independent; Fable unavailable (DR-0089), L4§3.2 met. Cycle 2 of 2; 100% sample (10 IDs, 40 rows vs provenance — all match). Checksums: Orchestrator kit.py recomputation accepted (3/3).
Finding closure (r1 → r2): FND-1 CLOSED for M-0002/M-0003, closed in letter for M-0004 (route defect → new FND-1); FND-2 CLOSED; FND-3 CLOSED (wording → new FND-3); FND-4 CLOSED (scope → new FND-2); FND-5–FND-8 CLOSED; FND-9 CLOSED (verification → new FND-4); FND-10–FND-12 CLOSED.
URL check (live summary reads 2026-11-21, logged out): M-0002 a1 helpx submit-photos.html — in A-0005 r2 (not FACTS source cell); reachable; links to contributor.stock.adobe.com; says "select Submit to send the photo to moderation". M-0003 a1 dreamstime.com/upload — in A-0005 r2 (FACTS has /dk/ variant); reachable; "Start uploading" returned without link target. M-0004 a1 blog.123rf.com/how-to-upload-photos-or-illustrations — in FACTS; reachable; NO link to the web form (login → Contributor's Dashboard → "Upload Content").
criteria: 1 MET; 2 MET; 3 MET (minor citation scope gap).
findings:
FND-1 [Minor] 123RF entry page has no link to the upload form; action 1 always stops at (k). Fix before M-0004 revision: VERIFIED entry route, or Orchestrator ruling that login → dashboard → "Upload Content" is the step.
FND-2 [Minor] Adobe submit step cites T6-07 without its Bridge scope. Fix: quote scope and add "no explicit Submit control → STOP", or register the submit-photos sentence via P-RES.
FND-3 [Minor] A-0017 §1 says sha256 record "before approval"; E3 says "within approval validity". Fix: one window, e.g. "after the last manifest change and ≤72 h before the run".
FND-4 [Minor] No defined way for the Operator to verify E7 (near-duplicate confirmation). Fix: name where it is recorded (DR reference) and how the Operator reads it.
FND-5 [Note] Dreamstime button read conflicts with earlier reads; stop (k) covers.
FND-6 [Note] FACTS F-0011/F-0016 source cells lack the canonical URLs; stale brackets.
could not verify: first/last keywords vs A-0016 r2; signed-in pages; checksums.
L6/K§13: no violation.
verdict: PASS-WITH-MINORS (L4§6.1). R3 → A2 required (L4§2.1). M-0002 approvable only after A2, E3, E7. M-0003/M-0004 blocked (E0); FND-1 to be fixed in the M-0004 revision.
rule-set feedback: define "endpoint" for browser uploads (RS-PS-08§2.2); "credentials:" field (RS-CORE-08§4); where Principal approval-time confirmations are recorded (RS-CORE-08§4 / P-OPS§2.1).
=== END AUDIT ===
