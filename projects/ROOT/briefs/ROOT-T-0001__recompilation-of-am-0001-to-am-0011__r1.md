=== BRIEF ROOT-T-0001 ===
from: ORCH-ROOT   to: EXEC
project: ROOT   risk: R3   rule set: RS-CORE-05@1.0.0
stamp: K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 + AM-0001..AM-0011
model: Claude Opus (executor), strongest available now (RS-CORE-05§3.1)   audit plan: self-check + A1 consistency audit (RS-CORE-06) + A2 (Codex) + Principal approval by merging the pull request (L1§3, Lw amendments AM-0006, AM-0008, AM-0009)
tools allowed: Read, Write, Edit, Bash (git on the working branch only; python tools/kit.py)   deadline / budget: this session
GOAL (why): L1§4.1 recompilation is triggered — 11 ratified, uncompiled amendments (≥ 10). Compiling them into the documents keeps load-sets small and removes the overlay, before the pilot's first R2 stage (curation) starts (L1§4.3 freeze).
DELIVERABLE (what, one sentence): A recompiled governance set on branch `amend/AM-0011` that applies AM-0001 … AM-0011 verbatim to their target clauses, bumps versions per K§5.3, adds the CHANGELOG entry and INDEX, and passes lint.
INPUTS: governance/ (current 1.0.0 set), registers/AMENDMENTS_PENDING.md rows AM-0001 … AM-0011 (RATIFIED; AM-0012 is PROPOSED — do not apply), governance/CHANGELOG.md, governance/INDEX.md, tools/kit.py.
CONSTRAINTS:
 - RS-CORE-05§3.2: apply in AM order, exact "New text (exact)" wording; overlaps resolve by later ratification (K§4.3); a true conflict → stop and return QBATCH.
 - AM-0002 and AM-0010 both amend P-RES§3.2 — apply AM-0002 then AM-0010 and make the result read as one coherent clause without changing either text's meaning; show the merged clause in the OUTPUT.
 - RS-CORE-05§2.3: for every target clause, search all governance files for citations of that clause ID and fix any that the change breaks (list them).
 - RS-CORE-05§3.3 compression: limited to duplication created or exposed by these amendments; no other rewording. Keep clause IDs stable; no renumbering unless unavoidable (then redirect lines, L1§4.4).
 - K§5.3 versions: each amended document gets its own bump (MINOR for new or clarified rules that don't invalidate past work, as each AM row states; PATCH for wording-only). Update the version in each file's front matter/header and the `status` as the files use it.
 - CHANGELOG: one entry for this recompilation listing each document's old → new version, the AMs applied to it, any collateral edits, redirects (or "none").
 - Do not edit registers/ (the orchestrator marks AMs COMPILED after merge) and do not touch projects/.
 - Work only on branch `amend/AM-0011` created from main; commit there with message "Recompilation: AM-0001..AM-0011 (ROOT-T-0001)" ending with the lines `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01NcB7gZ5ECKia9bro6KZwhr`; do not push, do not merge.
 - RS-CORE-05§3.5: `python3 tools/kit.py lint` zero errors; check size budgets (K§12.2, lint warnings); regenerate INDEX with `python3 tools/kit.py index`.
ACCEPTANCE CRITERIA:
 1. Rule-set criteria (RS-CORE-05): Lint clean; every ratified AM applied or its omission explained; changelog complete; budgets respected.
 2. For each AM: target file and clause, the before and after text, version bump — in a table in the OUTPUT.
 3. Collateral list: every clause citing an amended clause, checked, with "no conflict" or the fix made.
 4. `git diff main..amend/AM-0011 --stat` and a per-document diff summary included; nothing outside governance/ changed.
 5. Sweep candidates (RS-CORE-05§3.6): list any MAJOR change (expected: none).
OUTPUT FORMAT: RS-CORE-02 OUTPUT packet with the tables above, the merged P-RES§3.2 text, the lint result line, and the branch's commit hash.
OUT OF SCOPE: AM-0012; any new amendment; edits outside governance/; pushing or opening the pull request (the orchestrator does that).
RELEVANT DECISIONS / FACTS: DR-0020 (AM-0001..0009 ratified), DR-0039 (AM-0010, AM-0011 ratified; recompilation triggered); L1§4.1–4.4; K§4.3, K§5.3.
=== END BRIEF ===
