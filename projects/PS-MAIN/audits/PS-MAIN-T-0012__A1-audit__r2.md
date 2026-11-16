<!-- code-review audit of PS-MAIN-T-0012 r2 · tier A1 · auditor: Claude Opus 5.5 (independent) · verdict: PASS-WITH-MINORS (cycle 2) · filed by ORCH-PS-MAIN 2026-11-16 (condensed) -->
=== AUDIT PS-MAIN-T-0012 r2 A1 ===
tests: 76 passed; dry run exit 0 (strict exit 2 as intended); 13 probes Q1–Q13 passed.
cycle-1: FND-1, FND-2, FND-3 (Major) RESOLVED; FND-5–FND-12, FND-15, FND-16 RESOLVED; FND-14 partly; FND-13, FND-17 carried (Notes).
criteria: AC1–AC6 MET.
findings: FND-N3 [Minor] approvals matched by bare word "APPROVED"; gate takes first token of "ORCH | PRINCIPAL" — require exact DR-0058(c) grammar and single-token gate · FND-N4 [Minor] RUNLOG lacks P-OPS§5 body fields · FND-N5 [Minor] generated vs stored counts disagree on upload failure · FND-N1 [Note] counter scan counts example IDs in documents (gaps) · FND-N2 [Note] no-push cases leave main stale — check before next manifest; step timeout · FND-N6 [Note] resumable PUT retry without status query · FND-N7 [Note] actions pinned by tag; no pip hashes · FND-N8 [Note] drive.file visibility per OAuth client — first run creates 01-generated in My Drive root; move by RUNLOG ID · FND-N9 [Note] r1 on main while secrets set — no manifest until r2 committed.
verdict: PASS-WITH-MINORS (0 Critical, 0 Major, 3 Minor, 6 Note).
canary safety: safe once r2 is on main, the prompt batch is accepted, the manifest uses the exact approvals form, gate ORCH, risk R1, kit.py checksum, cap ≥ USD 3.50, single dispatch, commit checked after the run.
=== END AUDIT ===
