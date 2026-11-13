---
id: RS-WP-09
title: Maintenance — Updates, Backups, Security
version: 1.0.0
level: ruleset
domain: WP
depends: [DL-WP-1, L5]
applies_to: [execution]
risk: R2
status: ratified
purpose: Weekly inventory, update classification, staged rollout, smoke tests, and user/backup checks.
---
# RS-WP-09 — Maintenance

## §1 When
**§1.1** The weekly window (standing manifest, L5§10) and on security advisories.

## §2 Procedure
**§2.1** Export inventory: core, PHP, plugins, themes, versions, available updates.
**§2.2** Classify each update: patch / minor / major / security; read changelogs for breaking changes.
**§2.3** Plan staging → production per DL-WP-1§4; majors go R3.
**§2.4** Smoke test after each stage (DL-WP-1§6).
**§2.5** Review users and application passwords; confirm backups (DL-WP-1§2).

## §3 Output
**§3.1** Maintenance report + manifests.

## §4 Acceptance criteria
**§4.1** Every update classified; majors routed R3; backups confirmed; smoke-test results recorded.
