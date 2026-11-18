<!-- code-review audit of PS-MAIN-T-0015 r1 · tier A1 · auditor: Claude Opus 5.5 (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-18 (condensed) -->
=== AUDIT PS-MAIN-T-0015 r1 A1 ===
results: pytest 121 passed; sample dry run exit 0; sample --strict exit 2 (4 expected FAILs); M-0001 --strict exit 2 (only "already run", FND-6); probes P1–P6 passed.
constraints: N3 approvals grammar MET · single-token gate MET · N4 P-OPS§5 RUNLOG fields MET · N5 generated vs stored MET · N1 scan scope MET · N2 step timeout MET (RUNLOG-on-timeout unverified) · pinned folder MET · r2 behaviour kept MET.
criteria: AC1, AC2, AC3 MET.
findings: FND-1 [Minor] workflow runs python as a bash child; on step timeout/cancel signals may not reach it → no RUNLOG, and prior_runs (RUNLOG-based) would not block a re-dispatch · fix: forward signals, or make prior_runs also count provenance CSVs, or write a RUNLOG stub at start · FND-2 [Note] regex without re.ASCII (fails closed) · FND-3 [Note] allocation failure after a paid image gets no Failures entry · FND-4 [Note] gate parse case-sensitive/unanchored (fails closed) · FND-5 [Note] 245 images ≈ 110 min vs 150-min step limit — split the full batch.
verdict: PASS-WITH-MINORS (0 Critical, 0 Major, 1 Minor, 4 Note).
=== END AUDIT ===
