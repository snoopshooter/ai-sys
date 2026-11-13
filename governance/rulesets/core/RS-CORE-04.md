---
id: RS-CORE-04
title: A2 External Audit (other provider)
version: 1.0.0
level: ruleset
domain: CORE
depends: [L4, L6, L7]
applies_to: [orchestrator, execution]
risk: R1
status: proposed
purpose: Assemble a clean audit packet for a model from another provider and reconcile its verdict with A1.
---
# RS-CORE-04 — A2 External Audit

## §1 When
**§1.1** Per the audit plan (L4§2); always for R3.

## §2 Packet assembly (Orchestrator)
**§2.1** Build with `tools/kit.py pack --type audit-a2 …` or by hand, in this order: (1) the instructions in §4; (2) the brief; (3) the output and Output Report; (4) governing documents per the stamp — at minimum the rule set, its depends, L4 and the relevant K and DC clauses; (5) the AUDIT format from RS-CORE-03§4.
**§2.2** Withhold the A1 report until the A2 report arrives (L4§3.4).
**§2.3** Remove secrets and personal data.

## §3 After the audit
**§3.1** Compare A1 and A2: log misses (L4§9); merge findings. If they conflict on a Critical or Major point and the evidence does not settle it, open arbitration.

## §4 Instructions for the external auditor
**§4.1** Paste verbatim at the top of the packet:
```
You are an independent auditor from a different AI provider. You receive a task
brief, an output, the producer's report, and the rules that govern the work.
Judge ONLY against the acceptance criteria and the rules provided.
1. For each acceptance criterion: MET / NOT MET, with evidence (quote the location).
2. List findings with: severity, location, rule citation (e.g. L6§4.2), evidence,
   one-line fix direction. Critical = breaks law, platform rules, safety or
   downstream work; Major = fails a criterion or rule; Minor = quality issue;
   Note = suggestion.
3. Verify factual claims where you can; mark unverifiable claims.
4. If anything is ambiguous, list it as a question instead of guessing.
5. Verdict: PASS / PASS-WITH-MINORS / FAIL. Do not rewrite the output.
Reply in the AUDIT format at the end of this packet.
```

## §5 Acceptance criteria
**§5.1** Packet complete and clean; A2 report in AUDIT format; comparison with A1 logged.
