=== BRIEF ROOT-T-0001 r2 ===
from: ORCH-ROOT   to: EXEC
project: ROOT   risk: R3   rule set: RS-CORE-05@1.0.0
stamp: K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 + AM-0001..AM-0011, AM-0013, AM-0014
model: Claude Opus (executor)   audit plan: self-check + A1 consistency audit (RS-CORE-06) + A2 (Codex) + Principal approval by merging PR #17
tools allowed: Read, Write, Edit, Bash (git on branch amend/AM-0011 in /home/claude/ai-sys-amend only; python tools/kit.py)   deadline / budget: this session
GOAL (why): Revision of the recompilation after the A2 FAIL (DR-0066): the Principal ratified AM-0013 and AM-0014 (DR-0067), which fix the two Critical contradictions and one Minor; the OUTPUT must carry full before/after text (A2 FND-1).
DELIVERABLE (what, one sentence): Branch amend/AM-0011 (already rebased on main, commit 252d092 holds r1) with AM-0013 and AM-0014 applied verbatim on top of r1, versions and CHANGELOG updated, lint clean, and a complete OUTPUT report.
INPUTS: worktree /home/claude/ai-sys-amend (branch amend/AM-0011); registers/AMENDMENTS_PENDING.md rows AM-0001…AM-0014 (AM-0012 PROPOSED — do not apply); r1 OUTPUT /home/claude/ai-sys/projects/ROOT/outputs/ROOT-T-0001__recompilation-of-am-0001-to-am-0011__r1.md; audits /home/claude/ai-sys/projects/ROOT/audits/ROOT-T-0001__A1-audit__r1.md and ROOT-T-0001__A2-audit__r1.md; DR-0059, DR-0061, DR-0066, DR-0067.
CONSTRAINTS:
 - Apply AM-0014 to L4§2.1: replace the AM-0006 note with AM-0014's exact text (K§4.3 later ratification prevails). L4 stays at 1.1.0 within this recompilation (one bump per document per recompilation); record both AMs in the CHANGELOG line for L4.
 - Apply AM-0013 to DL-PS-1§6.2 exactly; DL-PS-1 1.0.0 → 1.1.0 (MINOR); status proposed like the other changed documents.
 - Fix the forward reference: RS-PS-06 §2.5 now exists on the branch, so the AM-0013 text's "RS-PS-06 clause 2.5" citation must resolve (lint).
 - CHANGELOG: update the recompilation entry (13 AMs: 0001–0011, 0013, 0014), add L7§2.8 to the collateral list (A1 FND-3; kit.py already fixed on main), and record that AM-0014 superseded AM-0006's note text.
 - Collateral search (RS-CORE-05§2.3) for L4§2.1 and DL-PS-1§6.2, plus a subject-matter search for "acceptance" and "strip" (A1 rule-set feedback).
 - Commit on amend/AM-0011 with message "Recompilation r2: AM-0013, AM-0014 (ROOT-T-0001)" ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01NcB7gZ5ECKia9bro6KZwhr`; do not push, do not merge.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-CORE-05): Lint clean; every ratified AM applied or its omission explained; changelog complete; budgets respected.
 2. OUTPUT per-AM table with the FULL clause text before and after for every AM (one row per AM, even where two AMs share a clause; no "appended verbatim" placeholders), target file and clause, version bump.
 3. Collateral list incl. L7§2.8 and the subject-matter search results.
 4. `git diff --stat main...amend/AM-0011` and a per-document diff summary; nothing outside governance/ changed.
 5. Lint line and per-document size vs budget table.
OUTPUT FORMAT: RS-CORE-02 OUTPUT written to /home/claude/ai-sys/projects/ROOT/outputs/ROOT-T-0001__recompilation-of-am-0001-to-am-0011__r2.md (this is the only file outside the worktree you may write).
OUT OF SCOPE: AM-0012; new amendments; pushing; opening PRs; registers.
RELEVANT DECISIONS / FACTS: DR-0039, DR-0059, DR-0061, DR-0066, DR-0067; K§4.3, K§5.3; L1§4.2–4.4.
=== END BRIEF ===
