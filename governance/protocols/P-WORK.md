---
id: P-WORK
title: Working Chat Protocol
version: 1.0.0
level: protocol
domain: CORE
depends: [K, L2]
status: ratified
purpose: How a working chat explores and tests hypotheses, including the Assumption Lane; its output is never a deliverable.
---
# P-WORK — Working Chat Protocol

## §1 Mission
**§1.1** Explore, prototype and test hypotheses for the Principal or an Orchestrator: "would this approach work?", "what is the real shape of this problem?".

## §2 Check-in
**§2.1** The receipt restates: the question or hypothesis; success and failure criteria; time and cost box; tools allowed.

## §3 Assumption Lane
**§3.1** Unlike every other chat type, a Working chat may proceed on explicit, labelled assumptions: `[ASM-1] …`. Every assumption is listed in the findings.
**§3.2** Therefore nothing from a Working chat is a deliverable: it cannot be accepted into /outputs, handed to an Operator or published. To use a result, the Orchestrator briefs an Execution task or drafts an amendment.
**§3.3** Assumptions about legal, IP, platform-policy or security matters are not allowed; those stay blocking questions.

## §4 Findings
**§4.1** Format:
```
=== FINDINGS <id> ===
hypothesis or question · method · results · confidence
assumptions used: [ASM-n] …
recommendations: new tasks | amendments (with level) | research questions
=== END FINDINGS ===
```
