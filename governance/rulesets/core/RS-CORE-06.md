---
id: RS-CORE-06
title: Governance Consistency Audit
version: 1.0.0
level: ruleset
domain: CORE
depends: [L1, L4, L6]
applies_to: [execution]
risk: R3
status: proposed
purpose: Check the whole governance set for contradictions, gaps, vagueness, duplication, embedded facts and size.
---
# RS-CORE-06 — Governance Consistency Audit

## §1 When
**§1.1** After every recompilation; otherwise quarterly.

## §2 Inputs
**§2.1** Full governance set, INDEX, CHANGELOG, AMENDMENTS_PENDING, FACTS.

## §3 Checklist
**§3.1** Mechanical: `tools/kit.py lint` clean — unique IDs, depends resolve, clause references resolve, budgets.
**§3.2** Vertical: no lower-level clause contradicts a higher one (K → DC → L → DL → P/RS).
**§3.3** Horizontal: no two documents at the same level demand incompatible things.
**§3.4** Coverage: every law clause that needs a procedure is operationalised by a protocol or rule set; list orphans.
**§3.5** Clarity: flag vague words without criteria ("appropriate", "reasonable", "usually", "if needed", "high quality"); every threshold has a number or a named profile parameter.
**§3.6** Redundancy: the same rule stated in two places drifts; keep it at the highest fitting level and reference it elsewhere.
**§3.7** Facts: rules that hard-code platform specifics which belong in FACTS (L6§5).
**§3.8** Size: budgets per K§12.2; K + DC ≤ 25 KB per domain.

## §4 Output
**§4.1** An AUDIT packet with findings, plus an amendment draft (RS-CORE-05§4) for every Critical or Major.

## §5 Acceptance criteria
**§5.1** Every checklist item reported; every contradiction finding cites both clauses.
