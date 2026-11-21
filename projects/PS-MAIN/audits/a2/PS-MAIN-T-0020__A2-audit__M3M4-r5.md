=== AUDIT PS-MAIN-T-0020 M-0003/M-0004 r5 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: 100% delta audit of M-0003 r5 and M-0004 r5 against the supplied r4→r5 change declaration and the previously passed r4 baseline. Reviewed both manifests in full for the Principal-upload route, E9 evidence and portal-state checks, selection guards, pre-submit checks, canary sequencing, rollback, stop conditions, checksums, and consequential cross-reference changes. All 10 file rows were checked across both manifests and the package table. Packet-provided prior audit and decision claims were treated as supplied governance records; no other audit was opened.

criteria:
 1 MET (RS-PS-08§4.1; RS-CORE-08§3–§5). The package remains complete and both manifests specify the target and environment, source artifacts, backup/export, expected-before state, ordered actions, reversibility, canary, expected-after verification, rollback, stop conditions, checksum, and approvals. Each manifest remains a 10-file submission with a 2-file canary followed by 8 files. Dreamstime retains the required AI statement and accepted AI-category rule; 123RF retains category "AI Generated Images" and License Type 'Commercial'. Both are classified R3 with gate PRINCIPAL and remain DRAFT pending approval. The declared checksums are M-0003 r5 `sha256:0e5c4a0bf2414c51b476928ce8a2f38079e5d2fdee64f8bfa454a9cfd49a4e5e` and M-0004 r5 `sha256:1f5f894d81973e82b3f01dde3537e3f30428adeebb5187a2865c98d7adb83167`.

 2 MET (brief acceptance criterion 2; RS-PS-08§2.1; DL-PS-2§3.1). The same 10 assets appear in the package table and in both manifests, in the same canary/remainder order. Every row includes the exact file name, byte count, sha256, and curation/technical/metadata PASS references. No row, hash, byte count, PASS reference, or stage designation differs between M-0003 r5, M-0004 r5, and the package table.

 3 MET (brief acceptance criterion 3; RS-CORE-08§3.1; K§2.1; L5§4.2–§4.3). The changed upload route leaves no upload action to Operator judgment: E9 requires the Principal’s prior upload to be recorded in an E9 record DR and cited by the approval DR; absence of either record or citation is a stop. Action 2 explicitly checks E2–E9 as applicable, including the existence, time window, and 10/10 result of E3. Action 3 read-only verifies exactly the 10 listed names, each once, nothing else, all unsubmitted, and applies the stated size rule while treating dimensions as record-only. Missing, renamed, duplicate, additional, already-submitted, or size-mismatched items stop the run. Portal fields and navigation continue to cite the supplied VERIFIED facts or decisions, while uncovered or changed controls remain stop conditions.

 4 MET (project-specific delta instruction: only the declared r4→r5 changes; nothing regressed). The Operator upload actions are removed consistently from both manifests and replaced by the E9 precondition and read-only action 3. Backup/export scope now includes the complete upload-area state. E4 correctly excludes the E9-governed upload area. Canary verification confirms that files #3–10 remain unsubmitted after files #1–2. Post-verification reconciles submitted count +10 and upload-area count −10. Rollback before submission leaves files unsubmitted in the upload area without inventing an unsupported deletion route. Dreamstime explicitly records that E8 is unused; 123RF retains its E8 account/ID check through action 2b. Action numbering and internal references consistently use actions 4–8 for the first two files and actions 9–12 for the remaining eight, with action 13 as post-verification.

 5 MET (DR-0107 Q-?3 A; L5§4.1; DL-PS-2§3.2). Both manifests add a guard that selects only files #1–2 and confirms their exact names and count immediately before the first submit, then repeats the guard for exactly files #3–10 before the second submit. A portal that can submit only all items, or any wrong selected count or name, triggers stop condition (s). This prevents the pre-uploaded set from collapsing the required 2-then-8 canary sequence.

 6 MET (L5§5; RS-CORE-08§3.2, §3.5). Submission actions 7 and 12 remain explicitly IRREVERSIBLE for these manifests. The rollback text does not rely on unverified timing or deletion behavior: before submission, the Operator leaves the files unsubmitted and reports state; after submission, any withdrawal, disabling, or portfolio removal requires a separate R3 manifest and gate.

findings:
 none.

factual verification:
- The byte-derived decimal-MB and binary-MiB reference values in E9 are arithmetically consistent with the manifest byte counts at the displayed one- and two-decimal precisions.
- Platform-interface state at execution time, the future E3 record, the E9 upload record, the approval DR, and the live availability of selection-based submission are necessarily not yet verifiable. The manifests correctly make each relevant item a precondition, read-only check, or stop condition rather than assuming it.
- The packet does not reproduce the complete r4 manifests. The “only these changes” comparison therefore relies on the supplied r4→r5 delta declaration and the stated previously passed r4 baseline; the r5 texts themselves are internally consistent with that declaration.

questions:
 none.

verdict: PASS

rule-set feedback (optional): none
=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b01fecb2c048191b7f5e66d2bcd33de)
