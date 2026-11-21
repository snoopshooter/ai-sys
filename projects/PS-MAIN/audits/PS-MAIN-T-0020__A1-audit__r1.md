=== AUDIT PS-MAIN-T-0020 r1 A1 ===
RECEIPT: auditor did not produce, brief or orchestrate T-0020 or its inputs; worked only from the audit packet (brief, A-0017 r1, M-0002/M-0003/M-0004 r1, governance, registers, upstream artifacts); no executor transcript (L4§3.1, §3.3); no files edited.
auditor model: Claude Opus 5.5 (claude-opus-5-5)   independent: yes
  - K§9.1 names Claude Fable as default A1; Fable unavailable (usage credits). L4§3.2 satisfied (same tier as executor). Substitution recorded in DR-0089.
scope / sample: package A-0017 r1 + three manifests, 10 files × 3 agencies; first batch under RS-PS-08@1.0.0 → 100% (L4§4.1). IDs: A-1014, A-1020, A-1011, A-1016, A-1019, A-1009, A-1022, A-1026, A-1008, A-1013. 40 file rows checked against the M-0001 provenance CSV (name, bytes, sha256); curation/tech/metadata rows against A-0014 r1, A-0015 r1, A-0016 r2; every fact citation against FACTS.md and A-0001 r2 / A-0005 r1–r2. Read-only (no script). Checksums not recomputed (QBATCH Q-?1).

## Verified correct (no finding)
- Provenance: all 10 rows match exactly in A-0017 §2 and all three manifests; no duplicates; sha256 = A-0015 r1 §4.
- PASS references: curation rows/ranks match A-0014 r1 (the 10 highest-ranked KEEPs; ranks 5, 7, 8, 9, 12, 15 are deferred FIX); tech rows match A-0015 r1 §3; metadata rows and keyword counts (31, 30, 32, 31, 30, 32, 29, 30, 29, 29) match A-0016 r2 §3; DR-0083, DR-0087 correctly cited.
- Facts: F-0008–F-0011, F-0013–F-0016, F-0018–F-0021, F-0042 VERIFIED and unexpired on 2026-11-21; statement numbers match registered lists; F-0016 T6-21 correctly marked derived; F-0104 not relied on.
- AI disclosure per agency correct (Adobe gen-AI tick, Photos, not editorial, no "AI" in titles; Dreamstime description suffix + AI category; 123RF "AI Generated Images").
- Risk/gate R3 / PRINCIPAL with K§6.2, K§6.1 basis; approval by ID + checksum (L5§3.3); status DRAFT.
- IRREVERSIBLE submit steps labelled and closing each group; all other steps flagged for reversibility.
- M-0003/M-0004 BLOCKING PRECONDITION, E0 and stop conditions present (DR-0088 Q-?1, DC-PS§3.3).
- Stop conditions: sign-in/2FA/CAPTCHA (c); Operator does not sign in (E2); no secrets (L5§6); errors, AI/IP/quota warnings, uncovered fields, count mismatch, missing file, size/hash mismatch, renamed file, file-picker failure.
- Quotas within DL-PS-2§3.2 (2 + 8 ≤ 10); RS-CORE-08§4 template fields present.

## criteria
1. RS-PS-08§4.1: MET on its five items; RS-CORE-03§3.3 procedure check NOT MET — RS-PS-08§2.2 endpoint missing (FND-1).
2. All 10 files in all three manifests with PASS refs and sha256: MET.
3. Form steps cite facts / uncovered items are stops: MET with Minor gaps (FND-4).

## findings
FND-1 [Major] Upload and reference endpoints missing — M-0002 actions 1, 3; M-0003 action 1; M-0004 action 1. RS-PS-08§2.2; RS-CORE-08§3.1, §5.1; L5§2.1; P-OPS§4.1. No action names a URL; the Operator would have to find pages itself. Fix: exact URL per navigation step from FACTS sources; where none VERIFIED, "page not reachable at the named URL" is a stop.
FND-2 [Minor] "DR-0088 agreed handling" not traceable — DR-0088 row covers Q-?1–Q-?3 only. RS-CORE-03§3.5; K§2.5. Fix: file the agreed-handling text or cite L5§4.1/§5.2 directly.
FND-3 [Minor] Size-only fallback when the Operator cannot hash — executor's own decision; weaker than "same bytes" (brief; K§2.1; RS-CORE-08§3.3). Fix: Orchestrator/Principal decision, or require sha256.
FND-4 [Minor] Submit steps cite RS-PS-08§2.2 not a fact. Fix: cite F-0011 T6-07 for Adobe; elsewhere stop if no explicit "submit for review" control.
FND-5 [Minor] Pre-submit check compares only keyword count (+ first keyword). Fix: compare full keyword list and order with A-0016 r2 before each submit.
FND-6 [Minor] Adobe CSV has no local path reachable from the Principal's Chrome file picker (RS-CORE-08§3.1; P-OPS§6.1). Fix: give the path or limit M-0002 to Route W.
FND-7 [Minor] F-0076 omitted (123RF: approved once valid ID uploaded and initial 10 images pass) — canary may be the account-approval test. Fix: cite F-0076, read-only preflight of approval/ID state, state implication in risk basis.
FND-8 [Minor] Stamp omits DL-PS-1@1.1.0 though DL-PS-1§6.3 is applied (K§5.4; DR-0014).
FND-9 [Minor] Portfolio near-duplicate check (DL-PS-1§5.2) for the existing Adobe account not carried; A-0014 r1 §6 says it was not possible. Fix: list limitation; Principal confirms at approval, or read-only visual preflight.
FND-10 [Note] "Photos" type vs DL-PS-2§4.1 — no violation given F-0008 #13 + gen-AI checkbox; Orchestrator may record a reconciliation.
FND-11 [Note] Keyword range "28–32" should be 29–32; Dreamstime category spelled with spaces vs F-0013 #4 "Illustrations and Clip Art/AI-generated".
FND-12 [Note] Add "credentials: none handled; Principal's existing Chrome session" line (P-OPS§2.1; L5§6.2).
FND-13 [Note] Disclosures of F-0054 UNCLEAR and 123RF agreement UNVERIFIED carried correctly. Out of scope: stale bracket on F-0011/F-0016 rows; T-0021 registered under RS-PS-01 rather than P-RES.

## L6 / K§13 check
AI disclosed per agency; no people/IP/brands/dates; metadata unchanged from A-0016 r2; no spam (10 distinct shots; F-0008 #12, F-0018 #5); generator licence via F-0042, DR-0017, DR-0052. No violation.

verdict: FAIL (L4§6.1: one Major FND-1; Minors FND-2–FND-9). r2 needs new checksums (L5§3.4).
rule-set feedback: RS-PS-08§2.2 "endpoint" undefined for browser uploads ("URL the Operator opens; if not in FACTS, unreachable = stop"); RS-CORE-08§4 could add "credentials: reference | none handled".

=== QBATCH PS-MAIN-T-0020 r1 A1 ===
Q-?1 [S] Orchestrator to recompute manifest checksums with kit.py. — ANSWERED (DR-0089): recomputed 2026-11-21, all three match.
Q-?2 [S] Where is the DR-0088 "agreed handling" filed? — ANSWERED (DR-0089): it was in the ANSWERS message only; now filed in DR-0089.
=== END QBATCH ===
=== END AUDIT ===
