=== AUDIT PS-MAIN-T-0020 r8 A1 ===
auditor: Claude Opus 5.5, independent; delta r7→r8 of M-0002/M-0003/M-0004 + A-0017 r12; checksums per Orchestrator recompute.
Delta verified: DR-0119 label rule (limited to portal labels; titles/keywords/file names exact); "case-sensitive" absent; r7 Notes folded; file rows unchanged; run-3 Title Case labels match F-0125 under the rule; '&' ≠ 'and' handled; executor interpretations 1–2 accepted, 3 accepted in principle.
FND-1 [Major] M-0002: language stop not limited to the 7 used names — 'Landscapes' in the drop-down (≠ 'Landscape') makes action 4 stop predictably. Fix: limit to the 7 names; record unused entries.
FND-2 [Major] M-0002: label rule now covers the Submit control named "Submit", but Adobe shows "Submit N files" → stop or judgment at the irreversible step. Fix: name pattern "Submit N files", N = guard count (2, then 8).
FND-3 [Minor] A-0017 r12 OUTPUT criteria/limitations still name r7.
FND-4 [Note] M-0004 refs wording. FND-5 [Note] M-0003 refs: cite DR-0120. FND-6 [Note] whitespace normalisation limited (fail-safe). FND-7 [Note] descriptive controls: English only. FND-8 [Note] package stamp/row label. FND-9 [Note] '/en/' direct URLs acceptable. FND-10 [Note] checksums not recomputed.
verdict: M-0002 r8 FAIL (cycle 1); M-0003 r8 PASS (Notes); M-0004 r8 PASS (Notes); A-0017 r12 PASS-WITH-MINORS. A2 r8 still required.
=== END AUDIT ===
