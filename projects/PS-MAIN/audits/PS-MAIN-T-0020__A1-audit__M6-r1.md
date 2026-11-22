=== AUDIT PS-MAIN-T-0020 / PS-MAIN-M-0006 r1 A1 === (filed by ORCH-PS-MAIN from the auditor's report; auditor Claude Opus 5.5, independent)
Subject: projects/PS-MAIN/manifests/PS-MAIN-M-0006__123rf-recon-readonly__r1.md, claimed sha256:06d32c05e9e5b58857f715ba46bd598674e757c060a7aa729e88ebf4acd83e22 (auditor had no shell; ORCH recomputed: match).
Checks: read-only MET (FND-1); expected/STOP MET with gaps (FND-2, -3, -5); U1–U3 MET (FND-4); RUNLOG sufficiency largely MET (FND-6, -7); credentials MET with gap (FND-8); checksum not run by auditor.
FND-1 Minor: action 2 'select AI Images' conflicts with the dropdown ban → name as sole exception or STOP if not pre-selected.
FND-2 Minor: action 4 first STOP clause lacks end state → prompt: leave tab as is (f); tick/counter change, no prompt: action 6 then 7.
FND-3 Minor: no load/settle baseline; self-filled values on open would stop the record → baseline after load, record pre-fill, stop only on later change or autosave sign (DR-0130(5) precedent).
FND-4 Minor: U1-lookalike motif (round lights on dark background, A-1026) not in 'possibly U1–U3' → add, or exclude every 'could be confused' row in rule c.
FND-5 Minor: expected-after 'no field changed' not verifiable → state limitation or allow read-only reopen to compare.
FND-6 Minor: selection-dependent grid controls (bulk submit/delete) may be hidden → read-only DOM/a11y record of hidden/disabled grid controls; 'not observed' otherwise.
FND-7 Minor: E3 should exclude any other Operator run in the Principal's Chrome.
FND-8 Minor: DOM reads open-ended → limit to grid/panel elements; exclude cookies, storage, hidden inputs, auth/CSRF fields; redact token-like values.
FND-9 Note: K§6.1 citation for before/after state → drop or cite DR-0138.
FND-10 Note: rule c no candidate → STOP (l); action 7 leave prompt on tab close → (f).
FND-11 Note: checksum at approval must be on audited text.
Verdict: PASS-WITH-MINORS (L4§6.1).
Rule-set feedback: RS-CORE-08§4 lacks a credentials field and DOM-read scoping guidance; no recon-manifest variant.
=== END AUDIT ===
