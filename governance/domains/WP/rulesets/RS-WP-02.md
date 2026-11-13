---
id: RS-WP-02
title: Stack Setup (Hosting, Theme, Plugins)
version: 1.0.0
level: ruleset
domain: WP
depends: [DL-WP-1, L5, L6, RS-CORE-08]
applies_to: [execution]
risk: R2
status: ratified
purpose: Choose hosting, theme and a minimal vetted plugin set; plan configuration; write setup manifests.
---
# RS-WP-02 — Stack Setup

## §1 Inputs
**§1.1** Accepted strategy; hosting FACTS; budget.

## §2 Procedure
**§2.1** Hosting: staging, backups, PHP version, SSH/WP-CLI, location relative to markets.
**§2.2** Theme: a well-maintained block or classic theme plus a child theme.
**§2.3** Plugins, minimal set. For each: purpose, native or no-plugin alternative, last update, reputation, licence, security record, performance cost.
**§2.4** Configuration plan: permalinks, caching, security baseline (DL-WP-1§7), SMTP, analytics, consent, backups (DL-WP-1§2).
**§2.5** Write setup manifests (RS-CORE-08).

## §3 Output
**§3.1** Stack decision record, plugin register, setup manifests.

## §4 Acceptance criteria
**§4.1** Every plugin justified and vetted; no nulled software; security baseline covered; staging and backups configured; manifests valid.
