---
id: PS-MAIN-A-0022
title: Canary process review — issues, root causes and ranked optimization plan for the next batch
task: PS-MAIN-T-0026
revision: r3 (re-brief DR-0153 after A1 r2 FAIL; supersedes r2; change note in §7)
rule set: RS-CORE-02@1.0.0 (RS-PS-10@1.0.0 where it fits)
risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-10@1.0.0 + AM-0015, AM-0016, AM-0017 (RATIFIED overlays)
consulted read-only (brief INPUTS): L1@1.0.0 L5@1.0.0 L7@1.1.0 P-OPS@1.0.0 RS-CORE-05@1.0.0 RS-CORE-08@1.0.0 RS-PS-07@1.0.0 RS-PS-08@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0
refs: BRIEF PS-MAIN-T-0026 (re-brief DR-0153); A1 audits audits/PS-MAIN-T-0026__A1-audit__r1.md and __r2.md (both FAIL); DR-0151 (Principal answer to r2 FND-11); DR-0150 (Adobe outcome); DR-0085…DR-0153; runs/*runlog* (M-0002 runs 1–6, M-0003 runs 1–2, M-0004 runs 1–2, M-0006 run 1); runs/PS-MAIN-canary-outcome-review-20261127__r1.md; audits/PS-MAIN-T-0020__A1-audit__*; audits/a2/PS-MAIN-T-0020__*; manifests/PS-MAIN-M-000[2-6]__*; outputs/PS-MAIN-A-0016__metadata-M-0001__r4.md (+ Adobe CSV r4); research/PS-MAIN-A-0001 r2; registers/FACTS.md rows F-0010, F-0015, F-0016, F-0021, F-0107, F-0111, F-0113, F-0116, F-0125–F-0132; .claude/agents/*.md
status: SUBMITTED (not accepted; the executor does not accept its own work, K§2.4)
---

# PS-MAIN-A-0022 r3 — Canary process review

**Evidence markers.** `[file: …]` = read in this task from the named repository file; `[DR-nnnn]` = Decision Record in registers/DECISIONS.md; `[ORCH report]` = the Orchestrator issue log in the brief, not otherwise confirmed; `[derived]` = my reasoning from the cited evidence; `[assumed]` = flagged assumption. Paths are relative to `projects/PS-MAIN/` unless they start with `governance/`, `registers/` or `.claude/`.

## 1 Summary

- **What happened.** Between DR-0088 (2026-11-21) and M-0006 run 1 (2026-11-22T13:44Z), T-0020 produced:
  - **38 manifest revisions** (M-0002 r1–r13, M-0003 r1–r12, M-0004 r1–r10, M-0005 r1, M-0006 r1–r2);
  - **17 package revisions** (A-0017 r1–r17);
  - **20 A1 audit files**, plus **27 T-0020 files in audits/a2/**: 12 audits and 15 packets;
  - **11 Operator runs**.

  No run saved metadata or submitted a file. The Principal then submitted by hand. 123RF approved 10/10, Adobe accepted 9/10 with 1 rejected (file and reason still to be confirmed), and Dreamstime refused 12/12 [file: manifests/, audits/, audits/a2/, outputs/, runs/; DR-0148; DR-0150; canary outcome review].
- **Main root cause.** Manifests were written before anyone had seen the portal forms. Of the 11 runs, 9 stopped on unforeseen portal UI or state and 1 on account setup (§2.2). Each stop meant a ruling, then a new revision, then A1, A2, a new E3 record, an approval DR with notice, and a new run. R3 itself was not the cost driver. What made each loop expensive was that every small fix became a full revision with full re-audit.
- **Second root cause.** The process put a lot of care into how files were submitted and very little into whether agencies would accept the metadata. A-0016 used one metadata set for all agencies and had no per-agency acceptance checklist. Dreamstime refused all 12 files as "info issues" [file: A-0016 r4 §2; canary outcome review].
- **Plan, top five by impact/effort.** All five keep R3 and the Principal's approval for bulk submissions (K§6.1, L5§3.3, K§2.6):
  1. Keep R3 but make it cheap. Under the Principal's own reading of AM-0017 (DR-0151), one solicited 'yes' per batch, given at the metadata review, is his request for every upload manifest of that batch.
  2. Verify per-agency portal playbooks once.
  3. Add per-agency metadata quality gates.
  4. Use delta audits for every risk class, and a ruling lane for R1–R2 manifests only.
  5. Load metadata by CSV, with short file names set at generation.

  The plan includes 6 AM proposals and one open Principal question at level C, which is not drafted (§3.2).
- **Principal load.** The canary has at least 28 recorded Principal actions (§2.1). The next batch is planned at 3 Principal actions plus Orchestrator notices, both with and without the amendments. The amendments mainly reduce the number of revisions, and with them the number of notices (§5).
- **Safety note.** The Dreamstime resubmission limit (A-1009, A-1026) and the DL-PS-2§5.1 pause are now recorded as a HOLD in DR-0149(3).

## 2 Issue list

### 2.1 Volume and timeline (evidence for impact figures)

| Measure | Value | Evidence |
|---|---|---|
| Manifest revisions | M-0002: 13 · M-0003: 12 · M-0004: 10 (r11 never written) · M-0005: 1 (superseded, DR-0112) · M-0006: 2 → **38** | file names in manifests/ |
| Manifest size growth | M-0002 r1 133 lines / 15.2 KB → r13 262 lines / 62.3 KB; M-0003 r12 269 lines / 66.9 KB; M-0004 r10 254 lines / 47.8 KB | `wc` on manifests/ |
| Package revisions | A-0017 r1–r17 (A2 r10 FAILED it only for a stale listing, DR-0134) | outputs/, DR-0134 |
| A1 audits (T-0020) | 20 files; FAIL verdicts at r1, M3M4-r6, r8 (M-0002), r10 (M-0002) | audits/PS-MAIN-T-0020__A1-audit__* |
| A2 audits / packets (T-0020) | 12 audit files, 15 packets; Codex issues #26, #30, #31, #32, #34, #35, #36, #38, #40, #41 (10 round trips) | audits/a2/, DR-0093…DR-0148 |
| A2 packet size | 76.8 KB (r1) up to 295.6 KB (r10-all); 14 of 15 over the 80 KB target (L7§3.1) | `ls -l` audits/a2/PS-MAIN-T-0020__A2-packet__* |
| E3 sha256 records | 6 (M-0002) + 3 (M-0003) + 3 (M-0004) = 12, all for the same 10 unchanged files | runs/*E3-sha256-record* |
| Approvals / notices | DR-0105, DR-0112, DR-0117, DR-0118, DR-0122, DR-0123, DR-0134, DR-0139 (8), plus DR-0145 (ORCH, M-0006) | DECISIONS |
| Operator runs | 11; writes reached: unsaved AI tick (M-0002 run 5), unsaved entries (run 6), client-side selection tick (M-0006); saves 0; submits 0 | runlogs |
| Decision Records | 60 (DR-0088…DR-0147), all dated 2026-11-21 or 2026-11-22 (Operator runs span 2026-11-21T15:48Z → 2026-11-22T13:44Z, about 22 h); 22 involve the Principal | DECISIONS (Decided-by column) |
| Principal manual actions | 3 uploads by drag-and-drop (DR-0108, DR-0114, DR-0128 re-upload to 123RF), payout setup (DR-0132), final manual submissions (DR-0148) | DRs |
| Orchestrator count check | The Orchestrator reports 20 A1 audit files for T-0020 in audits/ and 27 T-0020 files in audits/a2/ (packets plus audits). This matches the listing above (12 + 15 = 27) | ORCH revision instructions (A1 r1 could not verify the counts with read-only tools) |
| Elapsed | "about a week" [ORCH report]. On file, the intense phase covers 2026-11-21 to 2026-11-22. The Dreamstime refusals of the manual submissions are dated 11/23, and DR-0148 is dated 11/27. | DRs, canary outcome review |

**Principal actions in the canary (FND-9; counted from the DR texts, not DR counts).** Orchestrator notices the Principal only received are listed separately, because they asked nothing of him.

| # | Action | DR |
|---|---|---|
| 1 | Review of the Adobe categories (A2 for T-0023) | DR-0098 |
| 2–3 | Quoted the approval of M-0002 r5; near-duplicate confirmation for Adobe (E7) | DR-0105 |
| 4–5 | Checked the portal for an SFTP option; reconnected the Chrome extension | DR-0106 |
| 6 | Dragged 10 files into Adobe Uploaded Files | DR-0107, DR-0108 |
| 7 | Uploaded the files to Dreamstime and 123RF, and asked for metadata entry | DR-0111 |
| 8–9 | Ratified AM-0017; replied 'approved' to the M-0002 r6 request | DR-0112 |
| 10 | Confirmed that all 13 files were uploaded | DR-0114 |
| 11 | Answered on the Adobe account language | DR-0115 |
| 12 | Near-duplicate confirmation for Dreamstime and 123RF; asked about 'RF commercial' | DR-0116 |
| 13 | 'RF commercial OK' | DR-0120 |
| 14 | Reported the 123RF upload went through 'AI Images' | DR-0124 |
| 15 | 'Adobe account is able to submit', with a screenshot | DR-0127 |
| 16 | Re-uploaded the files to 123RF as AI Images | DR-0128 |
| 17 | Confirmed no duplicates in 123RF | DR-0131 |
| 18 | Connected Payoneer as the Adobe payout provider | DR-0132 |
| 19 | Answers on the Dreamstime licence label and extended licences | DR-0136 |
| 20 | Answer on the two Dreamstime boxes | DR-0140 |
| 21 | Approval comment for M-0002 r13 on issue #41 | DR-0149(1) |
| 22–24 | Manual submissions to Adobe, 123RF and Dreamstime | DR-0148 |
| 25–26 | Two Dreamstime resubmits (A-1026 on 11/24, A-1009 on 11/26). Attributing them to the Principal is [derived]: the portal records the resubmits, and he reported submitting by hand (DR-0148), but no DR states that he made these two | canary outcome review; DR-0148 |
| 27 | Reported the outcome | DR-0148 |
| 28 | Reported the Adobe outcome with a portfolio screenshot | DR-0150 |

**Total: at least 28 recorded actions.** Two more were requested, but completion is not recorded: closing stale tabs (DR-0141(3), DR-0147(1)). Separately, **8 manifest approvals in 6 DRs** were given by notice and asked nothing of him: DR-0117 (M-0002 r7), DR-0118 (M-0004 r7), DR-0122 (M-0004 r8), DR-0123 (M-0003 r8, M-0002 r9), DR-0134 (M-0003 r10, M-0004 r10) and DR-0139 (M-0002 r12) [derived from DECISIONS].

### 2.2 Operator stops, classified

| Run | Stop | Class | Evidence |
|---|---|---|---|
| M-0002 run 1 | Chrome extension not connected; file_upload limit 3.8 MB vs 7.9–11.4 MB files | tooling | RUNLOG 20261121T154913Z |
| M-0002 run 2 | 13 files in Uploaded Files instead of 10 (Principal had uploaded 3 more); Ukrainian UI | unforeseen state + UI | RUNLOG 20261121T203133Z; DR-0113 |
| M-0002 run 3 | Category labels in Title Case and "Landscapes" vs F-0125 sentence case under a case-sensitive rule | unforeseen UI (rule too strict) | RUNLOG 20261121T210905Z; DR-0119 |
| M-0002 run 4 | page data `PAYMENT_PROVIDER_NOT_CONFIGURED` | account setup | RUNLOG 20261122T081442Z; DR-0126, DR-0132 |
| M-0002 run 5 | generic AI note shown after ticking the gen-AI box; "any message about AI" stop | unforeseen UI (stop too broad) | RUNLOG 20261122T082131Z; DR-0129 |
| M-0002 run 6 | portal ticked "Include in submission" by itself | unforeseen UI | RUNLOG 20261122T132400Z; DR-0141 |
| M-0003 run 1 | "Start uploading" redirected to the buyer home page | unforeseen UI (route) | RUNLOG 20261121T213010Z; DR-0125 |
| M-0003 run 2 | licence label "Commercial (RF)", pre-ticked extended licences, "AI Generated" box, 19 pre-filled keywords | unforeseen UI (fields) | RUNLOG 20261122T084354Z; DR-0136 |
| M-0004 run 1 | chooser shows "Photos" / "AI Images", no "Photos / Illustrations" | unforeseen UI (route; F-0021 out of date) | RUNLOG 20261121T212715Z; DR-0124 |
| M-0004 run 2 | files in Manage content → AI Images → DRAFT; editing panel unknown | unforeseen UI (route) | RUNLOG 20261122T132024Z; DR-0138 |
| M-0006 run 1 (recon) | opening an item ticks its selection box; Escape/Cancel do not close the panel | unforeseen UI | RUNLOG 20261122T134119Z; DR-0147 |

Result: 1 tooling stop, 1 account-setup stop, and **9 stops on unforeseen portal UI or state** (run 2 combined state and UI). Every stop was fail-safe. No unintended external change happened, and M-0006's selection tick was triaged as no incident (DR-0147(1)) [derived from the table].

### 2.3 Issues

Each issue has evidence, impact and root cause. The Orchestrator's leads a)–g) are answered in §2.4.

**I-1 Manifests written blind; recon came last.** *Evidence:* §2.2. DR-0138 itself says "Writing manifests blind has caused repeated stops"; M-0006 recon was written only after 10 runs. *Impact:* 9 of 11 stops; most of the 38 revisions. Each loop also meant A1 and A2, an E3 record and an approval or notice. *Root cause:* RS-CORE-08§2.1 lists FACTS and "a current-state export where available" as inputs, but nothing requires an observed UI map for browser targets. FACTS described help pages and blog posts, some of them dated (F-0021 route, F-0130 "2020 source, UI may have changed"), not the live forms. Manifests therefore guessed at labels, routes and behaviours, and the Operator correctly stopped on every guess that was wrong (P-OPS§4.1).

**I-2 Every fix was a new revision, and every revision was re-audited in full.** *Evidence:* 38 revisions; manifests grew to 262–269 lines. A-0017 had 17 revisions, one of which was FAILED by A2 for a stale listing only (DR-0134). The "interpretive ruling, no text change" pattern appeared only late (DR-0109, DR-0137, DR-0144, DR-0145, DR-0146). *Impact:* about 10 Codex round trips. A2 packets of 77–296 KB break the 80 KB load-set target (L7§3.1). Each revision cost hours [derived from DR timestamps]. *Root cause:* (a) L5§3.4 expires an approval "on any change to the manifest", and no clause allows a bounded ruling instead. (b) L4§2.1 makes A2 "required" for R3 and is silent on revisions, so A2 was repeated on each delta (DR-0101). (c) Each fix layered new exceptions onto the old text instead of replacing it, so the manifests kept growing.

**I-3 R3 / PRINCIPAL gate for a 10-file canary.** *Evidence:* DR-0088 Q-?2 "R3 / gate PRINCIPAL as a deliberate raise (K§6.2, K§6.1 — first submissions to new accounts)". The M-0002 r13 risk basis says "A 10-file canary would otherwise be R2 (DC-PS§5.1 …)" [file: manifests/PS-MAIN-M-0002__canary-upload-adobestock__r13.md line 10]. DR-0113(4) found the Adobe account already had 22 items, and R3 stayed. *Impact:* 8 approval/notice DRs; checksum quoting before AM-0017 (DR-0105); 72 h windows (L5§3.4) tied to E3 windows (DR-0091); the AM-0017 notice route after 2026-11-21. *Root cause:* the R3 class itself is governed above the project. K§6.1 and L5§3.3 name bulk agency submissions R3, and K§2.6 requires Principal approval for irreversible actions; submissions cannot be withdrawn at Adobe (F-0111). DC-PS§2.1 and §5.1 map canaries to R2, and DR-0088 raised the canary to R3 under K§6.2. The **cost** came from how R3 was run: every revision needed A1 + A2 (L4§2.1 R3 row; AM-0017 condition), its own approval DR and notice, and a fresh E3 record. Before AM-0017 the Principal also had to quote the ID and checksum.

**I-4 Approval and evidence mechanics.** *Evidence:* 12 E3 records for 10 files that never changed (E3 "taken after the last manifest change and no more than 72 h before the run", DR-0091 FND-3). Preconditions E1, E3, E7, E9 and E10 each needed their own DR records (DR-0105, DR-0108, DR-0114, DR-0116, DR-0120, DR-0128, DR-0131). *Impact:* about 12 E3 cycles and repeated approval texts. A run could not start until the Principal had answered (E10 waited on "what is the difference?", DR-0116). *Root cause:* the file-integrity check was tied to manifest revisions instead of the file set. Each precondition was invented per manifest, with no reusable checklist.

**I-5 Tooling gaps.** *Evidence:* Chrome file_upload limit of 3.8 MB, derived by the Operator from the tool's description and not tested [file: M-0002 run 1 RUNLOG]. The Principal therefore uploaded the files (DR-0106, DR-0107). `.claude/agents/operator.md` still lists `tools: Read, Bash`, although DR-0105 asked for the Chrome tools to be added [file: .claude/agents/operator.md]. `.claude/agents/auditor-a1.md` is pinned to `model: fable`, but A1 ran on Opus because "Fable needs credits" (DR-0089) [file: .claude/agents/auditor-a1.md]. The auditor has no shell (`tools: Read, Grep, Glob, WebSearch, WebFetch`), so the Orchestrator recomputed checksums for it (A1 r13 header: "auditor had no shell"; DR-0089 Q-?1). The Adobe session had expired by 2026-11-27 [file: canary outcome review]. M-0004 r11 was never written because "the executor hit the weekly usage limit" [file: canary outcome review]. *Impact:* the Principal does every file upload. Checksum checks pass back through the Orchestrator. An executor died mid-task. A sign-in is needed before any run. *Root cause:* agent configuration has not followed the decisions (DR-0105 follow-up still open). There is no file route other than the browser picker. Oversized packs and repeated revisions drive token use [derived].

**I-6 Metadata not fit for the strictest agency.** *Evidence:* Dreamstime refused 12/12 with a generic "info issues" reason [file: canary outcome review]. A-0016 r4 used **one shared title and keyword set for all agencies** ("shared title (≤ 70) and keyword set (≤ 49) reused; no Dreamstime-specific limit applied") [file: A-0016 r4 §2]. Each description restates the title's core phrase and adds placement or lighting detail. Canary files carry **29–32 keywords** that mix visible terms with generic concept terms (e.g. A-1011: "investment, future, planning, student loan"; A-1009: "gift, celebration, romantic") [file: A-0016 r4 §3, Adobe CSV r4]. The A2 for metadata was the Principal's review of a one-page summary (DR-0086, DR-0087, AM-0016), with no agency acceptance criteria. *Impact:* 0 % approval at Dreamstime. Under F-0113 (hedged "may be") the weekly limit can scale down at 0–10 % approval, although new contributors keep the full tier for their first 50 submissions. Two refused files have already used their one resubmission (DL-PS-2§5.3). *Root cause:* RS-PS-07§4.1 checks limits, trademarks, relevance (spot check) and the AI flag, but it has no per-agency acceptance checklist. Dreamstime publishes no numeric limits (F-0129), so "no limit found" was read as "shared set is fine". The refusal text names title/description similarity, generic keywords and the exact AI category.

**I-7 AI-category string drift (Dreamstime).** *Evidence:* A-0016 r4 and DR-0100 used "Illustrations and Clip Art/AI-generated" (F-0013 #4). DR-0102 Q-?2 also accepted "Illustrations & Clipart/Generative AI" (F-0116/F-0130). DR-0136(e) set field 1 to "parent 'Illustrations & Clipart' + child". The refusal text requires "Illustrations and Clip Art/AI generated" [file: canary outcome review]. *Impact:* not proven. The Principal submitted by hand, and the category he chose is unknown (DR-0148(4)). *Root cause:* two VERIFIED sources disagree on the string (F-0013 vs F-0116/F-0130, the latter a 2020 source flagged "UI may have changed"), and the contradiction was settled by accepting either string. The alternative was to raise it as a question (L2§1.1–§1.2, K§2.1) and refresh the fact by Deep Research (P-RES§3.3 flags contradictions rather than resolving them).

**I-8 Principal's manual actions created states the manifests did not cover.** *Evidence:* 3 extra files uploaded (DR-0113, DR-0114). 123RF was re-uploaded through "AI Images" (DR-0128). Stale tabs held unsaved entries (DR-0141(3), DR-0144(2)). The manual resubmits used auto-suggested keywords [file: canary outcome review]. *Impact:* stop at run 2; extra DRs (DR-0113, DR-0114, DR-0131, DR-0144). *Root cause:* the Principal's part of the workflow (what to upload, where, and what not to touch) was not written down as a short checklist for him before the runs.

### 2.4 Orchestrator leads a)–g): confirmed, corrected or rejected

| Lead | Verdict | Reason / evidence |
|---|---|---|
| a) Manifests blind → repeated STOPs; recon late (DR-0138) | **Confirmed** | 9 of 11 stops were on unforeseen UI or state (§2.2). Recon M-0006 came only after the 10th run (DR-0138, DR-0145, DR-0147). All four listed examples are on file: Adobe auto-include (DR-0141), Dreamstime panel fields (DR-0136), 123RF route (DR-0124, DR-0138), item-selection tick and panel that would not close (DR-0147). |
| b) Every fix = revision → A1 + A2; Codex round trips; manifests > 250 lines; packs > 80 KB | **Confirmed, with detail** | 38 revisions; manifests up to 262–269 lines; 14 of 15 A2 packets over 80 KB (max 295.6 KB). Correction: not *every* fix led to a revision. DR-0109, DR-0137, DR-0144, DR-0145 and DR-0146 settled findings by ruling without a text change, but that pattern came late and has no basis in governance. |
| c) R3 / PRINCIPAL gate for a 10-file canary (DR-0088) plus approval mechanics before AM-0017 | **Confirmed** | DR-0088 Q-?2; manifest risk basis "would otherwise be R2" (DC-PS§5.1); DR-0105 checksum quote; 12 E3 records; 8 approval/notice DRs. AM-0017 (DR-0112) took out the quoting step, but the notices and the A1 + A2 per revision stayed. |
| d) Tooling: 3.8 MB limit; Adobe session expiry; auditor-a1 model without credits; no auditor shell; usage limits | **Confirmed, one qualifier** | All five are on file (I-5). Qualifier: the 3.8 MB limit is the Operator's reading of the tool description, "not a tested result" [M-0002 run 1 RUNLOG]. The Adobe session expiry on file is the 2026-11-27 read-only check. During runs, a transient sign-in redirect cleared by itself (run 3, DR-0130(3)). |
| e) Dreamstime refused all 12 (category drift via DR-0136(e), title≈description, 30–40 generic keywords, auto-suggested keywords kept on manual resubmits) | **Confirmed, with nuance** | 12/12 refused: confirmed. Category drift in the manifests: confirmed (I-7), but its causal role is **unproven** because the manual category choice is unknown (DR-0148(4)). Title≈description: confirmed in substance. Descriptions repeat the title's core phrase and then add detail; they are not word-for-word copies. A similarity refusal is plausible. Keyword count: **29–32** per canary file in A-0016 r4 (not 30–40); what the Principal actually typed is not on file. Auto-suggested keywords on the two resubmits: confirmed [canary outcome review]. The refusal reason is generic, so all causes stay hypotheses H1–H4. |
| f) CSV routes exist (Adobe CSV, 123RF "Upload CSV", Dreamstime CSV) but were not used | **Confirmed, with status per agency** | Adobe CSV format VERIFIED (F-0107: Filename ≤30 required, Title ≤70, Keywords ≤50, Category optional by number, no AI column). It was deferred on purpose: DR-0085 Q-?4, DR-0089 FND-6, DR-0107. Names are 32–34 characters (A-0016 r4), and category codes are UNVERIFIED (F-0126). 123RF "Upload CSV" control: observed in the portal (M-0004 run 2 RUNLOG; M-0006 run 1), format **not** in FACTS. Dreamstime CSV: VERIFIED that it exists and goes **via FTP after the images appear** (A-0001 r2 DT-5; F-0015, F-0016); template layout NOT VERIFIED (F-0129 "Image XLS template UNINSPECTED"). DR-0085 chose web entry for the canary. |
| g) Principal wants automated uploading and no approval prompts for his own tasks | **Confirmed** | DR-0107 ("automated loading via csv need to be set"); DR-0117 ("uploading should be automated"); AM-0017 / DR-0112 ("do not asks approvals if the tasks was from me"). |

## 3 Optimization plan (ranked by impact / effort)

The savings below are **[derived] estimates** from the canary counts in §2.1; none are measured. The "safety trade-off" column names every safeguard an item removes or weakens, and how the risk is contained. Bulk agency submissions stay **R3 with Principal approval** throughout (K§6.1, L5§3.3, K§2.6, DC-PS§2.1).

| Rank | Item | Impact | Effort | Expected saving | Safety trade-off |
|---|---|---|---|---|---|
| 1 | **Keep R3, make it cheap**: one solicited batch 'yes' at the metadata review, which counts as the AM-0017 request for every upload manifest of the batch (**Principal's answer, DR-0151**); one Codex issue per A2 round covering all agencies; delta A2 packets of 80 KB or less; one E3 record per file set, re-hashed within 72 h before each run and on any change in Drive (§3.1) | High | Low (no amendment; DR-0151 settles the reading) | With DR-0151, approval-related Principal actions go from 8 in the canary to **1 per batch** (§3.1(b)). Notices: 1 per run-ready manifest. E3: one record per file set instead of one per manifest revision (12 in the canary); still re-hashed within 72 h of each run | **Removed:** the Principal's per-manifest approval or quoting step. Under DR-0151 he gives one 'yes' for the batch before any manifest exists and then receives notices with ID and checksum. **Kept:** A1 + A2 on every manifest and revision, the approval DR, the pre-run notice, his right to stop any run, the 72 h approval expiry, expiry on change, and E3 freshness within 72 h. Risk: a batch 'yes' worded too broadly. Contained by stating the exact scope (files, agencies, licence choices); any change in scope needs a new 'yes'. |
| 2 | **Portal playbooks** per agency, built from the 11 RUNLOGs, completed by one read-only recon run per agency (R1, gate ORCH) and cited by manifests (AM-P1, AM-P1b) | High | Medium | 9 of 11 stops were UI unknowns. Expect at most 1 revision per agency manifest after recon | Removed: nothing. Added risk: playbook entries are derived observations, not VERIFIED facts, and they go stale. Contained by: agency rules still come only from VERIFIED FACTS (DC-PS§3.3, L6§5.3); preflight re-observes every relied-on entry and stops on any difference; entries expire after 30 days; recon side effects are listed and any other state change stops the run. |
| 3 | **Metadata quality gate per agency** (AM-P5); per-agency description and keyword sets where needed | High (acceptance, account standing) | Low | Aims to avoid repeats of 0/12. Protects the F-0113 tier and the DL-PS-2§5.3 resubmission budget | Removed: nothing. Costs more authoring time per batch. |
| 4 | **Delta audits** for all risk classes (AM-P4) + **ruling lane for R1–R2 manifests only** (AM-P2) | Medium–High | Low | Smaller audit packets at every class. For R1–R2 (recon, canaries mapped R2 by DC-PS§5.1, drafts), no-write deltas skip a new A2, and narrow label/stop fixes become a ruling plus an A1 check instead of a rewritten revision | **Removed for R1–R2 only:** (i) the A2 cross-provider review of no-write deltas (A1 still audits them); (ii) for rulings, the executor's full rewrite and full re-read of the manifest, replaced by A1 on the ruling text plus a hash line in the checksummed body. A delta audit sees the full artifact and the diff, but can miss interactions outside the diff. **R3 is unchanged:** A1 and A2 on every revision delta, no rulings. |
| 5 | **CSV-first metadata loading** (Adobe now; 123RF and Dreamstime after research) with **short names set at generation** (AM-P6) | High | Medium–High | Removes per-file web-form entry, the largest stop area. Operator steps shrink to: import → verify read-only → AI flag → submit | Removed: per-field checks before saving each file. A bulk import error hits many files at once. Contained by: script validation against the VERIFIED format before upload; 2-file canary; read-only verify after import, before any submit; submit stays R3. |
| 6 | **Agent and tool settings**: A1 = Opus by profile override (L7§1.2); checksum written into audit packets by `kit.py pack`; Chrome tools in operator.md; session check at notice time | Medium | Low | No credit failures; no checksum relays; no special Operator-instance arrangement | Opus auditing Opus still meets L4§3.2. The checksum is only as trustworthy as kit.py. Auditors get no write-capable tool. |
| 7 | **File-size route**: Principal drag-and-drop for now; research FTP for Dreamstime/123RF from the GitHub Actions runner (DR-0021 precedent) | Medium | Medium–High | Could remove the manual upload for 2 of 3 agencies | New secrets (L5§6): minimum scope, Operator manifest, runner review. Recompressing files to under 3.8 MB is **rejected**: it changes the bytes (E3, DR-0087) and risks quality and specs. |
| 8 | **Package hygiene**: stop revising A-0017 for listing-only changes, since manifests are authoritative (DR-0134) | Low–Medium | Low | Avoids package revisions like A-0017 r16/r17 | None: the manifests carry the binding list. |
| 9 | **Principal workflow card** per batch: what to upload and where, what not to touch, close stale tabs, stay signed in | Medium | Low | Avoids I-8 type stops | None. |

### 3.1 Rank 1 in detail: keep R3 and make it cheap

**(a) The AM-0017 own-request route, one approval per batch. What the current text allows.** AM-0017 (overlay on L5§3.3) says the Principal's own request "counts as approval of the R3 manifests produced for it once the required audits (A1, A2) have passed". The Orchestrator then records the request, ID and checksum in an approval DR and posts a notice before execution. **One request can therefore already cover every agency manifest and every revision produced for the batch, with no further Principal action.** The canary shows this: DR-0117, DR-0118, DR-0122, DR-0123, DR-0134 and DR-0139 recorded eight manifest approvals without asking him anything.

The current text does **not** allow the following, and I propose no change to it:
- skipping A1 + A2 on a revision (AM-0017 condition; L4§2.1 R3 row);
- skipping the record of each manifest's ID and checksum and the notice before each run (AM-0017). Under DR-0151 the approval itself sits in the batch approval DR, and each manifest's ID + checksum notice is still sent before its run;
- keeping an approval across a manifest change or beyond 72 h (L5§3.4).

One approval DR covering several revisions would contradict L5§3.4 "on any change". It would need an Lw amendment that loosens R3, so it is not proposed. The saving comes from having fewer revisions (ranks 2–5) and cheaper rounds (one A2 issue for all agencies, delta packets, one E3 record per file set kept fresh within 72 h), not from relaxing the R3 controls.

**(b) The Principal approves the batch once, at the review he already does. Settled by the Principal in DR-0151.** r2 put forward a reading of AM-0017 that A1 r2 FND-11 found open: two readings were plausible (L2§1.2). The Principal has since answered (DR-0151, 2026-11-27, his interpretation of his own ratified overlay under L2§3.3, not an amendment). When the Orchestrator asks at the metadata or summary review "Upload batch <id> to <agencies>?" and he answers yes:
- that answer counts as his own request under AM-0017 for every upload manifest of that batch;
- it takes effect for a given manifest only after that manifest passes its required audits (A1 + A2);
- the Orchestrator sends the ID + checksum notice before each run, and he may stop any run;
- there is no per-manifest quoting;
- the answer is recorded in the batch approval DR.

This review does not decide the reading; it applies DR-0151. Practical points for the Orchestrator's question [derived]:
- name the files (artifact and revision), the agencies and the licence choices;
- record the per-agency near-duplicate confirmations (DL-PS-1§5.2) in the same DR;
- a change of files, agency or licence is outside the scope and needs a new 'yes'.

**Rank 1 saving with this answer [derived from §2.1].**

| Approval-related Principal action | Canary | Next batch under DR-0151 |
|---|---|---|
| Approval quotes or replies per manifest | 3 (DR-0105 quote, DR-0112 'approved', DR-0149(1) r13 comment) | 0 |
| Separate confirmations needed before runs (near-duplicates, licence choices) | 5 (DR-0105 E7, DR-0116, DR-0120, DR-0136, DR-0140) | folded into the batch DR |
| Batch 'yes' at the metadata review | 0 | 1 |
| **Total** | **8** | **1** |
| Notices he only receives | 8 approvals in 6 DRs | 1 per run-ready manifest: at least 3, one per agency |

The A1 + A2 audit load per manifest revision is the same either way. DR-0151 does not change it (§3.1(c)).

**(c) A2 only on the first manifest per agency, with deltas by A1 only. Not compatible.** The L4§2.1 R3 row makes A2 "required" with no exception for revisions. AM-0017 makes approval conditional on "A1, A2 have passed" for the manifest being run. L4§8.1 accepts only when the required audits have passed for the submitted revision, and a revision is a new submission (L4§7.1, P-EXEC§5.1). An A1-only delta at R3 would need an Lw amendment to L4§2.1 and a change to the AM-0017 condition. That loosens the R3 audit, so it is **not drafted**. AM-P4 keeps A2 on every R3 delta and only shrinks what the A2 must read.

### 3.2 Open Principal question at level C (not drafted as an AM)

**Q-C1.** Should routine bulk submissions be R2 instead of R3? The proposal would cover submissions at or below the profile threshold (50 files per agency per day) to an agency where a canary of the same batch type has already been accepted. Under R2 the Project Orchestrator approves after the required audits and the Principal sees it in the digest.
- **Texts that would change:** K§6.1 (lists "bulk agency submissions" as R3), K§2.6 (irreversible actions need Principal approval), DC-PS§2.1 and §5.1, L5§3.3. Only the Principal ratifies these (K§3.1, K§3.4). A DC change alone cannot do it: K§4.4 lets a Domain Constitution add to and tighten the Kernel, never loosen it, so K itself would have to change.
- **Priority order:** K§1.3 ranks account standing first and speed and cost last (4 and 5). A lower priority never justifies breaching a higher one. The question is whether R2 for routine batches keeps account standing protected, not whether it is faster.
- **Irreversible-submit trade-off, plainly:** a submission cannot be pulled back. At Adobe there is no delete after submission and no withdraw-from-review path (F-0111); Dreamstime and 123RF have their own withdrawal rules (F-0118, F-0119, F-0124; not re-read in this task). A wrong or weak batch counts against the acceptance rate (DL-PS-2§5.1). It may cut the Dreamstime weekly limit (F-0113, hedged), and repeated problems endanger the account, which DC-PS§1.2 calls the domain's most valuable asset.
- **What it would save:** the approval DR and notice per manifest, and, after the first 3 RS-PS-08 tasks, A2 on 4 of 5 tasks (L4§2.1 R2 row).
- **Related point for the same decision:** DC-PS§2.1 and §5.1 already map canary submissions to R2, although they are equally irreversible (K§2.6). The Principal may want this settled at the same time.
- **My recommendation:** do not change it now. Run the rank 1 cheap-R3 path for 3 clean batches (the profile's canary-exit rule), then decide with the data.

### 3.3 Other required topics

**Recon-first and portal playbooks (rank 2).** Most of the UI is already on record:
- **Adobe** (runs 2–6): route, Uploaded Files, panel fields, Title Case categories, AI note, people/property question, auto-include, "Submit N files", payout flag.
- **Dreamstime** (runs 1–2, DR-0136): `/upload` and reload, tabs, tooltip names, licence tabs, extended-licence boxes, "AI Generated" box, suggested keywords, "Save edits", "Submit commercial".
- **123RF** (runs 1–2, M-0006): AI Images route, Manage content → DRAFT, panel fields, selection tick on opening, panel that does not close, "Save draft", "Submit for review", "Upload CSV".

Still unseen on all three portals: what happens after save and after submit. Two ways to fill the gap:
- The Principal describes or screenshots his manual Adobe and 123RF submissions. Entries made from this are marked `[observed by Principal]` and stay derived.
- The first canary file serves as the observation, with fail-safe stops kept.

Recon runs are R1 (DR-0142), and they have side effects. Opening a 123RF item ticked its selection box, and the panel could not be closed (DR-0147). Recon manifests must list known side effects, and the next run must check the start state (counter 0).

**CSV-based metadata loading (rank 5).**

| Agency | VERIFIED | To research (P-RES, cross-provider for R2/R3 use) | Blockers |
|---|---|---|---|
| Adobe Stock | F-0107: UTF-8, ≤5,000 rows, ≤1 MB, Filename ≤30 required, Title ≤70, Keywords ≤50, Category optional (number), Releases optional, no AI column. F-0127(b): Category optional in CSV | Whether the 30 characters include the extension; how CSV rows match uploaded files; bulk setting of the gen-AI tick and the people/property answer in the portal; category codes (F-0126 UNVERIFIED) or setting Category in the portal | Current names are 32–34 characters and cannot be renamed (DL-PS-1§6.3), so the current 13 files cannot use the Adobe CSV. New files get short slugs at generation (AM-P6). Example: `PS-MAIN-A-1234_mom08v1i1.jpg` is 28 characters [derived]. |
| 123RF | No CSV fact. F-0131 (≥7 keywords, description required, no title field); F-0132 (Commercial) | "Upload CSV" format and whether the AI Images flow accepts it (control seen: M-0004 run 2, M-0006) | Format unknown |
| Dreamstime | DT-5 / F-0015, F-0016: "Image data" + "MR data" templates, no AI field, CSV by FTP after the images appear | Template layout (F-0129 "UNINSPECTED"); whether a web CSV upload exists; how the AI category and AI statement are carried | FTP tool and credentials (rank 7); layout unverified; Dreamstime HOLD (DR-0149(3)) |

**Audit cost (ranks 1, 4).** A2 is needed:
- for R3 on every revision (delta under AM-P4);
- for R2 on the first 3 tasks per rule-set version and per new project, then 1 in 5;
- for image-bound work, where the Principal's review counts as A2 (AM-0016).

Interpretive rulings are available only for R1–R2 manifests (AM-P2).

**Operator tooling (ranks 6, 7).**
- Add the Chrome tools to operator.md (DR-0105 follow-up, queued by DR-0149(4)).
- The pre-run notice asks the Principal to be signed in, and the Operator stops on any sign-in form (DR-0130(3)).
- File size: as in rank 7.

**Agent model settings and auditor shell (rank 6).**
- Add a profile "Model overrides" line: A1 = Claude Opus while Fable has no credits (L7§1.2). Align auditor-a1.md with it. This is configuration only.
- For the shell, have `kit.py pack` write the computed checksum into audit packets, rather than giving auditors Bash.
- Usage limits: smaller delta packs, and executors write their artifact file early.

**Metadata quality gates (rank 3).** Checklist (canary outcome review; F-0013, F-0116, F-0131; DL-PS-2§2):
1. The description adds visible detail and does not restate the title.
2. No all-caps words; English; spell-checked.
3. Keywords: specific visible content first; concept terms only when clearly shown. Dreamstime target 15–25 (DR-0148(3)); 123RF at least 7 (F-0131).
4. The AI category string is exactly as the current VERIFIED fact gives it. If two facts conflict, raise a question (L2§1.2) and refresh the fact. Do not pick one.
5. The AI statement is in the description where required (F-0116).
6. No release flag when no person or property is shown.
7. Portal-suggested keywords and categories are removed.
8. A file already resubmitted once is never resubmitted again (DL-PS-2§5.3).

## 4 Amendment proposals (RS-CORE-05§4 format; proposals only, not filed; governance not edited, L1§2.4)

Each proposal includes a line justifying its level against K§4.5, following the A1 rule-set feedback. r1's AM-P2b (L5§3.4) and AM-P3 (RS-PS-08§2.3) are **withdrawn** (see §7).

=== AMENDMENT AM-? (AM-P1: portal playbooks) ===
target: RS-CORE-08§2.1 and new RS-CORE-08 clause 3.7 (1.0.0)   level: I   bump: MINOR
level basis (K§4.5): changes a rule set only; adds a required input and a procedure step; does not touch K, DC or laws.
origin: task PS-MAIN-T-0026 (I-1; DR-0138, DR-0142, DR-0147)
current text (§2.1): "Accepted artifacts to apply; target-system FACTS (API, limits, quotas); profile thresholds; a current-state export where available."
new text (§2.1): "Accepted artifacts to apply; target-system FACTS (API, limits, quotas); profile thresholds; a current-state export where available; for targets operated through a web interface, the portal playbook (clause 3.7)."
new text (clause 3.7, added; the clause number appears as the anchor once ratified): "For a target operated through a web interface, the pages, labels, controls, pre-filled values and behaviours an action relies on are taken from a portal playbook: an accepted artifact filed under /projects/<PRJ>/playbooks/, built from Operator RUNLOGs, including read-only reconnaissance runs (R1, gate ORCH). Each entry cites the RUNLOG and date of its observation and is a derived observation, not a FACT: agency rules (AI labelling, categories, licences, limits, quotas) still come only from VERIFIED FACTS. A write action may rely only on behaviour observed in a cited RUNLOG; for behaviour never observed the manifest states a stop. The Operator's preflight re-observes every entry the run relies on; any difference is a stop. An entry is valid for 30 days from its last observation. A reconnaissance manifest lists the side effects already observed for its actions; any other state change is a stop."
reason: 9 of 11 canary runs stopped on unforeseen UI (A-0022 §2.2).
collateral: RS-PS-08§2.2 (manifest under RS-CORE-08: consistent); L5§2.1 (manifest contents: consistent); L5§4.1 preflight (consistent: re-observation is part of preflight); L6§5.1 and §5.3 and DC-PS§3.3 (FACTS: consistent because entries never supply agency rules. **Question for Root before ratification:** if UI behaviour counts as a "technical spec" under L6§5.1, playbook entries would need VERIFIED status to support R2–R3 work); L3§7.1 (layout: AM-P1b); L3§8.2 (Orchestrator files accepted playbooks; executors draft them under outputs/: consistent); K§5.2 (playbooks take artifact IDs <PRJ>-A-nnnn: consistent).
affected past work: none (forward-only)
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P1b: KB layout for playbooks) ===
target: L3§7.1 (1.0.0)   level: Lw   bump: MINOR
level basis (K§4.5): L3 is a core law; adding a folder to the canonical layout is a new rule element (not wording only, so not PATCH).
origin: task PS-MAIN-T-0026 (AM-P1; A1 r1 FND-7)
current text (third layout line): "/projects/<PRJ>/  profile.md briefs/ outputs/ audits/ research/ manifests/ runs/ snapshots/"
new text (third layout line): "/projects/<PRJ>/  profile.md briefs/ outputs/ audits/ research/ manifests/ playbooks/ runs/ snapshots/"
reason: AM-P1 files accepted playbooks in their own folder.
collateral: K§11.2 (top-level structure unchanged: consistent); L3§7.2 (names `<ID>__<slug>__r<n>.md` apply: consistent); L3§8.1–8.2 (who files: consistent); tools/kit.py lint (may check the layout; not checked in this task, so verify at recompilation); RS-CORE-08 clause 3.7 (AM-P1) depends on this line.
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P2: bounded rulings, R1–R2 only) ===
target: RS-CORE-08, new RS-CORE-08 clause 3.8 (1.0.0)   level: I   bump: MINOR
ratification order: together with AM-P4 or after it. AM-P2 relies on AM-P4's delta rule: without it, re-approving an R2 manifest after a ruling line could need a new A2 while RS-PS-08 is within its first 3 tasks (L4§2.1 R2 row).
level basis (K§4.5): rule-set procedure only. It uses the existing L5§3.4 mechanics (a ruling line is a manifest change approved again at the gate) and needs no law change.
origin: task PS-MAIN-T-0026 (I-2; precedent DR-0109, DR-0137, DR-0144, DR-0145, DR-0146; A1 r1 FND-2)
current text: none (new clause)
new text (clause 3.8, added): "In an R1 or R2 manifest, after audit, the Orchestrator may settle an auditor Minor or Note, or an Operator finding, by a Decision Record (a ruling) instead of a rewritten revision, if the ruling adds no write action, field value, control or target. A ruling that only adds a stop needs no audit. Every other ruling, including one that makes an observed label, message or page state acceptable or record-only, quotes that state verbatim from a cited RUNLOG and needs an A1 PASS on the ruling text before use. Each binding ruling is listed in the checksummed manifest body as 'ruling: DR-nnnn sha256:<hash>', where the hash is the SHA-256 of the canonical ruling text: the DR's Answer cell in registers/DECISIONS.md, normalised to Unicode NFC, with every run of whitespace collapsed to one space and leading and trailing spaces removed, computed by the kit.py helper provided for this; adding the line is a change to the manifest (L5§3.4) and is approved again at the manifest's gate after the A1 PASS. The Operator loads every listed ruling at check-in and stops if a hash does not match. Rulings are not used in R3 manifests."
choice and justification (FND-2): **limited to R1–R2**, not extended to R3 with A2 + notice. In R3 the Principal's approval binds a specific audited text (L5§3.3, K§3.4, AM-0017 'A1, A2 have passed'). An R3 ruling with A2 and a notice would cost about as much as a delta revision under AM-P4, so it saves little. Allowing it without those would loosen the R3 link. R3 fixes therefore go through a revision with a delta A1 + A2 (AM-P4).
reason: most canary revisions fixed one label or one stop (DR-0119, DR-0129, DR-0141). The late ruling pattern had no basis and its rulings sat outside the checksum.
collateral: K§3.4 and K§2.6 (R3 approval: unaffected, lane excluded); AM-0017 / L5§3.3 (R3 only: unaffected); L4§2.1 R1/R2 rows (the manifest's own audit plan unchanged; the ruling adds an A1 check; AM-P4 governs deltas) and R3 row (unaffected); L5§3.1–3.2 (re-approval at the ORCH gate after required audits: consistent); L5§3.4 (each ruling line is a manifest change, so the approval is re-issued: consistent, no L5 change); L5§4.2 and P-OPS§4.1 (a ruled state is named, through the hashed ruling, in the approved manifest, so it is an expected state; any other unexpected state still stops: consistent); P-OPS§2.1 (the checksum now covers the ruling list; kit.py ignores only checksum:/approvals: lines: consistent); P-OPS§6.1 (the re-approved manifest is not "modified" after approval: consistent); L2§5 (rulings are S-level DRs: consistent); RS-CORE-08§5.1 (unchanged). Tooling dependency (proposed, not yet built): a kit.py helper, e.g. `kit.py dr-hash DR-nnnn`, that extracts the Answer cell, applies the normalisation above and prints the SHA-256. The Operator uses the same helper at check-in.
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P4: audits of revisions) ===
target: L4§2.1 (1.1.0, with the AM-0015/AM-0016 overlay)   level: Lw   bump: MINOR
level basis (K§4.5): L4 is a core law. The change clarifies how revisions are audited; it does not invalidate past audits, so MINOR.
origin: task PS-MAIN-T-0026 (I-2)
current text: the table and notes of L4§2.1, which say nothing about revisions (relevant row: "R3 | required | required | required | approves").
new text (added after the AM-0016 sentence): "A revision of an artifact that has passed an audit tier is re-audited at that tier on the delta: the auditor receives the full artifact and the diff, and judges the changed text and every clause it touches. For R1–R2 work, a revision whose delta adds no write action, field value, control or target and passes A1 needs no new A2. For R3 work, A1 and A2 both audit every revision."
reason: about 10 Codex A2 round trips on deltas; A2 packets of 77–296 KB.
collateral: L4§2.1 R3 row (consistent: A2 kept on every R3 revision); AM-0017 (A1 + A2 condition unchanged); L4§3.3 (auditor gets brief, output and rules; the diff is added: consistent); L4§3.4 (unchanged); L4§7 and L4§8.1 (consistent); L4§9.1 audit misses (unchanged); L7§3.1 (smaller packets: consistent).
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P5: per-agency metadata quality gate) ===
target: RS-PS-07§4.1 (1.0.0)   level: I   bump: MINOR
level basis (K§4.5): rule-set acceptance criteria only. It operationalises DL-PS-2§2 and applies forward only, so MINOR.
origin: task PS-MAIN-T-0026 (I-6, I-7; DR-0148)
current text: "**§4.1** Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format."
new text: "**§4.1** Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format. For metadata authored after this criterion takes effect, a recorded pre-submission check passes for each target agency: the description adds visible detail and does not restate the title; no all-caps words or misspellings; keywords lead with specific visible content and include concept terms only when the image clearly conveys them, within the agency's FACTS count and guidance; the AI category and AI statement are exactly as the agency's current VERIFIED facts state, and contradicting facts are raised as a question (L2§1.2), not chosen between; no release flag without a person or property shown; portal-suggested keywords or categories are never kept unless they are in the audited metadata. Shared metadata across agencies is allowed only where every agency's check passes."
reason: Dreamstime 0/12 "info issues"; the refusal text lists exactly these causes.
collateral: DL-PS-2§2.1–2.3 (operationalised: consistent); DL-PS-2§5.3 (unchanged); RS-PS-07§2.3 (CSV per agency: consistent); L2§1.2 (cited for fact contradictions instead of L6§5.4, which covers fact-vs-rule only).
affected past work: none (forward-only). Any new Dreamstime metadata after DR-0149's HOLD is new authoring and falls under the new text.
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P6: file names fit agency CSV limits, forward-only) ===
target: DL-PS-1§6.3 (1.1.0)   level: Lw   bump: MINOR
level basis (K§4.5): domain law. The forward-only wording keeps all existing files compliant, so it is not MAJOR (K§5.3).
origin: task PS-MAIN-T-0026 (lead f; DR-0085 Q-?4, DR-0107; F-0107)
current text: "**§6.3** File name `<PRJ>-A-<nnnn>_<slug>.<ext>`, unchanged through the pipeline."
new text: "**§6.3** File name `<PRJ>-A-<nnnn>_<slug>.<ext>`, unchanged through the pipeline. For files generated after this sentence takes effect, the slug is set at generation so that the full name, extension included, is no longer than the shortest file-name limit in the VERIFIED CSV specifications of the project's target agencies; files generated earlier keep their names."
reason: Adobe CSV requires Filename ≤30 (F-0107); current names are 32–34 characters and must not be renamed.
collateral: RS-PS-04§2.1 "name files per DL-PS-1§6.3" (consistent); RS-PS-06§2.4 (consistent); RS-PS-03 prompt IDs feeding the slug (check at recompilation); L6§3.2 provenance (unchanged). Open fact: whether Adobe's 30 includes the extension; the text takes the conservative reading.
affected past work: none (existing files exempt by the text)
=== END AMENDMENT ===

Not amendments (configuration or S-level): A1 model override in the profile (L7§1.2); Chrome tools in operator.md; checksum in `kit.py pack`; the proposed `kit.py dr-hash` helper (AM-P2); E3 per file set, re-hashed within 72 h before each run and on any change in Drive 03-final (a new S-level DR replacing DR-0091 FND-3; the 72 h freshness bound is kept); the batch-request wording (§3.1(b)); the Principal workflow card.

## 5 Proposed end-to-end flow for the next batch (R3 kept)

| # | Step | Who | Gate / audit | Principal action |
|---|---|---|---|---|
| 0 | One-time: playbooks drafted from the RUNLOGs; one read-only recon run per agency (R1); research on the CSV formats, the Adobe Filename question and FTP | Executor, Operator, Researcher | ORCH; A1; P-RES§5 cross-check | 0 (optional 1: describe post-submit screens) |
| 1 | Prompts (short slugs if AM-P6 ratified) → generation (DR-0008, DR-0021) | Executor, Operator | R1, ORCH | 0 |
| 2 | Curation + file prep | Executor | A1 + Principal review as A2 (AM-0016) | **1** |
| 3 | Metadata per agency + quality check + CSVs; **the batch 'yes' (AM-0017 request per DR-0151) and near-duplicate confirmations are recorded in the same sitting** | Executor, ORCH | A1 + Principal review as A2 (AM-0016) | **1** |
| 4 | Files into the portals: Principal drag-and-drop with the workflow card | Principal | none | **1** |
| 5 | Per-agency manifests citing playbook and CSV: import → verify → AI flag → canary 2 → verify → rest | Executor | **R3**; A1 + A2 on each revision (delta, AM-P4); approval DR + notice per manifest (AM-0017) | 0 actions; 1 notice per run-ready manifest |
| 6 | Operator runs, one Chrome session at a time | Operator | P-OPS stops unchanged | 0 (can stop any run) |
| 7 | Review results (RS-PS-09), portfolio register; Dreamstime only after the DR-0149(3) HOLD is lifted | Executor, ORCH | A1 | 0 (digest) |

**Principal touchpoints per batch.** Canary baseline: at least 28 actions, plus 8 approvals given by notice in 6 DRs (§2.1).

| Scenario | Planned actions | Notices | Stop-related answers |
|---|---|---|---|
| **Without amendments** (process changes only: DR-0151 batch 'yes', workflow card, playbooks kept as practice, E3 per file set with 72 h freshness) | 3 (steps 2, 3, 4) | 1 per run-ready manifest revision: at least 3 (one per agency), more for each revision | Fewer than the canary's roughly 12, but not bounded: playbooks and preflight re-observation are not enforced, and every fix is a full revision |
| **With AM-P1/P1b, P2, P4, P5, P6** | 3 | At least 3 (R3 unchanged); expected close to 3 if playbooks hold | Expected few: unseen behaviour is pre-declared as a stop, R1–R2 fixes go through rulings, metadata is gated |
| With FTP route (rank 7, if verified) | 2 (step 4 for Adobe only, or 1 if CSV + FTP covered all three) | as above | as above |
| If Q-C1 were answered "yes" (not recommended now) | 3 | 0 (digest) | as above |

All figures are [derived] estimates.

## 6 Limitations

- Manifests and audits were counted and sampled, not read in full. Revision causes come from the DRs, not from diffing manifests. The Orchestrator's count of audit files matches mine (§2.1).
- The time per loop is derived from DR and RUNLOG timestamps. The overall "about a week" is an [ORCH report].
- The Adobe rejection (which file, and why) and the Dreamstime metadata the Principal typed are not on file (DR-0150). Dreamstime causes H1–H4 stay hypotheses.
- The 3.8 MB tool limit is the Operator's derived reading, not tested.
- The Dreamstime and 123RF withdrawal facts (F-0118, F-0119, F-0124) are cited by ID only and were not re-read here.
- Savings and touchpoint figures are estimates. RS-PS-10 sales metrics cannot be computed: no export exists. Acceptance so far: 123RF 10/10, Adobe 9/10 (DR-0150), Dreamstime 0/12 (including 2 resubmits).
- No network was used. CSV formats and portal facts marked "to research" are unchecked.
- AM-P1 carries an open interpretation question for Root (playbook entries vs L6§5.1 "technical specs").

## 7 Change note

### 7.1 r2 → r3 (A1 r2 FAIL, cycle 2; re-brief DR-0153)

| Finding | Severity | Fix in r3 |
|---|---|---|
| FND-11 | Major | Settled by the Principal in DR-0151, not by this review. §3.1(b) now applies DR-0151: one solicited 'yes' per batch at the metadata or summary review counts as his AM-0017 request for every upload manifest of the batch; it is valid for a manifest only after that manifest passes A1 + A2; the ID + checksum notice goes out before each run; there is no per-manifest quoting. Rank 1 cites DR-0151, names the removed safeguard (per-manifest approval or quoting) and shows the saving: approval-related Principal actions drop from 8 in the canary to 1 per batch (§3.1(b) table). |
| FND-12 | Minor | E3 is one record per file set, re-hashed within 72 h before each run and on any change in Drive 03-final. The 72 h freshness bound is kept explicitly (rank 1, §3.1(a), §4 "Not amendments", §5). |
| FND-13 | Minor | AM-P2 now states that it is ratified together with AM-P4 or after it, and why. It defines the canonical hashed text: the DR's Answer cell, NFC-normalised, whitespace collapsed and trimmed, hashed with SHA-256 by a proposed `kit.py dr-hash` helper that the Operator also uses. |
| FND-14 | Minor | Proposed clauses are written as "RS-CORE-08 clause 3.7" and "RS-CORE-08 clause 3.8", so kit.py lint passes with no Orchestrator edit. The r2 filing comments are removed from this file. The statement r2 carried at line 346, in my own words: in r1 (line 182) and r2 (line 346) I wrote references to the not-yet-existing RS-CORE-08 clause 3.8 in the standard document-plus-clause form. kit.py lint rejects that form for a clause that does not exist yet. ORCH-PS-MAIN reworded both places after submission to pass lint, as its own filing notes in r2 state. I did not make those edits. r3 needs no such edits. |
| FND-15 | Note | Approvals by notice corrected to 8 manifest approvals in 6 DRs, each listed with its manifest (§2.1, §3.1(a), §5). |
| FND-16 | Note | Q-C1 adds K§4.4 (a DC cannot loosen K, so K itself would have to change) and K§1.3 (account standing ranks above speed and cost). |
| FND-17 | Note | Resubmit attribution marked [derived], with the reason (§2.1 items 25–26). |
| Other | — | DR-0150 added: Adobe 9/10 accepted, 1 rejected. It is reflected in §1, the action count (now at least 28) and §6. |

### 7.2 r1 → r2 (A1 r1 FAIL, cycle 1), summary

- FND-1: AM-P3 withdrawn. Bulk submissions stay R3. Rank 1 became "keep R3, make it cheap". The level-C idea became question Q-C1.
- FND-2: ruling lane limited to R1–R2; A1 required on every loosening ruling; hashes in the checksummed body; collateral completed.
- FND-3: Output Report put inside the file.
- FND-4: AM-P2b withdrawn.
- FND-5: L2§1.2 cited instead of L6§5.4.
- FND-6: AM-P5 and AM-P6 made forward-only.
- FND-7: AM-P1 notes that playbook entries are derived observations and lists recon side effects; L3§7.1 draft added as AM-P1b.
- FND-8: lead e reworded.
- FND-9: Principal actions counted.
- FND-10: items resolved by DR-0149 dropped.

## 8 Output Report

=== OUTPUT PS-MAIN-T-0026 r3 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-10@1.0.0 + AM-0015, AM-0016, AM-0017; read-only: L1@1.0.0 L2 (cited §1, §3.3, §5, §6) L5@1.0.0 L7@1.1.0 P-OPS@1.0.0 RS-CORE-05@1.0.0 RS-CORE-08@1.0.0 RS-PS-07@1.0.0 RS-PS-08@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0
deliverable: projects/PS-MAIN/outputs/PS-MAIN-A-0022__canary-process-review__r3.md (PS-MAIN-A-0022 r3; supersedes r2)
criteria:
 1 ✓ Every claim is marked [file]/[DR]/[ORCH report]/[derived]. Limitations are in §6. This report is in the file.
 2 ✓ I-1 to I-8 each have evidence, impact and root cause. Leads a)–g) are answered in §2.4.
 3 ✓ Ranked plan with savings. The trade-off column names removed safeguards, including rank 1's per-manifest approval step removed under DR-0151, and E3 freshness kept.
 4 ✓ AM-P1, P1b, P2, P4, P5 and P6 each have exact text, a level basis and collateral. AM-P2 states its ratification order and its canonical hash. Proposed clauses are written lint-safe. The level-C idea is a question (Q-C1), not an AM.
decisions taken (with citations): the batch approval follows the Principal's answer (DR-0151, L2§3.3), not my judgment. The ruling lane is R1–R2 only (AM-P2 justification). A2-only-first-manifest is incompatible (L4§2.1 R3 row, AM-0017, L4§8.1).
facts used: F-0010, F-0013, F-0015, F-0016, F-0021, F-0107, F-0111, F-0113 (hedged), F-0116, F-0125–F-0132 (VERIFIED except F-0126, not relied on); F-0118, F-0119, F-0124 cited by ID only.   new facts found: none
self-check: rule set ✓ · L6 ✓ · scope ✓ (only this file written; not committed; kit.py lint run on the repo with r3 present, result in the hand-back)
known limitations: §6; the `kit.py dr-hash` helper is proposed, not built.
suggestions (out of scope): §4 "Not amendments"; research tasks in §3.3; Q-C1 only after 3 clean batches
amendment proposals: AM-P1, AM-P1b, AM-P2, AM-P4, AM-P5, AM-P6 (§4); withdrawn: AM-P2b, AM-P3
=== END OUTPUT ===
