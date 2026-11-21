=== AUDIT PS-MAIN-T-0020 r8/r9 A2 ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes
scope / sample: Delta audit of 100% of M-0002 r9 against the packet’s stated r8 and r7 baselines, plus confirmation of unchanged M-0003 r8 and M-0004 r8 against their stated r7 baselines. Reviewed the complete embedded manifests and all described changes: the DR-0119 portal-label rule across all three manifests; the DR-0121 fixes for M-0002 r9; incorporated A1 Notes; approval/status changes; canary, selection, submission and regression-sensitive controls. Recomputed all three embedded manifests with `python3 tools/kit.py checksum`: M-0002 r9 = sha256:839763eb6a4e7edfe0df4a2e2465d15ba034cba6d848f6f35837f87b29f581cf; M-0003 r8 = sha256:ad96efe7bbd3adbb740c4bc792f7a9cfb520189e124071b6008d589a2252f236; M-0004 r8 = sha256:305521ce1ee3bdd157155b814e966bfbb96dbcec35975ac3b8894a11b21470cb. All match the packet.

criteria:
 1 MET — Rule-set criteria (RS-PS-08§4.1; RS-CORE-08§5.1).
   - Package: A-0017 r13 §1–§3 identifies the 10-file package, all three target agencies, PASS evidence, metadata sources, entry routes, AI disclosures, canaries, gates and manifest checksums.
   - M-0002 r9: the file list contains 10 files; actions 4–8 define, submit and verify a two-file canary before actions 9–12 process the remaining eight; actions 4–5 and 8–10 require the Adobe generative-AI checkbox, Photos type, non-editorial state and the per-file Category; pacing is 10 files in one session; risk R3 and gate PRINCIPAL are explicit.
   - M-0003 r8: the file list contains 10 files; actions 4–8 define and verify the two-file canary before the remaining eight; each description must end with “AI-generated image.” and the first category field must contain one of the two fact-backed AI-category forms; pacing is 2 then 8; risk R3 and gate PRINCIPAL are explicit.
   - M-0004 r8: the file list contains 10 files; actions 4–8 define and verify the two-file canary before the remaining eight; category “AI Generated Images,” License Type “Commercial,” no release and non-editorial status are checked; pacing is 2 then 8; risk R3 and gate PRINCIPAL are explicit.
   - All three retain expected-before state, ordered reversible/irreversible actions, verification, rollback, backup/export records, extra stop conditions and DRAFT approval status. The revision changes correctly lapse prior approvals where applicable under L5§3.4 and do not make any manifest prematurely approvable.

 2 MET — Every one of the 10 files appears in all three manifests with its PASS references and sha256.
   - A-0017 r13 §2 provides all 10 asset IDs, file names, byte counts, sha256 values, curation references, technical references and metadata references, and marks every row present in M-0002 / M-0003 / M-0004.
   - Each embedded manifest repeats the same 10-row file list in the same canary/remainder order, with the C/T/M references and sha256 values.
   - The packet reports a 10/10 comparison for M-0002 r9 against the package table and provenance data. It also reports the prior 10/10 comparison for M-0003 r8 and M-0004 r8 and states those manifests are unchanged in r13.
   - The M-0002 r8→r9 changes concern only Category-label scope, Submit-control matching and consequential header/status references; they do not alter or weaken any file row or PASS reference.

 3 MET — Every form step cites its supporting fact or decision, and uncovered states stop rather than invite Operator judgment.
   - M-0002 r9 ties the Adobe entry route, disclosure, Photos type, non-editorial state, Category names and Category selection to F-0008, F-0011, F-0125, F-0127 and the cited decisions. Missing or nonmatching categories, fields, controls, locale state, counts or selections stop the run.
   - The M-0002 r9 DR-0121 Category fix is bounded and unambiguous: the language/availability stop applies to precisely the seven Category names used by the manifest. Each of those seven must be offered under the label rule. Other drop-down entries are recorded and ignored, never selected. Thus the observed unused “Landscapes” entry cannot stop the run or invite the Operator to equate it with singular “Landscape.”
   - The M-0002 r9 DR-0121 Submit fix is bounded and adds an independent count guard: the control must match “Submit N files,” with the label rule applying to the words and N required to equal the immediately reconfirmed selection count—2 at action 7 and 8 at action 12. A missing control, different wording, or any other N stops the run.
   - M-0003 r8 ties its entry route, “RF commercial” choice, AI description, accepted AI-category strings, parent/child category handling and editable pending state to F-0013, F-0016, F-0116, F-0118, F-0130 and the cited decisions. E10 requires the Principal’s own explicit “RF commercial” statement; the AM-0017 request alone does not count, and action 2 plus the RUNLOG requirements enforce it.
   - M-0004 r8 ties its navigation route, description, keywords, optional-title behavior, category, License Type, account-approval state and withdrawal limitations to F-0018, F-0019, F-0021, F-0076, F-0123, F-0124, F-0131, F-0132 and the cited decisions. Any required or sensitive uncovered field stops the run.
   - In all three manifests, the DR-0119 label rule remains explicit and bounded: comparison ignores letter case and collapses whitespace, while spelling, words, punctuation and singular/plural must remain identical. It applies only to portal labels. File names and entered A-0016 r4 titles, descriptions and keywords remain exact. Leading/trailing or non-breaking-space cases are not normalised and therefore stop rather than invite interpretation.
   - The rule is applied consistently to Adobe Categories and named labels; Dreamstime tabs, category strings and parent/child pairs; and 123RF navigation, category and licence labels. The 123RF dashboard apostrophe alternatives remain the sole expressly permitted punctuation variant.
   - No reviewed change creates discretionary translation, synonym, spelling, punctuation, singular/plural, category-selection or submission-count judgment for the Operator, and no regression was found in the unchanged controls.

findings:
 none

verdict:
 M-0002 r9: PASS
 M-0003 r8: PASS
 M-0004 r8: PASS
 overall: PASS

rule-set feedback (optional): none
=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b020bf657e081918b3b858fe2d48d92)
