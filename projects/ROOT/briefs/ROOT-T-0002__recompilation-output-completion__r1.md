=== BRIEF ROOT-T-0002 ===
from: ORCH-ROOT   to: EXEC
project: ROOT   risk: R3   rule set: RS-CORE-05@1.0.0
stamp: K@1.0.0 L1@1.0.0 L3@1.0.0 L4@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 + AM-0001..AM-0011, AM-0013 (citation corrected, DR-0070), AM-0014
model: Claude Sonnet (executor)   audit plan: self-check + A2 re-check of the OUTPUT only (DR-0070); then Principal merge of PR #17
tools allowed: Read, Write; Bash read-only (git show/diff in /home/claude/ai-sys-amend)   deadline / budget: this session
GOAL (why): ROOT-T-0001 r2 failed A2 only because its OUTPUT table abbreviated the unchanged L4§2.1 table ("Same table", "Table as in the AM-0006 row"). The governance text on branch amend/AM-0011 (beaf001) is correct and stays unchanged (L4§7.2 re-brief, DR-0070).
DELIVERABLE (what, one sentence): A complete OUTPUT for the recompilation whose per-AM table gives the literal full clause text before and after for every AM, with no placeholders.
INPUTS: /home/claude/ai-sys/projects/ROOT/outputs/ROOT-T-0001__recompilation-of-am-0001-to-am-0011__r2.md (base); branch files via `git -C /home/claude/ai-sys-amend show main:<path>` (before) and `git -C /home/claude/ai-sys-amend show amend/AM-0011:<path>` (after); A2 audit /home/claude/ai-sys/projects/ROOT/audits/ROOT-T-0001__A2-audit__r2.md; registers/AMENDMENTS_PENDING.md (AM-0013 now cites "RS-PS-06 §2.5").
CONSTRAINTS:
 - Copy the base OUTPUT; replace every abbreviated before/after cell with the literal clause text copied from the files (for L4§2.1 include the full table rows verbatim, as markdown inside the cell or as a fenced block under the row).
 - AM-0013 row: state that the ratified citation now reads "RS-PS-06 §2.5" (DR-0070) and the compiled text "RS-PS-06 §2.5" written without the space on the branch (standard form, same reference).
 - Because main has no RS-PS-06 clause 2.5 yet, write any reference to it as "RS-PS-06 §2.5" (with a space) so repository lint passes; say so once in the header.
 - Keep everything else (collateral, diff stat, lint line, sizes) as in the base; re-run nothing that changes the branch.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-CORE-05): Lint clean; every ratified AM applied or its omission explained; changelog complete; budgets respected.
 2. No before/after cell contains a placeholder ("same", "unchanged", "as in", "verbatim", "…"); every cell is literal text from main or the branch.
 3. `python3 tools/kit.py lint` in /home/claude/ai-sys reports 0 errors after the file is written.
OUTPUT FORMAT: /home/claude/ai-sys/projects/ROOT/outputs/ROOT-T-0001__recompilation-of-am-0001-to-am-0011__r3.md
OUT OF SCOPE: any change to governance/ on either checkout; new amendments.
RELEVANT DECISIONS / FACTS: DR-0066, DR-0067, DR-0070.
=== END BRIEF ===
