---
id: RS-PS-05
title: Curation & Visual QC
version: 1.0.0
level: ruleset
domain: PS
depends: [DL-PS-1, L4, L6]
applies_to: [execution]
risk: R2
status: ratified
purpose: Inspect every image at full resolution, keep/fix/discard with reason codes, enforce similarity limits, rank keepers.
---
# RS-PS-05 — Curation & Visual QC

## §1 Inputs
**§1.1** Generated files with provenance; the shot list; portfolio near-duplicate reference.

## §2 Procedure
**§2.1** Inspect every image at full resolution against DL-PS-1§3 and DL-PS-1§4.
**§2.2** Decide KEEP, FIX or DISCARD with reason codes (DL-PS-1§7). A FIX carries an exact instruction for RS-PS-06.
**§2.3** Enforce similarity limits per shot and against the portfolio (DL-PS-1§5).
**§2.4** Rank keepers by commercial usefulness.

## §3 Output
**§3.1** Curation table: file · decision · reason codes · fix instruction · rank.

## §4 Acceptance criteria
**§4.1** 100% of files decided; every discard coded; no kept image violates DL-PS-1§3; similarity limits met.

## §5 Notes
**§5.1** Executor and auditor must be vision-capable and view the actual files. The first batch of a project is audited 100% (L4§4.1).
