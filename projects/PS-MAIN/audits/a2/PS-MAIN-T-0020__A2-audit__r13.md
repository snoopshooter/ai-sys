=== AUDIT PS-MAIN-T-0020 r13 A2 ===
auditor model: OpenAI Codex
independent: A fresh Codex agent reviewed a temporary copy with the A1 reports removed. The binding rulings were retained, including their references to earlier findings.
scope / sample: Issue #41, DR-0024. Adobe M-0002 r12 → r13 and Dreamstime M-0003 r10 → r12 at commit bfd5304387cdc3586763fb9d471da7e8bc996346. Reviewed all ten rows in each manifest. Checked file names, byte counts, recorded asset SHA-256 values and PASS references against the pinned records. Recomputed both manifest checksums. Live JPEG bytes remain subject to each run’s E3 check.

Adobe Stock — PS-MAIN-M-0002 r13
criteria:
 1 MET — Actions 4–5 and 9–10 require AI disclosure and per-file save and persistence checks. Actions 6–8 enforce and verify a two-file canary before the eight-file remainder. U1–U3 are excluded. The R3 / Principal gate and quota-warning stops remain in place. A numeric account quota was not independently established.
 2 MET — All ten manifest rows match r12 and their provenance and PASS references resolve. Recomputed r13 checksum: sha256:b6575dcf31de84fb1b279af2bafdf55bf59c8d2051aabee94a72e47e01e7af04.
 3 MET — Run 6 recorded the portal checking “Include in submission” after keyword entry and changing the counter to “Submit 1 file.” DR-0144 requires two matching reads about two seconds apart and an immediate reread before a click. The singular counter applies at count one. The submission guards still require the exact intended names and counts of two and eight. DR-0144 also directs the Operator to leave stale tabs untouched and work in a new tab. Run 6 stopped before saving, so persistence after auto-include remains unverified in production.
 4 MET — RS-CORE-08 §5.1. The manifest specifies verification, rollback limits, and the irreversible submission step. Adobe’s public help confirms the category metadata step and the required generative-AI disclosure. https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html · https://helpx.adobe.com/stock/contributor/help/generative-ai-content.html
findings:
 FND-1 [Note] Actions 4 and 9, E10 · DR-0144, RS-CORE-08 §3.1 · Include DR-0144 in the operator handoff. It supplies the checkbox timing and clarifies that stale-tab closure is a courtesy.
verdict: PASS

Dreamstime — PS-MAIN-M-0003 r12
criteria:
 1 NOT MET — RS-PS-08 §4.1. The R3 / Principal gate, AI disclosure and quota-warning stops are present. The two-file canary has a conflicting stop condition after the first successful submit. See FND-2.
 2 MET — All ten manifest rows match r10 and their provenance and PASS references resolve. Recomputed r12 checksum: sha256:264afb0611cc5381c24977577abe5845928b9fc484d961b74802575d87a4dc6a.
 3 MET — Run 2 records the Commercial (RF) control, extended-licence presets, AI checkbox, suggested keywords, save and submit controls, and filename tooltips. DR-0136, DR-0140, DR-0143 and DR-0146 define the allowed changes and stops. DR-0146 requires the Operator to reread the AI checkbox before clicking and to verify review state using the intended names or the exact +2 or +10 count increase. Run 2 stopped before editing, and the public Dreamstime pages returned HTTP 403. The category child, save persistence, and submit response remain unverified in production. https://www.dreamstime.com/upload · https://www.dreamstime.com/faq
 4 NOT MET — RS-CORE-08 §5.1. Backup, rollback, checksum, and review checks are present. The stop conditions do not unambiguously permit the expected state following an irreversible submit. See FND-2.
findings:
 FND-2 [Major] Stop (f), actions 7–8 and 12–13 · RS-CORE-08 §§3.1, 3.3, 5.1, L5 §4.2 · Stop (f) applies from action 3 onward to a listed file that is missing or already submitted. Action 7 requires exactly that state change for file #1 before the Operator proceeds to file #2. Define the expected Uploads set after each verified submit and apply the stop to discrepancies against that set. Clarify that E4 and E9 establish the initial state and how stops (h) and (j) apply during the run.
 FND-3 [Note] Package listing, line 46 · DR-0146 RFND-4, DR-0134 · The package text still says “this r11.” DR-0146 supplies the r12 reading. Record the accepted revision and checksum when A-0017 is updated.
verdict: FAIL
=== END AUDIT ===

