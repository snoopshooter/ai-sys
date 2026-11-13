---
id: RS-SH-06
title: Bulk Catalog Operations
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, L5, RS-CORE-08]
applies_to: [execution]
risk: R2
status: proposed
purpose: Derive an exact before/after diff from a fresh export, validate it, and wrap it in a canaried manifest.
---
# RS-SH-06 — Bulk Catalog Operations

## §1 Inputs
**§1.1** Change specification; fresh export of affected objects (date stated).

## §2 Procedure
**§2.1** Compute the exact diff (before/after per object and field) from the export.
**§2.2** Validate: SKU uniqueness, handles, prices against the margin floor (DL-SH-1§4.2).
**§2.3** Size and classify risk (DC-SH§5.1).
**§2.4** Manifest: export reference, canary (DL-SH-1§3.1), batch size within API limits (FACTS), verification queries.

## §3 Output
**§3.1** Diff file + manifest.

## §4 Acceptance criteria
**§4.1** Diff derived from a fresh export; zero unintended fields changed; validation clean; rollback = re-import the export.
