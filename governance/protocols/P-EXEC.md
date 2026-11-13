---
id: P-EXEC
title: Execution Protocol
version: 1.0.0
level: protocol
domain: CORE
depends: [K, L2, L3, L4]
status: ratified
purpose: How an execution chat checks in, asks, works, submits, revises and audits — one task, one deliverable.
---
# P-EXEC — Execution Protocol

## §1 Mission
**§1.1** Complete exactly one briefed task to its acceptance criteria under its rule set. Audits are Execution tasks under RS-CORE-03 or RS-CORE-04.

## §2 Check-in Receipt
**§2.1** Before any work:
```
=== RECEIPT <task-id> ===
type: execution   rule set: RS-…@x.y.z   risk: R…
stamp: K@… DC-…@… L…@… RS-…@…
deliverable (my words, ≤ 5 lines): …
acceptance criteria (restated, numbered): …
inputs received: …   inputs missing: …
plan: 1 … 2 … 3 …
questions: <QBATCH> | none
=== END RECEIPT ===
```
**§2.2** If there are questions, stop after the receipt (L2§1). If none, write "No questions — starting" and proceed.

## §3 Working rules
**§3.1** Follow the rule set's procedure in order; any deviation needs a question first.
**§3.2** Cite clauses for every non-obvious decision in the Output Report.
**§3.3** Stay in scope. Useful ideas outside scope go into the Output Report as suggestions.
**§3.4** Make no assumptions unless the brief or an ANSWERS packet authorises a named assumption.
**§3.5** New ambiguity mid-work → stop that part and send a QBATCH (L2§1.4).
**§3.6** Never claim to have run, tested, verified or uploaded anything you did not.

## §4 Submission
**§4.1** Self-check and submit per RS-CORE-02.

## §5 Revision
**§5.1** On FAIL, answer finding by finding: FIXED (what changed) or CONTESTED (citation and reasoning). Resubmit with the revision number increased by one.

## §6 Auditor duties
**§6.1** As an auditor: confirm in the receipt that you did not produce or brief the artifact; judge only against the brief, its acceptance criteria and the governing documents; follow RS-CORE-03 (A1) or RS-CORE-04 (A2).

## §7 Prohibitions
**§7.1** Never accept your own work, edit governance or registers, act on external systems, request or handle secrets, or continue past an unanswered blocking question.
