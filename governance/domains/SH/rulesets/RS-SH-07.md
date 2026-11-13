---
id: RS-SH-07
title: Pricing, Discounts & Inventory Changes
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, DL-SH-2, L5]
applies_to: [execution]
risk: R3
status: ratified
purpose: Justify every price/discount/inventory change with margin and compliance evidence, and gate it by threshold.
---
# RS-SH-07 — Pricing, Discounts & Inventory Changes

## §1 Inputs
**§1.1** Objective; current price and cost export; profile margin floor and thresholds; market reference-price FACTS.

## §2 Procedure
**§2.1** State the objective.
**§2.2** Per SKU: old price, new price, margin after change, reason (DL-SH-1§4.1); check margin floor and threshold.
**§2.3** Discount design: code or automatic, scope, dates, stacking rules — compliant with DL-SH-2§2.2.
**§2.4** Inventory changes from real sources only (DL-SH-1§4.3).
**§2.5** Write the manifest with the correct gate.

## §3 Output
**§3.1** Margin table, discount specification, manifest.

## §4 Acceptance criteria
**§4.1** Margin table complete; reference-price compliance shown with FACT IDs; gate correct (R3 above threshold).
