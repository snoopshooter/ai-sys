---
id: RS-CORE-07
title: Retroactive Compliance Sweep
version: 1.0.0
level: ruleset
domain: CORE
depends: [L1, L3, L4]
applies_to: [orchestrator, execution]
risk: R2
status: proposed
purpose: Find past work affected by a MAJOR rule change via stamps, check it against the delta, and remediate.
---
# RS-CORE-07 — Retroactive Compliance Sweep

## §1 When
**§1.1** After a MAJOR bump (L1§6), or when a ruling orders a sweep.

## §2 Procedure
**§2.1** Query REGISTRY for ACTIVE artifacts whose stamp includes the changed document at the old MAJOR version.
**§2.2** Order by exposure: externally published first, then internal dependencies.
**§2.3** Check each against the changed clauses only (the delta), not a full re-audit. Use batch sampling (L4§4) for large sets.
**§2.4** Mark violations NONCOMPLIANT; create remediation tasks — with manifests for published items — prioritised by risk.
**§2.5** Record compliant items in REGISTRY as "checked against <DOC>@<new version>".

## §3 Output
**§3.1** Sweep report: the query used, counts, noncompliant list, remediation tasks created, residual risk.

## §4 Acceptance criteria
**§4.1** Query reproducible; every affected artifact classified; remediation tasks briefed.
