=== AUDIT PS-MAIN-T-0020 r8 A2 ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes
scope / sample: Delta audit of 100% of M-0002 r8, M-0003 r8 and M-0004 r8 against the packet’s stated r7 baselines. Reviewed all r7→r8 changes described in A-0017 r12, including the DR-0119 portal-label rule, its application throughout all three manifests, the incorporated A1 r7 Notes, approval/status changes, and regression-sensitive manifest controls. Recomputed all three embedded manifests with `python3 tools/kit.py checksum`: M-0002 = sha256:149d95235e6e404be3f28bf31cbf72d3765d218418bba296e06535a72b356afc; M-0003 = sha256:ad96efe7bbd3adbb740c4bc792f7a9cfb520189e124071b6008d589a2252f236; M-0004 = sha256:305521ce1ee3bdd157155b814e966bfbb96dbcec35975ac3b8894a11b21470cb. All match the packet.

criteria:
 1 MET — Rule-set criteria (RS-PS-08§4.1; RS-CORE-08§5.1).
   - Package: A-0017 r12 §1–§3 lists the 10-file package, three target agencies, PASS evidence, metadata sources, entry routes, AI disclosures, canaries, gates and checksums.
   - M-0002 r8: file list contains 10 files; actions 4–8 define a two-file canary and verification before actions 9–12 process the remaining eight; actions 4–5 and 8–10 require the Adobe generative-AI checkbox, Photos type, non-editorial status and the per-file Category; pacing is 10 files in one session; risk R3 and gate PRINCIPAL are explicit.
   - M-0003 r8: file list contains 10 files; actions 4–8 define and verify the two-file canary before the remaining eight; the description must end with “AI-generated image.” and the first category field must contain one of the two fact-backed AI-category forms; pacing is 2 then 8; risk R3 and gate PRINCIPAL are explicit.
   - M-0004 r8: file list contains 10 files; actions 4–8 define and verify the two-file canary before the remaining eight; category “AI Generated Images,” License Type “Commercial,” no release and non-editorial status are checked; pacing is 2 then 8; risk R3 and gate PRINCIPAL are explicit.
   - All three retain expected-before state, ordered reversible/irreversible actions, verification, rollback, extra stop conditions and DRAFT approval status. The r8 changes correctly lapse prior approvals where applicable under L5§3.4 and do not make any manifest prematurely approvable.

 2 MET — Every one of the 10 files appears in all three manifests with its PASS references and sha256.
   - A-0017 r12 §2 provides all 10 asset IDs, file names, byte counts, sha256 values, curation references, technical references and metadata references, and marks every row present in M-0002 / M-0003 / M-0004.
   - Each manifest repeats the same 10-row file list in the same canary/remainder order, with the C/T/M references and sha256 values.
   - The packet reports a 10/10 r12 comparison for each r8 manifest against the package table and provenance data. The r7→r8 delta description states that file rows were unchanged, and the reviewed label-rule/A1-Note changes do not alter or weaken those rows.

 3 MET — Every form step cites its supporting fact or decision, and uncovered states stop rather than invite Operator judgment.
   - M-0002 r8 ties the Adobe entry route, disclosure, Photos type, non-editorial state, Category names and Category selection to F-0008, F-0011, F-0125, F-0127 and the cited decisions. Missing or nonmatching categories, fields, controls, locale state, counts or selections stop the run.
   - M-0003 r8 ties its entry route, “RF commercial” choice, AI description, accepted AI-category strings, parent/child category handling and editable pending state to F-0013, F-0016, F-0116, F-0118, F-0130 and the cited decisions. E10 now expressly requires the Principal’s own explicit “RF commercial” statement; the AM-0017 request alone does not count, and action 2 plus the RUNLOG requirements enforce it.
   - M-0004 r8 ties its navigation route, description, keywords, optional title behavior, category, License Type, account-approval state and withdrawal limitations to F-0018, F-0019, F-0021, F-0076, F-0123, F-0124, F-0131, F-0132 and the cited decisions. Any required or sensitive uncovered field stops the run.
   - In all three manifests, the DR-0119 label rule is explicit and bounded: comparison ignores letter case and collapses whitespace, while spelling, words, punctuation and singular/plural must remain identical. It applies only to portal labels. File names and entered A-0016 r4 titles, descriptions and keywords remain exact. Nonmatching labels, non-English required labels, missing controls and doubt all lead to STOP.
   - The rule is applied consistently to Adobe Categories and named labels; Dreamstime tabs, category strings and parent/child pairs; and 123RF navigation, category and licence labels. The 123RF dashboard apostrophe alternatives remain the sole expressly allowed punctuation variant.
   - The changes leave no new discretionary translation, synonym, singular/plural, spelling or punctuation judgment to the Operator.

findings:
 none

verdict:
 M-0002 r8: PASS
 M-0003 r8: PASS
 M-0004 r8: PASS
 overall: PASS

rule-set feedback (optional): none
=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b020b974b348191817137d48b2f2a4c)
