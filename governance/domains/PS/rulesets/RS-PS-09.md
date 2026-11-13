---
id: RS-PS-09
title: Review Results & Rejection Analysis
version: 1.0.0
level: ruleset
domain: PS
depends: [DL-PS-2, L4]
applies_to: [execution]
risk: R1
status: proposed
purpose: Record agency verdicts, map rejections to pipeline stages and clauses, and fix causes at the highest level.
---
# RS-PS-09 — Review Results & Rejection Analysis

## §1 Inputs
**§1.1** Agency review results (exported by an Operator), curation and metadata records.

## §2 Procedure
**§2.1** Record the result per image in the portfolio register.
**§2.2** Group rejection reasons; map each to the pipeline stage and the clause that should have caught it.
**§2.3** Look for patterns by niche, tool, prompt style and agency.
**§2.4** Propose fixes at the highest level: rule-set amendment before prompt changes before single-image fixes (K§2.7).
**§2.5** Decide resubmission eligibility per DL-PS-2§5.3 and check account standing against thresholds (DL-PS-2§5.1).

## §3 Output
**§3.1** Results table; reason Pareto; root causes; amendment drafts; resubmission list with the substantive change for each.

## §4 Acceptance criteria
**§4.1** Every result recorded; every reason mapped to a stage and clause; standing check done; proposals concrete.
