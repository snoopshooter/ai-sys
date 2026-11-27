=== BRIEF PS-MAIN-T-0026 ===
from: ORCH-PS-MAIN   to: EXEC
project: PS-MAIN   risk: R1   rule set: RS-CORE-02@1.0.0
stamp: K@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0
model: Claude Opus (executor subagent)   audit plan: self-check + A1 (A2: first task per rule-set version, then 1 in 10 — L4§2.1)
tools allowed: repo read; no network   deadline / budget: one session
GOAL (why): The canary took about a week and over 30 manifest revisions, audits and Operator runs, and the Operator submitted nothing: the Principal finally submitted by hand (DR-0148). Before the next batch the Principal wants the issues reviewed and the process made faster and cheaper, while keeping the safety that matters.

DELIVERABLE (what, one sentence): One review artifact that lists the canary's process issues with evidence and root cause, and proposes a ranked optimization plan (process, tooling, governance amendments) for the next batch.

INPUTS (read what you need; do not read whole registers):
- registers/DECISIONS.md DR-0085 … DR-0148 (the canary history);
- projects/PS-MAIN/runs/*runlog* (all Operator runs: M-0002 runs 1–6, M-0003 runs 1–2, M-0004 runs 1–2, M-0006 run 1) and projects/PS-MAIN/runs/PS-MAIN-canary-outcome-review-20261127__r1.md;
- projects/PS-MAIN/audits/ (A1) and projects/PS-MAIN/audits/a2/ (A2) for T-0020;
- manifests in projects/PS-MAIN/manifests/ (revision counts by file name);
- governance: K, L4, L5, L7, P-OPS, RS-CORE-08, RS-PS-08; registers/AMENDMENTS_PENDING.md (AM-0017).
- Orchestrator issue log (observed in session, use as leads and verify against files):
  a) Manifests written blind before the portal forms were seen → repeated Operator STOPs on unforeseen UI (Adobe auto-include tick, Dreamstime panel fields, 123RF route and item-selection tick, closing panels). Recon came late (DR-0138).
  b) Every fix = new revision → A1 + A2 per revision; Codex A2 round trips; manifests grew past 250 lines; packs over the 80 KB target.
  c) R3 / PRINCIPAL gate for a 10-file canary (DR-0088 deliberate raise) plus approval mechanics (E3 records, checksums, 72 h windows, notices) before AM-0017.
  d) Tooling: Chrome extension cannot attach files over 3.8 MB → Principal uploads; Adobe session expiry; auditor-a1 agent pinned to a model without credits; auditors have no shell to verify checksums; usage limits killed agents mid-task.
  e) Metadata quality: Dreamstime refused all 12 (category drift via DR-0136(e), title≈description, 30–40 generic keywords, auto-suggested keywords kept on manual resubmits).
  f) CSV routes exist (Adobe CSV upload, 123RF 'Upload CSV', Dreamstime CSV) but were not used for the canary.
  g) The Principal's stated wish: "uploading should be automated"; he did not want approval prompts for his own tasks (AM-0017).

SCOPE:
 1. Issue list: each issue with evidence (file/DR), impact (time, revisions, runs), root cause.
 2. Optimization plan, ranked by impact/effort, covering at least: recon-first manifests (or reusable per-agency "portal playbooks" verified once); CSV-based metadata loading per agency (what is VERIFIED vs to research, incl. filename-length limits vs the no-rename rule); risk/gate calibration for routine batches (what can be R2/R1 after a successful canary); audit cost (when A2 is needed, delta audits, interpretive rulings vs revisions); Operator tooling (Chrome tools in operator.md per DR-0105, file-size workaround, session checks); agent model settings and shell access for auditors; metadata quality gates per agency (a pre-submission checklist from the Dreamstime refusal text and agency rules).
 3. For each governance change, draft the amendment text and mark it as an AM proposal (do not edit governance/).
 4. A proposed end-to-end flow for the next batch with expected number of Principal touchpoints.

CONSTRAINTS: RS-CORE-02 (self-check, honest Output Report); RS-PS-10 where it fits; every claim traced to a file or marked as Orchestrator report; no edits outside your one output file; amendments only as proposals (RS-CORE-05, L1§2.4); questions in a QBATCH.
ACCEPTANCE CRITERIA:
 1. RS-CORE-02 criteria: every criterion has evidence; limitations stated.
 2. Every issue has evidence, impact and root cause; issues a)–g) each confirmed, corrected or rejected with reason.
 3. Plan items ranked with expected saving and the safety trade-off stated.
 4. Amendment proposals have exact draft text and cite the clause they change.
OUTPUT FORMAT: one OUTPUT packet with the review written to projects/PS-MAIN/outputs/PS-MAIN-A-0022__canary-process-review__r1.md.
OUT OF SCOPE: theme research (T-0025), Dreamstime metadata rewrite, any portal action.
RELEVANT DECISIONS / FACTS: DR-0088, DR-0105, DR-0106/0107, DR-0124, DR-0136, DR-0138, DR-0147, DR-0148; AM-0017; F-0113.
=== END BRIEF ===
