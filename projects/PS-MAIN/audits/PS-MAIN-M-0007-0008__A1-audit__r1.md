=== AUDIT PS-MAIN-M-0007 / PS-MAIN-M-0008 A1 r1 === (filed by ORCH-PS-MAIN from the auditor's report; auditor Claude Opus 5.5, independent)
Checks: (1) consistency with M-0001 and parseability PASS (traced through parse_manifest; approval line outside checksum); (2) payloads, costs, caps PASS (8×0.151=1.208, 1.329 with margin ≤ 3.00; 42×0.151=6.342, 6.976 ≤ 9.00); (3) canary/stop/verify PASS for M-0007; (4) expected-before: M-0007 met, M-0008 defective; (5) rollback covered (inherited defect FND-2).
FND-1 Major (M-0008): expected-before requires only RUNLOG acceptance, not review of the 8 pilot images (RS-PS-03 clause 2.4, DR-0161); no DR ID or reviewer named. Fix: DR (ID cited) recording RUNLOG acceptance + pilot image review by a named reviewer.
FND-2 Minor (both): rollback 'revert the commit' would roll back the asset counter and provenance (number reuse; loss of spend record). Fix: rollback = delete Drive run folder only; keep counter, provenance, RUNLOG.
FND-3 Note: F-0044 expires 2026-12-14 — M-0008 should run by then or after refresh.
FND-4 Note: verification measures estimate, not billing; cite DR-0075 reconciliation or add billing check.
FND-5 Note: no Gemini quota fact; runner stops on 429 (DR-0062).
FND-6 Note: checksums not recomputed by auditor (ORCH recomputed: M-0007 sha256:0bb45854…98ff and M-0008 sha256:47da2710…51a3 match).
Verdict: M-0007 r1 PASS-WITH-MINORS; M-0008 r1 FAIL (FND-1).
=== END AUDIT ===
