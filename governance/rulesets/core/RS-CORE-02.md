---
id: RS-CORE-02
title: Output Submission & Self-check
version: 1.0.0
level: ruleset
domain: CORE
depends: [L3, L4, L6]
applies_to: [execution]
risk: R0
status: proposed
purpose: Self-check against criteria, rule set and L6, then submit an OUTPUT packet with an honest Output Report.
---
# RS-CORE-02 — Output Submission & Self-check

## §1 When
**§1.1** At the end of every Execution task and every revision.

## §2 Self-check
**§2.1** Reread the brief; tick each acceptance criterion with evidence.
**§2.2** Run the rule set's own acceptance criteria and checklist.
**§2.3** Check L6: IP, truthfulness, disclosure, prohibited content.
**§2.4** Confirm every factual claim is marked verified, derived or assumed (K§2.2) and no source is fabricated.
**§2.5** Confirm nothing outside scope was changed.

## §3 Procedure
**§3.1** Fix whatever the self-check finds before submitting. If a criterion cannot be met, send a QBATCH instead of submitting.

## §4 Output Report template
```
=== OUTPUT <task-id> r<rev> ===
stamp: …
deliverable: artifact IDs / files / inline
criteria: 1 ✓ evidence … 2 ✓ …
decisions taken (with citations): …
facts used: F-… (status)   new facts found: …
self-check: rule set ✓ · L6 ✓ · scope ✓
known limitations: …
suggestions (out of scope): …
amendment proposals: none | AMENDMENT draft (RS-CORE-05§4)
=== END OUTPUT ===
```

## §5 Acceptance criteria
**§5.1** Every criterion has evidence; the report is complete; limitations are stated honestly.
