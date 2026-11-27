---
id: PS-MAIN-A-0022
title: Canary process review — issues, root causes and ranked optimization plan for the next batch
task: PS-MAIN-T-0026
revision: r1
rule set: RS-CORE-02@1.0.0 (RS-PS-10@1.0.0 where it fits)
risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-10@1.0.0 + AM-0015, AM-0016, AM-0017 (RATIFIED overlays)
consulted read-only (brief INPUTS): L1@1.0.0 L5@1.0.0 L7@1.1.0 P-OPS@1.0.0 RS-CORE-05@1.0.0 RS-CORE-08@1.0.0 RS-PS-07@1.0.0 RS-PS-08@1.0.0 DL-PS-1@1.1.0 DL-PS-2@1.0.0
refs: BRIEF PS-MAIN-T-0026; DR-0085…DR-0148; runs/*runlog* (M-0002 runs 1–6, M-0003 runs 1–2, M-0004 runs 1–2, M-0006 run 1); runs/PS-MAIN-canary-outcome-review-20261127__r1.md; audits/PS-MAIN-T-0020__A1-audit__*; audits/a2/PS-MAIN-T-0020__*; manifests/PS-MAIN-M-000[2-6]__*; outputs/PS-MAIN-A-0016__metadata-M-0001__r4.md (+ Adobe CSV r4); research/PS-MAIN-A-0001 r2; registers/FACTS.md rows F-0010, F-0015, F-0016, F-0021, F-0107, F-0111, F-0113, F-0116, F-0125–F-0132; .claude/agents/*.md
status: SUBMITTED (not accepted; the executor does not accept its own work, K§2.4)
---

# PS-MAIN-A-0022 r1 — Canary process review

**Evidence markers.** `[file: …]` = read in this task from the named repository file; `[DR-nnnn]` = Decision Record in registers/DECISIONS.md; `[ORCH report]` = the Orchestrator issue log in the brief, not otherwise confirmed; `[derived]` = my reasoning from the cited evidence; `[assumed]` = flagged assumption. Paths are relative to `projects/PS-MAIN/` unless they start with `governance/`, `registers/` or `.claude/`.

## 1 Summary

- **What happened.** Between DR-0088 (2026-11-21) and M-0006 run 1 (2026-11-22T13:44Z), T-0020 produced **38 manifest revisions** (M-0002 r1–r13, M-0003 r1–r12, M-0004 r1–r10, M-0005 r1, M-0006 r1–r2), **17 package revisions** (A-0017 r1–r17), **20 A1 audit files**, **12 A2 audit files** and **15 A2 packets**, and **11 Operator runs**. No run saved metadata or submitted a file. The Principal then submitted by hand; 123RF approved 10/10, Dreamstime refused 12/12, and the Adobe result is unknown [file: manifests/, audits/, audits/a2/, outputs/, runs/; DR-0148; canary outcome review].
- **Main root cause.** Manifests were written before anyone had seen the portal forms. **10 of the 11 runs** stopped on portal behaviour or account state that no manifest had foreseen (§2.2). Each stop led to a ruling, then a new revision, then A1, A2, a new E3 record, an approval or notice, and a new run. The R3 / PRINCIPAL gate and A2-per-revision made each loop expensive.
- **Second root cause.** The process put a lot of care into how files were submitted and very little into whether agencies would accept the metadata. A-0016 used one metadata set for all three agencies, with no per-agency acceptance checklist. Dreamstime refused all 12 files as "info issues" [file: outputs/PS-MAIN-A-0016__metadata-M-0001__r4.md §2; canary outcome review].
- **Plan, top five by impact/effort:** (1) set routine batches to R2 with the Orchestrator as gate; (2) verify per-agency portal playbooks once, using recon runs and the existing RUNLOGs; (3) give the Orchestrator a ruling lane and use delta audits instead of revisions; (4) add per-agency metadata quality gates; (5) load metadata by CSV, using short file names set at generation. Five AM proposals and two non-governance configuration changes follow (§4). The expected Principal touchpoints per batch drop from more than 20 to 3–4 (§5) [derived].
- **Safety flag found during the review (blocking for DR-0148(3) planning).** A-1026 was resubmitted to Dreamstime on 11/24 and A-1009 on 11/26 [file: canary outcome review]. DL-PS-2§5.3 says "never resubmit the same image more than once". Neither file may be resubmitted again, so the planned 2-file Dreamstime re-canary must use other files [derived].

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
| Elapsed | "about a week" [ORCH report]. On file, the intense phase covers 2026-11-21 to 2026-11-22. The Dreamstime refusals of the manual submissions are dated 11/23, and DR-0148 is dated 11/27. | DRs, canary outcome review |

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

**I-3 R3 / PRINCIPAL gate for a 10-file canary.** *Evidence:* DR-0088 Q-?2 "R3 / gate PRINCIPAL as a deliberate raise (K§6.2, K§6.1 — first submissions to new accounts)". The M-0002 r13 risk basis says "A 10-file canary would otherwise be R2 (DC-PS§5.1 …)" [file: manifests/PS-MAIN-M-0002__canary-upload-adobestock__r13.md line 10]. DR-0113(4) found the Adobe account already had 22 items, and R3 stayed. *Impact:* 8 approval/notice DRs; checksum quoting before AM-0017 (DR-0105); 72 h windows (L5§3.4) tied to E3 windows (DR-0091); the AM-0017 notice route after 2026-11-21. *Root cause:* DC-PS§5.1 already classes canary submissions as R2. The raise was a one-off S-level judgment, and no rule says when such a raise stops applying. Under L4§2.1, R3 also forced A2 on every task revision.

**I-4 Approval and evidence mechanics.** *Evidence:* 12 E3 records for 10 files that never changed (E3 "taken after the last manifest change and no more than 72 h before the run", DR-0091 FND-3). Preconditions E1, E3, E7, E9 and E10 each needed their own DR records (DR-0105, DR-0108, DR-0114, DR-0116, DR-0120, DR-0128, DR-0131). *Impact:* about 12 E3 cycles and repeated approval texts. A run could not start until the Principal had answered (E10 waited on "what is the difference?", DR-0116). *Root cause:* the file-integrity check was tied to manifest revisions instead of the file set. Each precondition was invented per manifest, with no reusable checklist.

**I-5 Tooling gaps.** *Evidence:* Chrome file_upload limit of 3.8 MB, derived by the Operator from the tool's description and not tested [file: M-0002 run 1 RUNLOG]. The Principal therefore uploaded the files (DR-0106, DR-0107). `.claude/agents/operator.md` still lists `tools: Read, Bash`, although DR-0105 asked for the Chrome tools to be added [file: .claude/agents/operator.md]. `.claude/agents/auditor-a1.md` is pinned to `model: fable`, but A1 ran on Opus because "Fable needs credits" (DR-0089) [file: .claude/agents/auditor-a1.md]. The auditor has no shell (`tools: Read, Grep, Glob, WebSearch, WebFetch`), so the Orchestrator recomputed checksums for it (A1 r13 header: "auditor had no shell"; DR-0089 Q-?1). The Adobe session had expired by 2026-11-27 [file: canary outcome review]. M-0004 r11 was never written because "the executor hit the weekly usage limit" [file: canary outcome review]. *Impact:* the Principal does every file upload. Checksum checks pass back through the Orchestrator. An executor died mid-task. A sign-in is needed before any run. *Root cause:* agent configuration has not followed the decisions (DR-0105 follow-up still open). There is no file route other than the browser picker. Oversized packs and repeated revisions drive token use [derived].

**I-6 Metadata not fit for the strictest agency.** *Evidence:* Dreamstime refused 12/12 with a generic "info issues" reason [file: canary outcome review]. A-0016 r4 used **one shared title and keyword set for all agencies** ("shared title (≤ 70) and keyword set (≤ 49) reused; no Dreamstime-specific limit applied") [file: A-0016 r4 §2]. Each description restates the title's core phrase and adds placement or lighting detail. Canary files carry **29–32 keywords** that mix visible terms with generic concept terms (e.g. A-1011: "investment, future, planning, student loan"; A-1009: "gift, celebration, romantic") [file: A-0016 r4 §3, Adobe CSV r4]. The A2 for metadata was the Principal's review of a one-page summary (DR-0086, DR-0087, AM-0016), with no agency acceptance criteria. *Impact:* 0 % approval at Dreamstime. Under F-0113 (hedged "may be") the weekly limit can scale down at 0–10 % approval, although new contributors keep the full tier for their first 50 submissions. Two refused files have already used their one resubmission (DL-PS-2§5.3). *Root cause:* RS-PS-07§4.1 checks limits, trademarks, relevance (spot check) and the AI flag, but it has no per-agency acceptance checklist. Dreamstime publishes no numeric limits (F-0129), so "no limit found" was read as "shared set is fine". The refusal text names title/description similarity, generic keywords and the exact AI category.

**I-7 AI-category string drift (Dreamstime).** *Evidence:* A-0016 r4 and DR-0100 used "Illustrations and Clip Art/AI-generated" (F-0013 #4). DR-0102 Q-?2 also accepted "Illustrations & Clipart/Generative AI" (F-0116/F-0130). DR-0136(e) set field 1 to "parent 'Illustrations & Clipart' + child". The refusal text requires "Illustrations and Clip Art/AI generated" [file: canary outcome review]. *Impact:* not proven. The Principal submitted by hand, and the category he chose is unknown (DR-0148(4)). *Root cause:* two VERIFIED sources disagree on the string (F-0013 vs F-0116/F-0130, the latter a 2020 source flagged "UI may have changed"), and the conflict was settled by accepting either string instead of raising it under L6§5.4.

**I-8 Principal's manual actions created states the manifests did not cover.** *Evidence:* 3 extra files uploaded (DR-0113, DR-0114). 123RF was re-uploaded through "AI Images" (DR-0128). Stale tabs held unsaved entries (DR-0141(3), DR-0144(2)). The manual resubmits used auto-suggested keywords [file: canary outcome review]. *Impact:* stop at run 2; extra DRs (DR-0113, DR-0114, DR-0131, DR-0144). *Root cause:* the Principal's part of the workflow (what to upload, where, and what not to touch) was not written down as a short checklist for him before the runs.

**I-9 Filing and governance hygiene (Notes).** *Evidence:* `audits/a2/PS-MAIN-T-0020__A2-audit__r13.md` (131 bytes) holds only the text "I approve PS-MAIN-M-0002 r13 for execution as Principal. SHA-256: b6575dcf…af04", not an audit. The checksum matches M-0002 r13 (`kit.py checksum`, run in this task). DR-0148 cites "M-0002 r13 (A2 PASS, issue #41)" [file]. No A2 audit file exists for M-0003 r12, which DR-0148 records as A2 FAIL. AM-0017 amends L5§3.3, a law, but its level column says "I" [file: registers/AMENDMENTS_PENDING.md]; K§4.5 would make it Lw. It was ratified by the Principal, so its effect does not change. DR-0148(3) names T-0026 as the Dreamstime metadata task, but this brief uses T-0026 for the process review. *Impact:* weaker audit trail (L3§8.1, K§2.5). Text that reads like a Principal approval sits in an audit file; if it came from the A2 provider's reply, it is not a Principal approval. *Root cause:* manual filing of external A2 replies under time pressure [derived].

### 2.4 Orchestrator leads a)–g): confirmed, corrected or rejected

| Lead | Verdict | Reason / evidence |
|---|---|---|
| a) Manifests blind → repeated STOPs; recon late (DR-0138) | **Confirmed** | 9 of 11 stops were on unforeseen UI or state (§2.2). Recon M-0006 came only after the 10th run (DR-0138, DR-0145, DR-0147). All four listed examples are on file: Adobe auto-include (DR-0141), Dreamstime panel fields (DR-0136), 123RF route (DR-0124, DR-0138), item-selection tick and panel that would not close (DR-0147). |
| b) Every fix = revision → A1 + A2; Codex round trips; manifests > 250 lines; packs > 80 KB | **Confirmed, with detail** | 38 revisions; manifests up to 262–269 lines; 14 of 15 A2 packets over 80 KB (max 295.6 KB). Correction: not *every* fix led to a revision. DR-0109, DR-0137, DR-0144, DR-0145 and DR-0146 settled findings by ruling without a text change, but that pattern came late and has no basis in governance. |
| c) R3 / PRINCIPAL gate for a 10-file canary (DR-0088) plus approval mechanics before AM-0017 | **Confirmed** | DR-0088 Q-?2; manifest risk basis "would otherwise be R2" (DC-PS§5.1); DR-0105 checksum quote; 12 E3 records; 8 approval/notice DRs. AM-0017 (DR-0112) took out the quoting step, but the notices and the A1 + A2 per revision stayed. |
| d) Tooling: 3.8 MB limit; Adobe session expiry; auditor-a1 model without credits; no auditor shell; usage limits | **Confirmed, one qualifier** | All five are on file (I-5). Qualifier: the 3.8 MB limit is the Operator's reading of the tool description, "not a tested result" [M-0002 run 1 RUNLOG]. The Adobe session expiry on file is the 2026-11-27 read-only check. During runs, a transient sign-in redirect cleared by itself (run 3, DR-0130(3)). |
| e) Dreamstime refused all 12 (category drift via DR-0136(e), title≈description, 30–40 generic keywords, auto-suggested keywords kept on manual resubmits) | **Partly confirmed, partly corrected** | 12/12 refused: confirmed. Category drift in the manifests: confirmed (I-7), but its causal role is **unproven** because the manual category choice is unknown (DR-0148(4)). Title≈description: **corrected**. Descriptions repeat the title's core phrase and add detail; they are not identical. A similarity refusal is still plausible. Keyword count: **corrected to 29–32** per canary file in A-0016 r4 (not 30–40); what the Principal actually typed is not on file. Auto-suggested keywords on the two resubmits: confirmed [canary outcome review]. The refusal reason is generic, so all causes stay hypotheses H1–H4. |
| f) CSV routes exist (Adobe CSV, 123RF "Upload CSV", Dreamstime CSV) but were not used | **Confirmed, with status per agency** | Adobe CSV format VERIFIED (F-0107: Filename ≤30 required, Title ≤70, Keywords ≤50, Category optional by number, no AI column). It was deferred on purpose: DR-0085 Q-?4, DR-0089 FND-6, DR-0107. Names are 32–34 characters (A-0016 r4), and category codes are UNVERIFIED (F-0126). 123RF "Upload CSV" control: observed in the portal (M-0004 run 2 RUNLOG; M-0006 run 1), format **not** in FACTS. Dreamstime CSV: VERIFIED that it exists and goes **via FTP after the images appear** (A-0001 r2 DT-5; F-0015, F-0016); template layout NOT VERIFIED (F-0129 "Image XLS template UNINSPECTED"). DR-0085 chose web entry for the canary. |
| g) Principal wants automated uploading and no approval prompts for his own tasks | **Confirmed** | DR-0107 ("automated loading via csv need to be set"); DR-0117 ("uploading should be automated"); AM-0017 / DR-0112 ("do not asks approvals if the tasks was from me"). |

## 3 Optimization plan (ranked by impact / effort)

Savings are **[derived] estimates** from the canary counts in §2.1. They are not measured. "Safety trade-off" states what is lost and how it is contained.

| Rank | Item | Impact | Effort | Expected saving | Safety trade-off |
|---|---|---|---|---|---|
| 1 | **Gate calibration**: routine batches at or below the threshold are R2, gate ORCH (DC-PS§5.1, L5§3.2). R3 only for a named reason (AM-P3) | High | Low | Removes the 8 approval/notice cycles and checksum quoting. No AM-0017 notices for R2. A2 after the first 3 RS-PS-08 tasks drops to 1 in 5 (L4§2.1) | The Principal no longer pre-approves each upload; he sees it in the digest and can stop runs. Contained by: canary (DL-PS-2§3.2) kept; R3 still above 50 files/agency/day and after any account warning (DL-PS-2§5.2). Note: R2 still needs A2 for the first 3 tasks per rule-set version, and T-0020 counts as the first. |
| 2 | **Portal playbooks** per agency, built now from the 11 RUNLOGs, then completed by one read-only recon run per agency (R1, gate ORCH). Manifests cite playbook entries instead of guessing (AM-P1) | High | Medium (most observations already exist) | 9 of 11 stops were UI unknowns. Expected: at most 1 revision per agency manifest after recon [derived] | Playbooks go stale. Contained by: preflight compares the live page with the playbook, and any difference is a STOP; entries expire 30 days after their last observation; behaviour never observed may not carry a write. |
| 3 | **Ruling lane + delta audits**: bounded Orchestrator rulings bind a run without a revision; revisions are audited on the delta; A2 is not repeated for R1–R2 deltas that add no write (AM-P2, AM-P4) | High | Low | Removes most revisions caused by narrow stop or label fixes (DR-0119, DR-0129, DR-0141 type). Codex round trips drop from about 10 to at most 1–2 per task | Rulings sit outside the checksum. Contained by: the ruling must quote the RUNLOG verbatim, add no write, field value or control, and be listed in the approvals line and loaded at check-in. Loosening rulings need A1. |
| 4 | **Metadata quality gate per agency** (pre-submission checklist from the Dreamstime refusal text and agency FACTS); per-agency description and keyword sets where needed (AM-P5) | High (acceptance, account standing) | Low | Aims to avoid repeats of 0/12 refusals. Protects the F-0113 tier and the one-resubmission budget (DL-PS-2§5.3) | More metadata authoring time per batch. No safety loss; standing improves. |
| 5 | **CSV-first metadata loading** (Adobe now; 123RF and Dreamstime after research) with **short file names set at generation** (AM-P6) | High | Medium–High (research + naming change) | Removes per-file web-form entry, the largest stop area (field entry, persistence checks, include ticks). Operator steps shrink to: import CSV → verify read-only → AI flag → submit | A bulk import error hits many files at once. Contained by: canary 2 files, read-only verify after import, CSV validated by script against the VERIFIED format before upload. |
| 6 | **Agent and tool settings**: A1 model = Opus by profile override (L7§1.2); checksum computed by `kit.py pack` into the audit packet; Chrome tools added to operator.md (DR-0105 follow-up); session check at notice time | Medium | Low | Removes the credit-fail fallback, checksum relays and the Operator-instance improvisation | Opus auditing Opus still meets L4§3.2 ("at least as capable"). A checksum in the pack is only as trustworthy as kit.py; the auditor stays read-only, with no write tool added. |
| 7 | **File-size route**: keep Principal drag-and-drop for now (1 touchpoint per batch); research FTP for Dreamstime/123RF from the GitHub Actions runner (as for generation, DR-0021) | Medium | Medium–High | Could remove the last manual upload step for 2 of 3 agencies | FTP credentials become new secrets (L5§6). They need minimum scopes, an Operator manifest and a runner audit. Recompressing files under 3.8 MB is **rejected**: it changes bytes (E3, byte-identical finals DR-0087) and risks quality and spec. |
| 8 | **Pack and package hygiene**: delta A2 packets ≤ 80 KB (L7§3.1); stop revising A-0017 for listing changes, since manifests are authoritative (DR-0134); E3 tied to the file set, not the manifest revision | Medium | Low | 12 E3 records → 1 per file set; fewer package revisions; smaller, cheaper audits | None material: the files are identical. A file change still forces a new E3. |
| 9 | **Principal workflow card** per batch: what to upload, where, which items to leave alone, close stale tabs, stay signed in | Medium | Low | Avoids I-8 stops (extra files, wrong flow, stale tabs) | None. |
| 10 | **Filing hygiene** (I-9): re-file the A2 r13 reply and the M-0003 r12 A2 audit; Root to correct the AM-0017 level label; resolve the T-0026 ID collision | Low | Low | Audit trail restored | None. |

### 3.1 Details per required topic

**Recon-first / portal playbooks (rank 2).** Most of each agency's UI is already on record:
- **Adobe** (runs 2–6): route via helpx link → `/en/portfolio`; Uploaded Files grid; panel fields; Title Case categories; AI note text; "Recognizable people or property?"; auto-include; "Submit N files"; payout flag.
- **Dreamstime** (runs 1–2, DR-0136): `/upload` with reload; tabs; tooltip names; licence tabs; extended-licence boxes; "AI Generated" box; suggested keywords; "Save edits"; "Submit commercial".
- **123RF** (runs 1–2, M-0006): Profile → Contributor Dashboard → Upload content → AI Images; Manage content → DRAFT; panel fields; selection tick on opening; panel will not close; "Save draft"; "Submit for review"; "Upload CSV".

Still unseen: what happens after save and after submit on all three portals. A read-only recon cannot observe that. Two cheap sources exist. First, the Principal has already submitted by hand on Adobe and 123RF, so a short description or screenshots of those screens can fill the playbook as `[observed by Principal]`, which is derived and not VERIFIED. Second, the first canary file of the next run serves as the observation, with fail-safe stops kept. Playbooks are project files (e.g. `projects/PS-MAIN/playbooks/<agency>__r<n>.md`); RS-CORE-08 does not name that location today (AM-P1).

**CSV-based metadata loading per agency (rank 5).**

| Agency | VERIFIED | To research (P-RES, cross-provider for R2 use) | Blockers |
|---|---|---|---|
| Adobe Stock | F-0107: UTF-8, ≤5,000 rows, ≤1 MB, Filename ≤30 required, Title ≤70, Keywords ≤50, Category optional (number), Releases optional, no AI column. F-0127(b): Category optional in CSV | Whether the 30 characters include the extension; how CSV rows match uploaded files; whether the gen-AI tick and "Recognizable people or property?" can be set in bulk in the portal after import; category codes (F-0126 UNVERIFIED) or leave Category for the portal | Names are 32–34 characters (A-0016 r4). DL-PS-1§6.3 forbids renaming, so **short names must be set at generation** for new batches (AM-P6). With a 30-character limit including the extension, `PS-MAIN-A-nnnn_` (15) + `.jpg` (4) leaves an 11-character slug, e.g. `PS-MAIN-A-1234_mom08v1i1.jpg` (28) [derived]. The current 13 files cannot use the Adobe CSV. |
| 123RF | Nothing on CSV. F-0131 (≥7 keywords, description required, no title field); F-0132 (License Type Commercial) | "Upload CSV" format (columns, delimiter, filename match, whether the AI Images flow accepts it), seen in the portal (M-0004 run 2, M-0006) | Format unknown |
| Dreamstime | DT-5 / F-0015, F-0016: "Image data" + "MR data" templates, no AI field, CSV **by FTP** after the images appear in Unfinished | Template layout (F-0129: XLS "UNINSPECTED"); whether a web CSV upload exists; how the AI category and AI statement are carried | FTP tool and credentials (rank 7); layout unverified |

**Risk/gate calibration (rank 1).** After a canary that agency review accepted, the next batches of the same type at ≤ 50 files/agency/day are R2 under DC-PS§5.1. That is the default reading already. AM-P3 makes it explicit so that DR-0088-style raises need a named reason. For Dreamstime, the canary is **not clean** (0/12), so the next Dreamstime submission is again a canary. DL-PS-2§5.1 also applies: Dreamstime is past the alert threshold (30 % per batch), so the rule is "pause submissions to that agency and run RS-PS-09" before any resubmission [derived from DL-PS-2§5.1, DC-PS§4.1, profile]. DR-0148(3) plans research (T-0025) first, which is consistent. Also check that an RS-PS-09 analysis is on record before resubmitting; the canary outcome review may serve, but it is not filed as an RS-PS-09 output [derived].

**Audit cost (ranks 3 and 8).** A2 is needed for: R3; R2 for the first 3 tasks per rule-set version (RS-PS-08@1.0.0: T-0020 is task 1) and then 1 in 5; image-bound work through the Principal's review (AM-0016). A2 is not needed (proposal AM-P4) for R1–R2 revisions whose delta adds no write action, field value or control and passes A1. Interpretive rulings (AM-P2) replace revisions for verbatim-quoted UI observations.

**Operator tooling (ranks 6, 7).**
- Add the Chrome connector tools to `.claude/agents/operator.md`. This closes DR-0105's follow-up and ends the "one dedicated agent instance" workaround. It is a configuration change; editing `.claude/` is outside this executor's scope.
- Session check: the notice (or the digest line for R2) asks the Principal to be signed in to the named portals. The Operator's first action reads the signed-in state, and a sign-in form means STOP (already practice, DR-0130(3)).
- File size: as in rank 7.

**Agent model settings and auditor shell (rank 6).**
- Set the project profile's "Model overrides" to A1 = Claude Opus while Fable has no credits (L7§1.2 allows a per-project override). Align `.claude/agents/auditor-a1.md` with it. This is a configuration change for the Orchestrator or Principal.
- Auditor shell: prefer `kit.py pack --type audit…` writing the computed checksum of the artifact under audit into the packet (tooling change) over giving auditors Bash, which would add a write-capable tool to an auditor [derived].
- Usage limits: smaller delta packs; executors write their artifact file early and update it, so that a killed agent leaves a partial file [derived].

**Metadata quality gates (rank 4).** Checklist, from the Dreamstime refusal text [canary outcome review] and the agency rules (F-0013, F-0116, F-0131, F-0132, DL-PS-2§2):
1. Description adds visible detail and does not restate the title (Dreamstime: "similar or identical title and description").
2. No all-caps words; English; spell-checked.
3. Keywords are visible content first and specific (variety, material, colour, composition). Use a concept term only if the image clearly shows it. Aim for 15–25 for Dreamstime (DR-0148(3) target) and ≥7 for 123RF (F-0131).
4. The AI category string is exactly as the agency's current VERIFIED fact names it. If two facts conflict (I-7), raise it (L6§5.4); do not accept either string.
5. The AI statement is in the description where required (F-0116).
6. No model-release flag when no person is shown.
7. Portal auto-suggested keywords and categories are removed, never kept.
8. A file refused once and resubmitted once is never resubmitted again (DL-PS-2§5.3): A-1009 and A-1026 at Dreamstime.

## 4 Amendment proposals (RS-CORE-05§4 format; proposals only — not filed, governance not edited, L1§2.4)

=== AMENDMENT AM-? (AM-P1: portal playbooks) ===
target: RS-CORE-08§2.1 and new §3.7 (1.0.0)   level: I   bump: MINOR
origin: task PS-MAIN-T-0026 (I-1; DR-0138, DR-0147)
current text (§2.1): "Accepted artifacts to apply; target-system FACTS (API, limits, quotas); profile thresholds; a current-state export where available."
new text (§2.1): "Accepted artifacts to apply; target-system FACTS (API, limits, quotas); profile thresholds; a current-state export where available; for targets operated through a web interface, the portal playbook (§3.7)."
new text (§3.7, added): "**§3.7** For a target operated through a web interface, every page, label, control, pre-filled value and behaviour that an action relies on is taken from a portal playbook: a project file under /projects/<PRJ>/playbooks/ built from Operator RUNLOGs, including read-only reconnaissance runs (R1, gate ORCH), each entry citing the RUNLOG that observed it and the date. A write action may rely only on behaviour observed in a cited RUNLOG; for behaviour never observed the manifest states a stop. The Operator's preflight compares the live page with the cited entries; any difference is a stop. An entry is valid for 30 days from its last observation."
reason: 9 of 11 canary runs stopped on unforeseen UI (A-0022 §2.2); manifests were written before the forms were seen.
collateral: clauses citing RS-CORE-08§2/§3: RS-PS-08§2.2 (writes the manifest under RS-CORE-08 — no conflict); L3§7.1 layout lists project folders but not playbooks/ (checked: L3§7.1 is a layout list; adding a folder is a conflict only if the list is exhaustive — flag for Root: add "playbooks/" to L3§7.1 in the same recompilation, Lw PATCH); L5§2.1 (manifest contents — no conflict).
affected past work: none (forward-only; past manifests closed by DR-0148)
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P2: bounded interpretive rulings) ===
target: RS-CORE-08, new §3.8 (1.0.0)   level: I   bump: MINOR
origin: task PS-MAIN-T-0026 (I-2; precedent DR-0109, DR-0137, DR-0144, DR-0145, DR-0146)
current text: — (new clause)
new text: "**§3.8** After audit, the Orchestrator may settle an auditor Minor or Note, or an Operator finding, by a Decision Record that binds the run without changing the manifest text only if the ruling (a) adds a stop or a record-only observation, or (b) classifies a label, message or page state quoted verbatim from a cited RUNLOG as matching a named label or as record-only; and it adds no write action, field value, control or target. A ruling under (b) needs a PASS from an A1 auditor on the ruling text. Binding rulings are listed by DR ID in the manifest's approvals line and loaded by the Operator at check-in. Any other change is a new revision."
reason: most canary revisions fixed one label or stop (DR-0119, DR-0129, DR-0141); the late ruling pattern worked but has no basis.
collateral: L5§3.4 (approval expires on any change — needs AM-P2b below); P-OPS§2.1 (check-in verifies the manifest; listing rulings in the approvals line is consistent, the approvals line is outside the checksum per DR-0105 practice — confirm kit.py checksum behaviour); P-OPS§6.1 "no running an unapproved or modified manifest" (no conflict: text unchanged).
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P2b: approval survives a bounded ruling) ===
target: L5§3.4 (1.0.0)   level: Lw   bump: MINOR
origin: task PS-MAIN-T-0026 (I-2)
current text: "**§3.4** An approval expires after 72 hours or on any change to the manifest."
new text: "**§3.4** An approval expires after 72 hours or on any change to the manifest. A ruling that RS-CORE-08 proposed clause 3.8 (AM-P2) allows and that is listed in the approvals line is not a change; any other new instruction to the Operator is."
reason: without it, AM-P2 rulings would sit in tension with L5§3.4.
collateral: AM-0017 overlay on L5§3.3 (no conflict); P-OPS§2.1 "approval not expired" (consistent); P-OPS§6.1 (consistent).
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P3: gate calibration for agency submissions) ===
target: RS-PS-08§2.3 (1.0.0)   level: I   bump: MINOR
origin: task PS-MAIN-T-0026 (I-3; DR-0088 Q-?2, DR-0113(4))
current text: "**§2.3** Set the gate: above the profile threshold → R3, Principal (DC-PS§5.1)."
new text: "**§2.3** Set the gate: above the profile threshold → R3, Principal (DC-PS§5.1). At or below it, including canaries → R2, Project Orchestrator after the required audits (L5§3.2). Raise to R3 under K§6.2 only for a reason named in a Decision Record: the first submission of the project's content to an agency account; an open agency warning, notice or incident on the account (DL-PS-2§5.2); or an upload route or portal flow with no clean run on record. The raise ends when that reason ends."
reason: DC-PS§5.1 already classes canaries as R2; the open-ended raise carried R3 cost through 38 revisions.
collateral: DC-PS§5.1 (consistent — tightens nothing, loosens nothing); K§6.2 (still applies, now with a recorded reason); L4§2.1 (R2 still needs A2 for the first 3 tasks per rule-set version); DL-PS-2§3.2 canary unchanged.
affected past work: none (T-0020 closed)
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P4: audits of revisions) ===
target: L4§2.1 (1.1.0, with AM-0015/AM-0016 overlay)   level: Lw   bump: MINOR
origin: task PS-MAIN-T-0026 (I-2)
current text (relevant part): the table row "R2 | required | required | first 3 tasks per rule-set version and per new project, then 1 in 5 | sees in digest" and the notes (AM-0014; AM-0016). No text on revisions.
new text (add after the AM-0016 sentence): "A revision of an artifact that has passed an audit tier is re-audited at that tier on the delta: the changed text and every clause it references. For R1–R2 work, a revision whose delta adds no write action, field value, control or target and passes A1 needs no new A2."
reason: about 10 Codex A2 round trips on deltas; A2 packets of 77–296 KB.
collateral: L4§3.4 (A2 sees A1 only after its own report — unchanged); L4§7 revision cycles (consistent); L4§9.1 audit misses (unchanged); L5§3.3 / AM-0017 (R3 still requires A2 on every revision — unchanged).
affected past work: none
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P5: per-agency metadata quality gate) ===
target: RS-PS-07§4.1 (1.0.0)   level: I   bump: MINOR
origin: task PS-MAIN-T-0026 (I-6, I-7; DR-0148)
current text: "**§4.1** Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format."
new text: "**§4.1** Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format. Per target agency, a recorded pre-submission check passes: the description adds visible detail and does not restate the title; no all-caps words or misspellings; keywords lead with specific visible content and include concept terms only when the image clearly conveys them, within the agency's FACTS count and guidance; the AI category and AI statement are exactly as the agency's current VERIFIED facts state, and conflicting facts are raised (L6§5.4), not chosen between; no release flag without a person or property shown; portal-suggested keywords or categories are never kept unless they are in the audited metadata. Shared metadata across agencies is allowed only where every agency's check passes."
reason: Dreamstime 0/12 "info issues"; refusal text lists exactly these causes.
collateral: DL-PS-2§2.1–2.3 (consistent, operationalises them); DL-PS-2§5.3 (unchanged); RS-PS-07§2.3 (CSV per agency — consistent).
affected past work: query: stamp contains RS-PS-07@1.0.0 (A-0016 r1–r4) — candidates for re-check before any further Dreamstime resubmission.
=== END AMENDMENT ===

=== AMENDMENT AM-? (AM-P6: file names fit agency CSV limits) ===
target: DL-PS-1§6.3 (1.1.0)   level: Lw   bump: MINOR
origin: task PS-MAIN-T-0026 (lead f; DR-0085 Q-?4, DR-0107; F-0107)
current text: "**§6.3** File name `<PRJ>-A-<nnnn>_<slug>.<ext>`, unchanged through the pipeline."
new text: "**§6.3** File name `<PRJ>-A-<nnnn>_<slug>.<ext>`, unchanged through the pipeline. The slug is set at generation so that the full name, extension included, is no longer than the shortest file-name limit in the VERIFIED CSV specifications of the project's target agencies."
reason: Adobe CSV requires Filename ≤30 (F-0107); current names are 32–34 characters and cannot be renamed; fixing at generation keeps the no-rename rule.
collateral: RS-PS-04§2.1 "name files per DL-PS-1§6.3" (consistent); RS-PS-06§2.4 keep names (consistent); RS-PS-03 prompt IDs feeding the slug (check at recompilation); L6§3.2 provenance (unchanged). Open fact: whether Adobe's 30 includes the extension — the text takes the conservative reading.
affected past work: none (existing files keep their names; the Adobe CSV is simply not used for them)
=== END AMENDMENT ===

Not proposed as amendments (configuration or S-level, no governance text needed): A1 model override in the profile (L7§1.2); Chrome tools in operator.md; checksum in `kit.py pack`; E3 tied to the file set (replaces DR-0091 FND-3 by a new S-level DR); Principal workflow card; AM-0017 level label (Root housekeeping); the T-0026 ID collision.

## 5 Proposed end-to-end flow for the next batch

Assumes AM-P1, AM-P3, AM-P4 and AM-P5 are ratified, the Adobe CSV route has been researched, and new files are named under AM-P6. Without them, steps 5–7 fall back to today's web-form route with R2 gating where DC-PS§5.1 allows.

| # | Step | Who | Gate / audit | Principal touchpoint |
|---|---|---|---|---|
| 0 | One-time before the batch: playbooks drafted from the existing RUNLOGs; one read-only recon run per agency (R1); research tasks for the CSV formats (123RF, Dreamstime), the Adobe Filename question and FTP | Executor, Operator, Researcher | ORCH; A1; cross-check for facts (P-RES§5) | 0–1 (optional: describe the post-submit screens from his manual submissions) |
| 1 | Prompts with short slugs (AM-P6) → generation (automated, DR-0008, DR-0021) | Executor, Operator | R1, ORCH | 0 |
| 2 | Curation + file prep | Executor | A1 + Principal review as A2 (AM-0016) | **1** (one review of files and curation) |
| 3 | Metadata per agency + quality-gate check (AM-P5) + CSVs | Executor | A1 + Principal review as A2 (AM-0016) | **1** (one-page summary per agency) |
| 4 | Files into the portals: Principal drag-and-drop (until an FTP route is verified) plus workflow card (rank 9) | Principal | — | **1** (one sitting, 3 portals; also confirms he is signed in) |
| 5 | Manifest per agency, citing the playbook and CSV: import CSV → read-only verify → AI flag → canary 2 → verify → rest | Executor | R2, gate ORCH; A1; A2 only while RS-PS-08@1.0.0 is within its first 3 tasks, then 1 in 5; rulings per AM-P2 | 0 (digest; may stop any run) |
| 6 | Operator runs (one Chrome session at a time) | Operator | P-OPS stops unchanged | 0 |
| 7 | Review results (RS-PS-09) and portfolio register; Dreamstime treated as a fresh canary until clean | Executor, ORCH | A1 | 0 (digest) |

**Expected Principal touchpoints: 3 per batch** (4 with the optional step 0), compared with 22 Principal-involved DRs plus 3 uploads and the manual submissions in the canary [derived from §2.1]. If FTP proves workable for Dreamstime and 123RF, step 4 shrinks to Adobe only.

## 6 Limitations

- I read every RUNLOG and DRs DR-0085…DR-0148 in full or in large part. Manifests and audits were counted and sampled (verdict lines, headers, risk basis), **not read in full**. Revision causes come from the DRs, not from diffing the manifests.
- The time impact per loop is derived from DR dates and RUNLOG timestamps. The overall "about a week" is an [ORCH report].
- The Adobe outcome is unknown (session expired; DR-0148(2)). The manual Dreamstime metadata the Principal entered is not on file. Causes H1–H4 stay hypotheses.
- The 3.8 MB tool limit is the Operator's derived reading, not tested.
- The savings in §3 are estimates, not measurements. RS-PS-10 metrics (RPI, downloads) are not computable: no sales export exists yet. Acceptance rates are 123RF 10/10, Dreamstime 0/12 (including 2 resubmits) and Adobe unknown [canary outcome review].
- No web access was used (brief: "no network"), so the CSV formats and portal facts marked "to research" were not checked.
