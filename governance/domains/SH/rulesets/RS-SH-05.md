---
id: RS-SH-05
title: Theme Customisation
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, L6]
applies_to: [execution]
risk: R2
status: ratified
purpose: Change the theme on a duplicate, settings-first, test key flows, then publish via manifest with rollback.
---
# RS-SH-05 — Theme Customisation

## §1 Inputs
**§1.1** Requirement; current theme export or repository.

## §2 Procedure
**§2.1** Prefer theme settings, sections and blocks; then Liquid/JS/CSS in the versioned theme.
**§2.2** Work only on a duplicate theme (DC-SH§3.2).
**§2.3** Check performance and accessibility; test product → cart → checkout start on mobile and desktop (DL-SH-1§5.1).
**§2.4** Write the publish manifest.

## §3 Output
**§3.1** Diff, preview evidence, test results, manifest.

## §4 Acceptance criteria
**§4.1** No live-theme edits; flows tested on both device classes; speed within profile budget; rollback = republish the previous theme.
