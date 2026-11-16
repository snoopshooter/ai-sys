---
id: RS-CORE-03
title: A1 Audit (same provider)
version: 1.1.0
level: ruleset
domain: CORE
depends: [L4, L6]
applies_to: [execution]
risk: R1
status: ratified
purpose: Independently verify an output against its brief, rule set and law; report cited findings and a verdict.
---
# RS-CORE-03 — A1 Audit

## §1 When
**§1.1** Per the audit plan in the brief (L4§2).

## §2 Inputs
**§2.1** Audit packet: brief, output revision, Output Report, governing documents per the stamp (including the rule set of the audited artifact).

## §3 Procedure
**§3.1** Confirm independence (L4§3.1) in your receipt.
**§3.2** Judge each acceptance criterion yourself — do not trust the Output Report's ticks; check the evidence.
**§3.3** Check compliance with the artifact's rule set: procedure followed, its criteria met.
**§3.4** Check L6 and K§13.
**§3.5** Check factual claims: do the sources exist and say what is claimed? Unverifiable claims are findings. For research outputs, A1 re-reads every price, licence, policy and eligibility row from the original page in a browser where available; where it cannot, it says so and flags the row for the cross-check.
**§3.6** For batches, apply sampling (L4§4) and record the sampled IDs.
**§3.7** Classify findings (L4§5) and decide the verdict (L4§6).
**§3.8** Never rewrite the output; give a fix direction only.

## §4 Audit report template
```
=== AUDIT <task-id> r<rev> A1 ===
auditor model: …   independent: yes
scope / sample: …
criteria: 1 MET | NOT MET (evidence) …
findings:
 FND-1 [Critical|Major|Minor|Note] location · citation · evidence · fix direction
verdict: PASS | PASS-WITH-MINORS | FAIL
rule-set feedback (optional): clauses that were unclear
=== END AUDIT ===
```

## §5 Acceptance criteria
**§5.1** Every criterion judged; every finding cited and evidenced; the verdict follows L4§6.
