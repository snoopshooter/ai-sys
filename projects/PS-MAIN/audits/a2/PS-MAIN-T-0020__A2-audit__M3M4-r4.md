=== AUDIT PS-MAIN-T-0020 M-0003/M-0004 r4 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: 100% review of PS-MAIN-M-0003 r4 and PS-MAIN-M-0004 r4; package A-0017 r6 sections relevant to both manifests; all 10 file rows in each manifest; checksum recomputation; all 10 package rows compared with the named M-0001 provenance CSV; live public-source checks limited to the cited Dreamstime and 123RF pages. No images were reviewed because this is a text-only audit.

criteria:
 1 MET — M-0003 r4 (Dreamstime). The package contains all 10 canary files and records curation, technical and metadata PASS references for each. The manifest specifies the Dreamstime entry route, a two-file canary followed by eight files, exact AI disclosure through the description ending “AI-generated image.” and one accepted AI category, R3 risk, PRINCIPAL gate, preflight checks, verification, rollback handling and stop conditions. Its pacing section accurately distinguishes the VERIFIED hedged first-50/approval-rate statement from the derived inference and does not claim a numeric allowance absent from F-0113/F-0114. The current public page at https://www.dreamstime.com/upload was reachable during this audit and displayed “Upload Section” and “Start uploading”; the authenticated destination and form controls remain run-time checks protected by stops (k), (l)–(p).

 1 MET — M-0004 r4 (123RF). The package contains all 10 canary files and records curation, technical and metadata PASS references for each. The manifest specifies the signed-in navigation sequence from https://www.123rf.com/, two upload rounds of two and eight files, exact category “AI Generated Images,” License Type “Commercial,” a two-file canary followed by eight files, R3 risk, PRINCIPAL gate, preflight checks, verification, rollback handling and stop conditions. The public 123RF homepage was reachable, but the username/account-menu contributor route is available only in a signed-in session and therefore could not be independently exercised. The cited blog route https://blog.123rf.com/how-to-upload-photos-or-illustrations was not retrievable through the audit browser. The navigation labels are consequently marked externally unverifiable in this audit; this does not make the manifest unsafe because action 1 and stop (k) require the exact ruled route and labels and prohibit searching or improvisation.

 2 MET — M-0003 r4 and M-0004 r4 each list the same 10 assets in the required order, with file name, byte count, sha256, C/T/M PASS references and canary/remainder stage. A 10/10 comparison of asset ID, file name, bytes and sha256 against projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv matched every row. The same 10 rows appear in A-0017 r6 §2. The embedded manifests’ checksums were independently recomputed with `python3 tools/kit.py checksum`: M-0003 r4 = sha256:80e358ede1f9cc442cd7406087d65fa82c66ccb2261c86cf894be91266fe1a85; M-0004 r4 = sha256:016e9150408b6ca08c01eac3408850b645e3db72bf336be4f4bc97160f9d05a2. Both match the packet, manifest checksum fields and trigger.

 3 MET — M-0003 r4. Upload navigation, processing location, metadata, AI statement/category, submission tab, technical requirements, quota treatment and withdrawal limitations cite the listed VERIFIED facts or binding decisions. The two permitted category renderings are exact; a parent/child UI is accepted only when joining the values with “/” produces exactly one permitted string. Fields 2–3 follow an unambiguous clear-then-check order. Uncovered required, pre-filled or policy-sensitive fields; category variants; multiple required categories; missing exact tabs; absent explicit submission control; and unexpected navigation or state all cause STOP. Credentials are neither requested nor handled. Submission is the last write in each phase and is marked IRREVERSIBLE for this manifest.

 3 MET — M-0004 r4. The entry route cites F-0021’s source page plus DR-0103(1); metadata requirements cite F-0123/F-0131; License Type cites F-0132; AI categorisation cites F-0018; account/ID preflight cites F-0076; pacing cites F-0120/F-0121; and rollback limitations cite F-0124. A title is entered only if the portal exposes a title field, consistent with the scoped negative fact and DR-0102 Q-?3. Any uncovered AI checkbox, agreement, licence option, required/pre-filled field, missing exact navigation label, missing description, missing “Commercial” option, absent explicit submission control or unexpected account state causes STOP. Credentials and ID documents are not handled. Submission is the last write in each phase and is marked IRREVERSIBLE for this manifest.

findings:
 none

questions:
 none

verdict:
 PS-MAIN-M-0003 r4: PASS
 PS-MAIN-M-0004 r4: PASS
 overall: PASS

rule-set feedback (optional): None. The manifests appropriately resolve browser-UI uncertainty through exact-label checks and mandatory stops rather than Operator judgment.
=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b01c3ec29848191a6fd260de10a41a7)
