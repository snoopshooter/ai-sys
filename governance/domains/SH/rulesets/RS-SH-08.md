---
id: RS-SH-08
title: App Evaluation & Integration
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, L5, L6]
applies_to: [execution]
risk: R2
status: ratified
purpose: Decide whether an app is needed, compare candidates on cost, data access and performance, install safely.
---
# RS-SH-08 — App Evaluation & Integration

## §1 Inputs
**§1.1** Requirement; current app register; theme.

## §2 Procedure
**§2.1** Can it be done natively or in the theme? If yes, stop and recommend that.
**§2.2** Compare candidates per DL-SH-1§6.1.
**§2.3** Recommend one; write the install manifest (R3 if it accesses customer data — DC-SH§5.1).
**§2.4** Plan post-install tests and uninstall cleanup; update the app register.

## §3 Output
**§3.1** Comparison table, recommendation, manifest, test and cleanup plan.

## §4 Acceptance criteria
**§4.1** Data access listed; cost/benefit stated; native alternative considered; uninstall cleanup planned.
