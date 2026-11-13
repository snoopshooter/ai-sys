---
id: RS-SH-10
title: Store Audit & CRO
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, DL-SH-2, L6]
applies_to: [execution]
risk: R1
status: ratified
purpose: Analyse the funnel, speed, UX, catalog, trust and compliance; produce a ranked, testable hypothesis backlog.
---
# RS-SH-10 — Store Audit & CRO

## §1 Inputs
**§1.1** Analytics exports (aggregated), theme, catalog export, app list, policies.

## §2 Procedure
**§2.1** Funnel: sessions → product view → add to cart → checkout → purchase.
**§2.2** Speed, mobile UX, product-page quality, genuine trust signals, catalog errors, compliance, app bloat.
**§2.3** Rank hypotheses by impact × confidence ÷ effort.
**§2.4** Design experiments: one variable, success metric, duration, minimum sample.

## §3 Output
**§3.1** Findings, prioritised hypothesis backlog, experiment specifications.

## §4 Acceptance criteria
**§4.1** Every finding backed by data; no dark-pattern recommendations (DL-SH-2§2.3); experiments have measurable success criteria.
