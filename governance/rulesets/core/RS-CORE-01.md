---
id: RS-CORE-01
title: Task Brief Authoring
version: 1.1.0
level: ruleset
domain: CORE
depends: [L2, L3, L4, L7]
applies_to: [orchestrator]
risk: R1
status: proposed
purpose: Write a self-sufficient brief with one deliverable, testable criteria, risk, model, audit plan and stamp.
---
# RS-CORE-01 — Task Brief Authoring

## §1 When
**§1.1** Every task given to an Execution, Deep Research or Working chat. Arbitration uses the CASE packet (P-ARB§2) instead.

## §2 Inputs
**§2.1** Goal, project profile, the target rule set, relevant DRs and FACTS, prior artifacts.

## §3 Procedure
**§3.1** Choose exactly one rule set. If none fits, run a Working chat or draft a rule set first.
**§3.2** State the deliverable in one sentence; if it needs "and", split the task.
**§3.3** Set risk (K§6), audit plan (L4§2), model (L7§1), tools and stamp.
**§3.4** Write numbered, testable acceptance criteria: the rule set's criteria plus task-specific ones. A criterion that depends on what an outside party publishes says so (e.g. 'where published'), so that an honestly reported gap with the pages checked is not a failure.
**§3.5** Provide every input the executor needs: link artifacts by ID with relevant excerpts; include relevant DR and FACTS rows, not whole registers.
**§3.6** Resolve your own known open points with the Principal before briefing — never push your uncertainty down to the executor.
**§3.7** Self-sufficiency test (L3§3.2): reread the brief as a stranger holding only the load-set.

## §4 Brief template
```
=== BRIEF <PRJ>-T-nnnn ===
from: ORCH-<PRJ>   to: EXEC | RES | WORK
project: <PRJ>   risk: R?   rule set: RS-…@x.y.z
stamp: K@… DC-…@… <laws>@… RS-…@…
model: …   audit plan: self | A1 | A2 (sample | full) | Principal
tools allowed: …   deadline / budget: …
GOAL (why): …
DELIVERABLE (what, one sentence): …
INPUTS: ID / excerpt …
CONSTRAINTS: … (cite clauses)
ACCEPTANCE CRITERIA:
 1. …
OUTPUT FORMAT: …
OUT OF SCOPE: …
RELEVANT DECISIONS / FACTS: DR-…, F-…
=== END BRIEF ===
```

## §5 Acceptance criteria for a brief
**§5.1** One deliverable; criteria testable; stamp complete; risk and audit plan set; no secrets; inputs sufficient; no known unanswered questions.

## §6 Stop if
**§6.1** The goal conflicts with governance, or the task requires an external action that has no manifest yet — resolve that first.
