=== AUDIT PS-MAIN-T-0020 r3 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: 100% text audit of package PS-MAIN-A-0017 r3 and Adobe Stock manifest PS-MAIN-M-0002 r3; all 10 file rows checked against the named M-0001 provenance CSV; cited Adobe navigation page checked live; no images reviewed; M-0003 and M-0004 excluded as directed.

criteria:
 1 MET (RS-PS-08§4.1; package §2–§3; M-0002 “project / target / environment”, “risk basis”, “actions”, “canary”, and “pacing / quotas”): the package lists 10 files with three PASS references each; M-0002 handles exactly 10 files in one session, defines a 2-file canary followed by 8 files, includes the required generative-AI disclosure and Photos type, and specifies R3 / PRINCIPAL. The absence of a published numeric Adobe quota is handled by stopping on any quota or review-queue message. The manifest checksum is present as sha256:058dc634cfd1387fde14ea45f185248de30477fd8a3f28da0d6feb5f761719c7, and approval remains “DRAFT — awaiting Principal”.

 2 MET (package §2 PASS table; M-0002 “file list”): all 10 required assets appear in the package and M-0002 in the same upload order, with file name, byte count, sha256, curation PASS, technical PASS, and metadata PASS references. Direct comparison with `projects/PS-MAIN/runs/PS-MAIN-M-0001__run-1-20261116T130618Z-provenance__r1.csv` found an exact file-name, byte-count, and sha256 match for all 10 rows.

 3 MET (M-0002 “facts relied on”, “field rules for every file”, actions 1–12, and extra stops (a)–(o)): upload, metadata, AI labelling, asset type, non-editorial treatment, releases, keyword limits, language, submission, and verification steps cite the governing FACT IDs or recorded decisions. Unsupported or derived behavior is not guessed: the manifest stops on an unreachable or changed entry page, any required/pre-filled uncovered field, a missing AI/type control, the absence of an explicit Submit control, file/count/hash discrepancies, warnings, authentication challenges, or doubt. The Operator is not asked to handle credentials or exercise discretionary judgment. Actions 6 and 11 are explicitly IRREVERSIBLE and occur only after the applicable pre-submit checks; the intervening canary submission is logically necessary for verification before the remainder.

findings:
 FND-1 [Minor] PS-MAIN-A-0017 r3 §3, M-0002 “field rules for every file” and actions 4–6 · RS-CORE-08§3.1; RS-PS-08§2.2 · Live verification on 2026-11-21 found that https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html is reachable, links directly to the Adobe Stock Contributor Portal, and now states that Category is required metadata. M-0002 correctly prevents guessing by requiring a STOP when an uncovered field is mandatory, but this makes a successful run predictably stop before submission while the package table describes M-0002 as “Approvable now? yes” · refresh the Adobe metadata FACT with the current category requirement and approved category selection before treating the manifest as operationally ready.

verdict: PASS-WITH-MINORS
rule-set feedback (optional): RS-PS-08 should distinguish a safely stoppable draft from an operationally ready manifest when a known mandatory field lacks a VERIFIED handling rule.
=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b0153ba976881918020f5fdf571a093)
